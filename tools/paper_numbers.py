#!/usr/bin/env python3
"""docs/paper/evidence.json -> docs/paper/numbers.tex (LaTeX macros), so the paper's numbers cannot drift from the measurements."""
import json, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ev = json.load(open(os.path.join(root, "docs/paper/evidence.json"))); b = ev["bench"]
wl = json.load(open(os.path.join(root, "docs/paper/workloads.json")))
M = {
 "UnitTests": ev["unit"]["tests"], "FuzzPrograms": ev["differential"]["programs"], "FuzzDivergences": ev["differential"]["divergences"],
 "FactNative": b["factorial_34"]["native128_glyphs"], "FactLimb": b["factorial_34"]["limb64_glyphs"], "FactRatio": b["factorial_34"]["ratio"],
 "SyscallCost": b["syscall_getpid"]["extra_glyphs_per_call"], "YieldCost": b["yield_context_switch"]["extra_glyphs_per_yield"],
 "FrameBytes": b["yield_context_switch"]["register_frame_bytes"], "TimerCost": b["preemption"]["kernel_glyphs_per_timer_trap"],
 "Quantum": b["preemption"]["quantum_glyphs"], "Overhead": round(100 * b["preemption"]["overhead_fraction"], 1),
 "SigilGuesses": b["sigil"]["random_guesses_tried"], "SigilAccepted": b["sigil"]["random_guesses_accepted"], "Avalanche": b["sigil"]["avalanche_mean_mac_bits_flipped"],
 "IsoWords": b["sigil_gate"]["isolated_call_register_quads_spilled_and_restored"], "GateCall": b["sigil_gate"]["glyphs_per_gate_call_counter_service"], "GateRatio": round(b["syscall_getpid"]["extra_glyphs_per_call"] / b["sigil_gate"]["glyphs_per_gate_call_counter_service"]),
 "SortFrac": wl["capability_access_fraction_of_sort"], "SortOne": wl["sensitivity_percent_slowdown_if_each_capability_access_costs_k_extra_cycles"]["1"], "SortFour": wl["sensitivity_percent_slowdown_if_each_capability_access_costs_k_extra_cycles"]["4"],
 "KernelBytes": b["images"]["kernel_image_bytes"], "Opcodes": b["images"]["veylith_opcodes"],
}
nice = {"python_json_re_decimal": "Python (json, re, decimal)", "gcc_compile_veylith_vm": "gcc compiling \\texttt{veylith-vm.c}", "tar_gzip_repo": "tar and gzip of the repository", "sort_and_uniq": "sort and uniq, 200k lines", "git_log_and_diff": "git log and diff"}
fr = json.load(open(os.path.join(root, "docs/paper/fragmentation.json")))
FRAGROWS = "\n".join(nice[k] + " & " + f'{v["allocations"]:,}'.replace(",", "\\,") + f' & {v["internal_fragmentation_percent_by_mantissa_bits"]["0"]} & {v["internal_fragmentation_percent_by_mantissa_bits"]["2"]} & {v["internal_fragmentation_percent_by_mantissa_bits"]["6"]} & {v["implemented_length_multiplier_internal_fragmentation_percent"]} & {v["buddy_peak_overhead_percent"]}\\\\' for k, v in fr.items())
cm = json.load(open(os.path.join(root, "docs/paper/cyclemodel.json")))
def short(n): return n.split(" (")[0]
CYC = "\n".join(f'{short(r["workload"])} & {r["glyphs_raw"]:,} & {r["glyphs_cap"]:,} & {r["cap_uses"]:,} & {r["macs_flags"]:,} & {100 * (1 - r["macs_flags"] / r["macs_noflags"]):.0f}\\%\\\\'.replace(",", "\\,") for r in cm["rows"])
OVH = "\n".join(f'{short(r["workload"])} & ' + " & ".join(f'{m["sigil_noflags"][L]:.1f} & {m["sigil_flags"][L]:.1f}' for L in ("2", "8")) + f' & {m["tagcache_4lines"]["30"]:.2f} & {m["tagcache_64lines"]["30"]:.2f}\\\\' for r, m in zip(cm["rows"], cm["model"]))
DIRT = "\n".join(f'{short(r["workload"])} & {r["dirty_mean"]} & {r["dirty_max"]} & {r["touched_mean"]} & {r["touched_max"]}\\\\' for r in cm["rows"])
cc = json.load(open(os.path.join(root, "docs/paper/compiled.json")))
COMP = " ".join((f'{short(r["workload"])} & {r["glyphs_raw"]:,} & {r["glyphs_cap"]:,} & {r["cap_uses"]:,} & {r["macs_flags"]} & {m["sigil_noflags"]["8"]:.0f} & {r["dirty_max"]}' + chr(92) * 2).replace(",", chr(92) + ",") for r, m in zip(cc["rows"], cc["model"]))
LET = " ".join((f'{short(r["workload"])} & {r["cap_uses"]:,} & {r["macs_flags"]:,} & {m["sigil_noflags"]["8"]:.0f} & {m["sigil_flags"]["8"]:.0f} & {m["tagcache_4lines"]["30"]:.1f} & {m["tagcache_64lines"]["30"]:.1f}' + chr(92) * 2).replace(",", chr(92) + ",") for r, m in zip(cm["rows"], cm["model"]))
LETC = " ".join((f'{short(r["workload"])} & {r["cap_uses"]:,} & {r["macs_flags"]} & {m["sigil_noflags"]["8"]:.0f} & {r["dirty_max"]}' + chr(92) * 2).replace(",", chr(92) + ",") for r, m in zip(cc["rows"], cc["model"]))
mc = json.load(open(os.path.join(root, "docs/paper/macro.json")))
def nm(n): return n.replace("breadth-first search", "BFS").replace("longest common subsequence", "LCS").replace("sparse mat-vec, CSR", "SpMV (CSR)").replace("binary search tree", "BST").replace("3-point stencil", "stencil").split(" (")[0]
MAC = " ".join((f'{nm(r["workload"])} & {r["footprint_bytes"] // 1024} & {r["cap_uses"]:,} & {r["macs_flags"]:,} & {m["sigil_noflags"]["8"]:.0f} & {m["sigil_flags"]["8"]:.0f} & {100 * 30 * r["tag_misses"]["4"] / r["glyphs_cap"]:.1f} & {100 * 30 * r["tag_misses"]["16"] / r["glyphs_cap"]:.1f} & {100 * 30 * r["tag_misses"]["64"] / r["glyphs_cap"]:.1f}' + chr(92) * 2).replace(",", chr(92) + ",") for r, m in zip(mc["rows"], mc["model"]))
vc = json.load(open(os.path.join(root, "docs/paper/vcache.json")))
def vname(n): return n.replace("linked list (128 nodes, 40 passes)", "list, 128 nodes").replace("linked list (16384 nodes, 2 passes)", "list, 16384 nodes").replace("binary search tree (4096 nodes)", "BST, 4096 nodes")
def vrow(r):
    z = r["sizes"]; g = r["glyphs"]; f = lambda k: f'{z[k]["macs"]:,}'.replace(",", chr(92) + ",")
    sl = lambda k: f'{100 * 8 * z[k]["macs"] / g:.0f}'
    return (f'{vname(r["workload"])} & {f("0")} & {f("256")} & {f("1024")} & {f("4096")} & {f("16384")} & {sl("0")} & {sl("1024")} & {sl("4096")}' + chr(92) * 2)
VC = " ".join(vrow(r) for r in vc["rows"])
with open(os.path.join(root, "docs/paper/numbers.tex"), "w") as f:
    f.write("\\newcommand{\\VcRows}{" + VC + "}\n")
    f.write("\\newcommand{\\MacroRows}{" + MAC + "}\n")
    f.write("\\newcommand{\\LetCompRows}{" + LETC + "}\n")
    f.write("\\newcommand{\\LetRows}{" + LET + "}\n")
    f.write("\\newcommand{\\CompRows}{" + COMP.replace("\\n", " ") + "}\n")
    f.write("\\newcommand{\\CycRows}{" + CYC.replace("\n", " ") + "}\n")
    f.write("\\newcommand{\\OvhRows}{" + OVH.replace("\n", " ") + "}\n")
    f.write("\\newcommand{\\DirtRows}{" + DIRT.replace("\n", " ") + "}\n")
    f.write("\\newcommand{\\FragRows}{" + FRAGROWS.replace("\n", " ") + "}\n")
    for k, v in M.items():
        f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
print(open(os.path.join(root, "docs/paper/numbers.tex")).read())


def add_hline_variants():
    """Journal template wants full cell borders: emit \\XH versions of the table-row macros with a rule after every row."""
    import re
    path = os.path.join(root, "docs/paper/numbers.tex"); text = open(path).read(); extra = []
    for name in ("LetRows", "LetCompRows", "MacroRows", "VcRows"):
        m = re.search(r"\\newcommand\{\\" + name + r"\}\{(.*)\}\n", text)
        if m:
            extra.append("\\newcommand{\\" + name + "H}{" + m.group(1).replace("\\\\", "\\\\ \\hline") + "}\n")
    open(path, "w").write(text + "".join(extra))


add_hline_variants()

