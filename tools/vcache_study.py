#!/usr/bin/env python3
"""Verified-granule cache study: a microarchitectural cache of 16-byte memory granules whose capability MAC has already been verified.
When a register is loaded from a granule in the cache its verified bit is set without a MAC; any store to the granule, a key change,
an isolated-call spill or eviction removes it. Nothing is stored in memory, nothing is architecturally visible, and results are
bit-identical with the cache off (checked by the differential fuzzer). Measures MAC computations on the three capability-in-memory
workloads for cache sizes from 1 KiB to 256 KiB of granules. Output: docs/paper/vcache.json."""
import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, root); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cyclemodel as cm, macro_bench as mb
from veylith import asm
from veylith.machine import Machine

SIZES = [0, 64, 256, 1024, 4096, 16384]          # granules of 16 bytes: 0, 1, 4, 16, 64, 256 KiB


def run_list(cap_src, granules):
    m = Machine(1 << 20)
    if granules:
        m.enable_vcache(granules)
    m.load(asm.assemble(cap_src)); m.run(40_000_000)
    assert m.stop_reason == "halt"
    return m


def run_bst(granules):
    mem, expect, _ = mb.bst_build(True)
    m = Machine(1 << 20)
    if granules:
        m.enable_vcache(granules)
    m.load(asm.assemble(mb.bst_program(True)))
    for a, v in mem.items():
        m.ram[a:a + 16] = v.to_bytes(16, "little")
    m.run(40_000_000)
    assert m.stop_reason == "halt" and m.v[26] == expect
    return m


def study():
    jobs = {"linked list (128 nodes, 40 passes)": lambda g: run_list(cm.list_walk(True, 40), g),
            "linked list (16384 nodes, 2 passes)": lambda g: run_list(cm.list_walk(True, 2, 16384), g),
            "binary search tree (4096 nodes)": run_bst}
    out = []
    for name, fn in jobs.items():
        row = {"workload": name, "sizes": {}}
        for g in SIZES:
            m = fn(g)
            row["glyphs"] = m.cycles; row["uses"] = m.cstats["uses"]
            row["sizes"][str(g)] = {"macs": m.cstats["macs"], "vhits": m.cstats["vhits"]}
        out.append(row); print(name, {k: v["macs"] for k, v in row["sizes"].items()}, flush=True)
    return out


def main():
    rows = study()
    json.dump({"granules": SIZES, "rows": rows}, open(os.path.join(root, "docs/paper/vcache.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
