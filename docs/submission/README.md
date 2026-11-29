# Submission package: IEEE Computer Architecture Letters

Manuscript: `docs/paper/sigil-letter.tex` (3 pages in a generic two-column layout; limit is 4 pages including references).
Long version: `docs/paper/veylith-128.tex` (10 pages; for arXiv or a venue without a page limit).

## Before submitting (author actions)
1. **Port to the IEEE template** (`IEEEtran`, via the IEEE Template Selector); re-check the page count (<= 4 including references).
2. **Author list of reference "Toward Practical 128-Bit General Purpose Microarchitectures"** is not in the bibliography (could not be retrieved); the letter does not cite it. Add it only if you cite it.
3. **Read the C3 paper in full** (Cryptographic Capability Computing, MICRO 2021) and the Intel patent; the related-work sentence about them is written from metadata and summaries.
4. **AI-assistance disclosure.** This work, including code, experiments and text, was developed with substantial assistance from an AI assistant (Claude). IEEE's author guidelines ask authors to disclose AI-generated content in the acknowledgments section; check the current wording at submission and add a sentence such as: "Portions of the software, experiments and text were produced with the assistance of Claude (Anthropic); the author reviewed and takes responsibility for all content." You are responsible for the claims, so re-run `python tools/check_claims.py` and re-verify the numbers yourself.
5. **Independent read** by someone who did not write it; ask them to look for claims that outrun the evidence.
6. Reproduce: `python3 -m unittest discover -s tests`; `python3 tools/cyclemodel.py`, `compiled_study.py`, `macro_bench.py`, `vcache_study.py`, `synth_mac.py` (needs `pip install yowasp-yosys`), `paper_numbers.py`, `check_claims.py`.
7. Tag a release of the repository (code and data availability statement) and cite the commit.

## Suggested cover note
Dear Editor, I submit "Amortizing MAC Checks in Tag-Free 128-Bit Capabilities: An Emulation Study" for consideration as a letter. It measures what a tag-free, MAC-authenticated capability costs per use on an all-128-bit research ISA with two cross-checked implementations, evaluates a per-register verified bit and a verified-granule cache, and compares against a CHERI-style tag cache over eighteen workloads. The result is mixed and reported as such: array code needs almost no MAC checks, pointer-rich code does, and a modest tag cache is faster on these workloads. All code, data and scripts are public. The study is emulation-only with parametric latencies; I state these limits in the text. The work has not been submitted elsewhere. Sincerely, Durvesh M. Jadhav (ORCID 0009-0003-3779-2857).

## Likely reviewer objections (and the honest answers)
- *No real timing:* correct; MAC latency is a parameter, gate depth is unoptimised. A synthesis flow with a process library is the main missing evidence.
- *Small workloads:* correct; kernels up to ~10^6 instructions and 512 KiB. No real application or OS workload.
- *Tag cache wins:* correct on these workloads; the letter says so and gives non-cycle reasons to consider MAC capabilities (not quantified).
- *Novelty:* tag-free authenticated capabilities exist (C3, sealed pointers, Intel patent); the letter claims only the measurement, the verified bit/granule cache evaluation and the platform, and says the search was not exhaustive.
