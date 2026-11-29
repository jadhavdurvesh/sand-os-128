#!/usr/bin/env python3
"""Cross-check the headline numbers quoted in the letter's abstract and conclusion against the measured JSON files."""
import json, os, re, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(root, "docs/paper")
J = lambda n: json.load(open(os.path.join(D, n)))


def claims():
    cm, cc, mc, vc = J("cyclemodel.json"), J("compiled.json"), J("macro.json"), J("vcache.json")
    arrays = [m["sigil_noflags"]["8"] for m in cm["model"][:4] + cc["model"]]
    bst = [r for r in mc["rows"] if r["workload"].startswith("binary search tree")][0]
    mb = [m for r, m in zip(mc["rows"], mc["model"]) if r["workload"].startswith("binary search tree")][0]
    v = [r for r in vc["rows"] if r["workload"].startswith("binary search tree")][0]
    sl = lambda k: round(100 * 8 * v["sizes"][k]["macs"] / v["glyphs"])
    tag64 = max(100 * 30 * r["tag_misses"]["64"] / r["glyphs_cap"] for r in cm["rows"] + cc["rows"] + mc["rows"])
    return {"array slowdown min": (round(min(arrays)), 74), "array slowdown max": (round(max(arrays)), 194),
            "BST MAC share %": (round(100 * bst["macs_flags"] / bst["cap_uses"]), 49), "BST slowdown": (round(mb["sigil_flags"]["8"]), 126),
            "BST with 16K cache": (sl("1024"), 31), "BST with 64K cache": (sl("4096"), 16), "tag cache 64 lines max <0.7": (tag64 < 0.7, True),
            "4-line tag cache max": (round(max(100 * 30 * r["tag_misses"]["4"] / r["glyphs_cap"] for r in mc["rows"])), 193)}


if __name__ == "__main__":
    bad = {k: v for k, v in claims().items() if v[0] != v[1]}
    for k, (got, want) in claims().items():
        print(f"{k:32s} measured {got} quoted {want}", "OK" if got == want else "MISMATCH")
    sys.exit(1 if bad else 0)
