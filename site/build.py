#!/usr/bin/env python3
"""Builds site/data.js – the data behind the NVIDIA Networking hardware report page.

Sources:
  * data/nvidia-interconnects.json          – current inventory snapshot,
  * git history of that file (if available) – product counts and changes between snapshots,
  * 20YY/MM/nvidia_interconnects_*.md       – change reports (links and rendered preview).

Usage:  python3 site/build.py
Standard library only. In a shallow clone (no history) the page shows only the
current snapshot and the reports.
"""
import html
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = "data/nvidia-interconnects.json"
OUT = Path(__file__).resolve().parent / "data.js"
REPO = "https://github.com/pi4-dev/nvidia-networking"
BLOB = REPO + "/blob/main/"

# Page categories: (id, label, JSON key)
SCOPES = [
    ("ethernet", "Ethernet switches", "ethernet"),
    ("infiniband", "InfiniBand switches & appliances", "infiniband"),
    ("photonics", "Silicon Photonics", "silicon_photonics"),
    ("dpu", "BlueField DPUs", "dpu"),
    ("supernic", "SuperNICs", "supernic"),
    ("adapters", "ConnectX network adapters", "network_adapters"),
    ("ufm", "UFM appliances", "ufm_appliances"),
]
LINKX_SCOPES = [("transceivers", "LinkX transceivers"), ("aoc", "LinkX AOCs"), ("copper", "LinkX copper (DAC/ACC)")]
LINKX_CAT = {"Transceiver": "transceivers", "AOC": "aoc", "Copper": "copper"}
PIC_SCOPES = {"ethernet": "ethernet_switching", "infiniband": "infiniband_and_appliances",
              "photonics": "infiniband_and_appliances", "dpu": "dpu", "supernic": "supernic"}


def rows(block, fields_key="fields", items_key="items"):
    """Turns {fields, items:[[...]]} into a list of dicts (also accepts dict rows)."""
    if not isinstance(block, dict):
        return []
    fields = block.get(fields_key) or []
    out = []
    for it in block.get(items_key) or []:
        if isinstance(it, dict):
            out.append(dict(it))
        elif isinstance(it, list):
            out.append(dict(zip(fields, it)))
    return out


def linkx_rows(lx, key):
    fields = lx.get("detailed_interconnect_fields") or lx.get("transceiver_fields") or []
    return rows({"fields": fields, "items": lx.get(key) or []})


def iface_text(mi):
    if not mi:
        return ""
    parts = []
    for m in mi:
        if not isinstance(m, dict):
            parts.append(str(m))
            continue
        s = (f"{m['count']}× " if m.get("count") else "") + (m.get("interface_type") or "?")
        if m.get("speed"):
            s += f" ({m['speed']})"
        if m.get("applies_to"):
            s += f" [{m['applies_to']}]"
        if m.get("role"):
            s += f" – {m['role']}"
        parts.append(s)
    return "; ".join(parts)


def reach_text(r):
    if isinstance(r, dict):
        bits = [f"{k.replace('_m', '')}: {v} m" if k != "max_m" else f"up to {v} m" for k, v in r.items() if v is not None]
        return ", ".join(bits)
    return "" if r is None else str(r)


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


SPEED_CLASSES = ["1.6T", "800G", "400G", "200G", "100G", "50G", "40G", "25G", "10G", "1G"]
IB_GEN = {"XDR": 800, "NDR": 400, "HDR": 200, "EDR": 100}
SPEEDS_RE = re.compile(r"(\d+(?:\.\d+)?(?:\s*/\s*\d+(?:\.\d+)?)*)\s*(T|G)(?:b/s|bps|bE|E|b|\b)", re.I)


def all_gbps(text):
    """Every speed in Gb/s mentioned in a text: '2x800 Gb/s' -> {800}, '100/200 Gb/s' -> {100, 200}, 'NDR' -> {400}."""
    text = re.sub(r"\d+(?:\.\d+)?\s*G\s*SerDes", "", text or "", flags=re.I)  # lane rate, not a link speed
    vals = set()
    for nums, unit in SPEEDS_RE.findall(text):
        for n in nums.split("/"):
            vals.add(float(n) * (1000 if unit.upper() == "T" else 1))
    vals.update(v for k, v in IB_GEN.items() if re.search(rf"\b{k}\b", text))
    return vals


def to_class(v):
    for c in SPEED_CLASSES:
        if v >= (1600 if c == "1.6T" else int(c[:-1])):
            return c
    return None


def link_speeds(p, r, extra=()):
    """Speed classes of a single link (logical port) the record supports.

    Devices: every supported port speed, including breakouts (port_counts, documented supported
    speeds, cage speeds and compatibility-validator port modes). LinkX: the speed of each link the
    module or cable carries (a twin-port 1.6T module is 2x800G -> 800G). Aggregate figures such as
    'up to 1.6 Tb/s per GPU' are not used when port-level data exists.
    """
    if p["scope"] in ("ufm", "eol"):
        return []  # management appliances; retired LinkX records have no link-level data
    vals = set()
    if p["scope"] in ("transceivers", "aoc", "copper"):
        vals = all_gbps(str(r.get("interface_speed") or "")) or all_gbps(str(r.get("speed") or ""))
    else:
        pc = r.get("port_counts")
        if isinstance(pc, dict):
            vals |= all_gbps(" ".join(k for k in pc if re.match(r"\d", k)))
        vals |= all_gbps(" ".join(as_list(p.get("speeds"))))
        vals |= all_gbps(" ".join(str(m.get("speed") or "") for m in r.get("module_interfaces") or [] if isinstance(m, dict)))
        vals |= set(extra)
        if not vals:
            vals = all_gbps(str(r.get("speed") or ""))
    return [c for c in SPEED_CLASSES if c in {to_class(v) for v in vals}]


def fabrics(p, r):
    """Fabrics a record serves: ETH and/or IB (LinkX also NVL)."""
    if p["scope"] in ("transceivers", "aoc", "copper"):
        return [f for f in as_list(r.get("fabric_compatibility")) if f in ("ETH", "IB", "NVL")]
    if p["scope"] == "ethernet":
        return ["ETH"]
    if p["scope"] == "ufm":
        return ["IB"]
    text = " ".join(str(x) for x in [r.get("speed"), r.get("description"), r.get("family"), r.get("model"),
                                     iface_text(r.get("module_interfaces")), r.get("network_interface")])
    out = []
    if re.search(r"GbE|Ethernet|Spectrum|\bETH\b", text, re.I):
        out.append("ETH")
    if re.search(r"InfiniBand|\bIB\b|XDR|NDR|HDR|EDR|Quantum", text):
        out.append("IB")
    if not out and p["scope"] == "infiniband":
        out.append("IB")
    return out


def snapshot_products(d):
    """Records for the catalog. Key = scope|model[|variant]."""
    prods = []
    for sid, _label, key in SCOPES:
        pic = (d.get("port_interface_compatibility") or {}).get(PIC_SCOPES.get(sid, ""), {})
        for r in rows(d.get(key)):
            model = r.get("model") or "?"
            comp = pic.get(model) if isinstance(pic, dict) else None
            prods.append({
                "k": f"{sid}|{model}",
                "scope": sid,
                "category": r.get("category") or "",
                "model": model,
                "family": r.get("family") or "",
                "status": r.get("status") or "",
                "speed": r.get("speed") or r.get("network_interface") or "",
                "ifaces": iface_text(r.get("module_interfaces")) or r.get("connectors") or r.get("interface_type") or "",
                "throughput": r.get("throughput") or "",
                "height": r.get("height") or "",
                "cooling": r.get("cooling") or "",
                "opn": as_list(r.get("part_numbers")),
                "legacy": r.get("legacy_opn") or "",
                "desc": r.get("description") or "",
                "url": r.get("source_url") or "",
                "compat": as_list(r.get("compatibility")),
                "availability": r.get("availability") or "",
                "accepted": as_list((comp or {}).get("accepted_pluggables")),
                "speeds": as_list((comp or {}).get("supported_speeds")),
                "raw": r,
            })
    lx = d.get("linkx") or {}
    for sid, _label in LINKX_SCOPES:
        for r in linkx_rows(lx, sid):
            model = r.get("model") or "?"
            variant = r.get("variant") or ""
            prods.append({
                "k": f"{sid}|{model}|{variant}",
                "scope": sid,
                "category": r.get("category") or "",
                "model": model,
                "family": variant,
                "status": r.get("status") or "",
                "speed": r.get("speed") or "",
                "ifaces": " · ".join(x for x in [
                    (f"{r['interface_count']}× {r.get('interface_speed') or ''}".strip() if r.get("interface_count") else ""),
                    r.get("interface_type") or "", r.get("interface_connector") or ""] if x),
                "medium": r.get("medium") or "",
                "reach": reach_text(r.get("reach")),
                "fabric": as_list(r.get("fabric_compatibility")),
                "opn": as_list(r.get("part_numbers")),
                "legacy": r.get("legacy_opn") or "",
                "desc": r.get("description") or "",
                "url": r.get("source_url") or "",
                "raw": r,
            })
    pf = lx.get("product_fields") or []
    for r in rows({"fields": pf, "items": lx.get("no_longer_for_sale") or []}):
        model = r.get("model") or "?"
        prods.append({
            "k": f"eol|{model}",
            "scope": "eol",
            "category": r.get("category") or "",
            "model": model,
            "family": "",
            "status": "no_longer_for_sale",
            "speed": r.get("speed") or "",
            "ifaces": "",
            "opn": as_list(r.get("part_numbers")),
            "legacy": r.get("legacy_opn") or "",
            "desc": r.get("description") or "",
            "url": r.get("source_url") or "",
            "raw": r,
        })
    return prods


def history_keys(d):
    """Simplified view for snapshot comparison (product level, LinkX variants merged)."""
    out = {}
    for sid, _l, key in SCOPES:
        for r in rows(d.get(key)):
            out[f"{sid}|{r.get('model')}"] = (r, r.get("model"), sid)
    lx = d.get("linkx") or {}
    pf = lx.get("product_fields") or []
    for part, active in (("active", True), ("no_longer_for_sale", False)):
        for r in rows({"fields": pf, "items": lx.get(part) or []}):
            sid = LINKX_CAT.get(r.get("category"), "linkx")
            out[f"linkx|{r.get('model')}"] = (r, r.get("model"), sid if active else "eol")
    # include LinkX details (reach, connectors) when detecting changed records
    for sid, _l in LINKX_SCOPES:
        for r in linkx_rows(lx, sid):
            k = f"linkx|{r.get('model')}"
            if k in out:
                out[k] = ({**out[k][0], "_detail_" + str(r.get("variant")): r}, out[k][1], out[k][2])
    return out


def count_by_scope(d):
    c = {}
    for sid, _l, key in SCOPES:
        c[sid] = len(rows(d.get(key)))
    lx = d.get("linkx") or {}
    for sid, _l in LINKX_SCOPES:
        c[sid] = len(lx.get(sid) or [])
    c["eol"] = len(lx.get("no_longer_for_sale") or [])
    return c


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout


def history():
    """Snapshots from git history (last commit for each snapshot date)."""
    try:
        log = git("log", "--format=%H %cI", "--", DATA).split("\n")
    except Exception as e:  # no git / not a repository
        print(f"git history unavailable: {e}", file=sys.stderr)
        return []
    snaps = {}
    for line in log:  # newest first
        if not line.strip():
            continue
        sha, when = line.split(" ", 1)
        try:
            d = json.loads(git("show", f"{sha}:{DATA}"))
        except Exception:
            continue
        date = d.get("snapshot_date") or when[:10]
        if date not in snaps:
            snaps[date] = (sha, d)
    out = []
    prev = prev_schema = None
    for date in sorted(snaps):
        sha, d = snaps[date]
        keys = history_keys(d)
        entry = {"date": date, "sha": sha[:7], "schema": d.get("schema_version"),
                 "counts": count_by_scope(d), "added": [], "removed": [], "changed": []}
        if prev is not None:
            for k, (r, m, sid) in keys.items():
                if k not in prev:
                    entry["added"].append({"model": m, "scope": sid})
                elif json.dumps(prev[k][0], sort_keys=True) != json.dumps(r, sort_keys=True) or prev[k][2] != sid:
                    entry["changed"].append({"model": m, "scope": sid, "fields": diff_fields(prev[k][0], r)})
            for k, (r, m, sid) in prev.items():
                if k not in keys:
                    entry["removed"].append({"model": m, "scope": sid})
            entry["schema_changed"] = prev_schema != d.get("schema_version")
        else:
            entry["first"] = True
        prev, prev_schema = keys, d.get("schema_version")
        out.append(entry)
    return out


def diff_fields(a, b):
    ks = sorted(set(a) | set(b))
    out = []
    for k in ks:
        if json.dumps(a.get(k), sort_keys=True) != json.dumps(b.get(k), sort_keys=True):
            out.append("LinkX details" if k.startswith("_detail_") else k)
    return sorted(set(out))


# --- minimal Markdown → HTML converter for change reports -------------------
INLINE_CODE = re.compile(r"`([^`]+)`")
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
BARE = re.compile(r"(?<![\"'>=])(https?://[^\s<)|]+[^\s<)|.,;:])")


def inline(s):
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    s = INLINE_CODE.sub(keep, s)
    s = html.escape(s)
    s = LINK.sub(lambda m: f'<a href="{m.group(2)}" rel="noopener">{m.group(1)}</a>', s)
    s = BARE.sub(lambda m: f'<a href="{m.group(1)}" rel="noopener">{m.group(1)}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{html.escape(codes[int(m.group(1))])}</code>", s)


def md_to_html(text):
    out, para, lst, table = [], [], [], []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()
        if lst:
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in lst) + "</ul>")
            lst.clear()
        if table:
            body = [r for r in table if not re.fullmatch(r"\|?[\s:|-]+\|?", r)]
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in body]
            if cells:
                h = "".join(f"<th>{inline(c)}</th>" for c in cells[0])
                b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in cells[1:])
                out.append(f'<div class="tblwrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')
            table.clear()

    for line in text.splitlines():
        s = line.rstrip()
        if not s.strip():
            flush()
            continue
        m = re.match(r"^(#{1,6})\s+(.*)", s)
        if m:
            flush()
            lvl = min(len(m.group(1)) + 1, 6)  # report h1 → page h2
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            continue
        if s.lstrip().startswith("|"):
            if (para or lst) and not table:
                flush()  # close paragraph/list before a table
            table.append(s.strip())
            continue
        if table:
            flush()
        m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)", s)
        if m:
            if para:
                out.append("<p>" + inline(" ".join(para)) + "</p>")
                para.clear()
            lst.append(m.group(1))
            continue
        if lst and line.startswith(("  ", "\t")):
            lst[-1] += " " + s.strip()
            continue
        if lst:
            flush()
        para.append(s.strip())
    flush()
    return "\n".join(out)


def reports():
    out = []
    for p in sorted(ROOT.glob("20[0-9][0-9]/[0-1][0-9]/nvidia_interconnects_*.md")):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", p.name)
        if not m:
            continue
        text = p.read_text(encoding="utf-8")
        title = next((l.lstrip("# ").strip() for l in text.splitlines() if l.startswith("# ")), p.stem)
        out.append({"date": m.group(1), "path": p.relative_to(ROOT).as_posix(), "title": title,
                    "html": md_to_html(text)})
    return sorted(out, key=lambda r: r["date"], reverse=True)


VALIDATOR = ROOT / "compatibility-validator"
UNKNOWN_REASON = {
    "product.endpoints": "no endpoint profile for this product",
    "port.mode": "port modes not documented",
    "port.capacity": "cage or module capacity not documented",
    "port.connector": "connector family not documented",
    "port.fabric": "fabric support not documented",
    "port.pluggable": "pluggable status not documented",
    "product.speed": "module rate not documented",
    "port.mechanics": "OSFP shell (finned / flat-top) not documented",
}


def compatibility(prods):
    """Host-port fit of active LinkX products, computed with compatibility-validator's own rules.

    Needs the validator's dependencies (pydantic). Returns {"ok": False, "error": ...} when the
    validator cannot load or rejects the catalog; the page then says so instead of guessing.
    """
    try:
        sys.path.insert(0, str(VALIDATOR))
        from app.catalog import LiveCatalog
        from app.rules import evaluate
        import logging
        logging.getLogger("app.catalog").setLevel(logging.CRITICAL)
        snap = LiveCatalog(ROOT / DATA, VALIDATOR / "data" / "device-profiles.json").get()
    except Exception as e:  # missing dependency or catalog rejected by the validator
        msg = f"{type(e).__name__}: {e}"
        print(f"::warning::compatibility data unavailable ({msg})", file=sys.stderr)
        return {"ok": False, "error": msg}
    finally:
        if sys.path and sys.path[0] == str(VALIDATOR):
            sys.path.pop(0)
    keys = {p["k"] for p in prods}

    def item_key(item):
        return f"{LINKX_CAT.get(item['category'], 'linkx')}|{item['model']}|{item.get('variant') or ''}"

    items = [i for i in snap["interconnects"] if i.get("status") == "active" and item_key(i) in keys]
    groups = []
    for dev in snap["devices"]:
        kind, model = dev["id"].split(":", 1)
        dkey = f"{kind}|{model}" if f"{kind}|{model}" in keys else None
        for g in dev.get("port_groups") or []:
            if g.get("pluggable") is not True:
                continue
            fits, unconfirmed = [], []
            for it in items:
                v = evaluate(g, it)
                if v["status"] in ("compatible", "conditional"):
                    fits.append([item_key(it), v["status"], v.get("endpoint_id"), v.get("match_type")])
                elif v["status"] == "unknown":
                    codes = sorted({c["code"] for c in v["checks"] if c["state"] == "unknown" and c.get("required")})
                    unconfirmed.append([item_key(it), [UNKNOWN_REASON.get(c, c) for c in codes]])
            groups.append({"dev": dkey, "name": dev.get("model") or model, "kind": dev.get("kind") or kind,
                           "mode_gbps": sorted({m["speed_gbps"] for m in g.get("modes") or [] if m.get("speed_gbps")}),
                           "label": g.get("label") or g["id"], "fabrics": g.get("fabrics") or [],
                           "count": g.get("count"), "fits": fits, "unconfirmed": unconfirmed})
    return {"ok": True, "revision": snap.get("revision"), "groups": groups}


def main():
    d = json.loads((ROOT / DATA).read_text(encoding="utf-8"))
    prods = snapshot_products(d)
    compat = compatibility(prods)
    modes = {}
    for g in compat.get("groups", []):
        if g["dev"]:
            modes.setdefault(g["dev"], set()).update(g.pop("mode_gbps"))
        else:
            g.pop("mode_gbps")
    for p in prods:
        r = p.pop("raw", None) or {}
        p["ls"] = link_speeds(p, r, modes.get(p["k"], ()))
        p["fab"] = fabrics(p, r)
    scopes = [{"id": s, "label": l} for s, l, _ in SCOPES] + [{"id": s, "label": l} for s, l in LINKX_SCOPES]
    scopes.append({"id": "eol", "label": "LinkX no longer for sale"})
    payload = {
        "built": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repo": REPO,
        "blob": BLOB,
        "snapshot": d.get("snapshot_date"),
        "generated_at": d.get("generated_at"),
        "schema": d.get("schema_version"),
        "summary": d.get("summary") or {},
        "sources": d.get("sources") or {},
        "notes": d.get("notes") or [],
        "scopes": scopes,
        "speed_classes": SPEED_CLASSES,
        "products": prods,
        "compat": compat,
        "history": history(),
        "reports": reports(),
    }
    js = "window.INVENTORY = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"
    OUT.write_text(js, encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: snapshot {payload['snapshot']}, {len(prods)} records, "
          f"{len(payload['history'])} snapshots in history, {len(payload['reports'])} reports, "
          f"compatibility: " + (f"{len(payload['compat']['groups'])} port groups" if payload["compat"]["ok"] else "unavailable"))


if __name__ == "__main__":
    main()
