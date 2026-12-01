#!/usr/bin/env python3
"""Refresh the measured columns and the routing amounts of PRESETS.md.

    VesselCheck check /tmp/check > check.txt
    tools/presets_md.py check.txt

Reads the audit table VesselCheck prints and Presets/FactoryBank.xml; rewrites PRESETS.md in place.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MINUS = "−"


def num(x):
    return x.replace("-", MINUS)


def main():
    rows = {}
    for line in open(sys.argv[1], encoding="utf-8"):
        # name (27 columns) category (10) LUFS TP stress-TP vel MW AT ...
        v = line[37:].split()
        if len(v) > 8 and re.fullmatch(r"-?\d+\.\d", v[0]):
            rows[line[:27].strip()] = v[:6]

    routes = {}
    bank = (ROOT / "Presets/FactoryBank.xml").read_text(encoding="utf-8")
    for m in re.finditer(r'<Preset name="([^"]+)"(.*?)</Preset>', bank, re.S):
        p = dict(re.findall(r'id="(\w+)" v="([^"]+)"', m[2]))
        routes[m[1]] = [[float(p.get(f"{s}_amt{i}", 0)) for i in (1, 2) if p.get(f"{s}_dest{i}", "None") != "None"]
                        for s in ("vel", "mw", "at")]

    out, done = [], set()
    for line in (ROOT / "PRESETS.md").read_text(encoding="utf-8").split("\n"):
        m = re.match(r"\| \*\*([^*]+)\*\*", line)
        if m and m[1] in rows:
            name, c = m[1], line.split(" | ")
            for col, amts in zip((2, 3, 4), routes[name]):
                it = iter(amts)
                old = re.findall(r"[+−]\d+%", c[col])
                if len(old) != len(amts):
                    print(f"{name}: {c[col]!r} does not list the {len(amts)} routes of the bank")
                    continue
                c[col] = re.sub(r"[+−]\d+%", lambda _: (lambda a: f"{MINUS if a < 0 else '+'}{round(abs(a) * 100)}%")(next(it)), c[col])
            v = rows[name]
            c[5:8] = [num(x) for x in v[:3]]
            c[8] = f"{v[3]} / {v[4]} / {v[5]} |"
            line = " | ".join(c)
            done.add(name)
        out.append(line)
    (ROOT / "PRESETS.md").write_text("\n".join(out), encoding="utf-8")
    print(f"{len(done)} rows updated, not in PRESETS.md: {sorted(set(rows) - done)}")


if __name__ == "__main__":
    main()
