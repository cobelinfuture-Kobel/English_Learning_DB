# MR136 research archive and reproduction guide

Original research commit: 6dfcdf03c6d0bcee9e3ae79a3a92aadd3741f8de. MR135 frozen baseline: 8186b0c74b8276685085645c3b7532fd04add562.

- MR136_method_audit.json: pinned external commits, 17 file paths and blob hashes, paper URLs, source-code analysis, limitations and method decisions.
- benchmark.py: exact project-authored component experiment from the original ZIP.
- benchmark_result.json: exact complete original output, including source IDs, all permutations, counterexamples.
- Meeting record: [cumulative log](../../../meetings/2026-12-12_EGP_GIU_A1_B2_RESEARCH.md).

Input: ELS_R06_G04_Application02.zip, https://drive.google.com/file/d/1ACuYPth3Azq8rliMq_Rzx71EnOhTBFHY/view?usp=drivesdk
Archive SHA256 012e7da51c2a4729afd81b346df969c4e27824aa42e4da573e2c889ba2ebe64a
SQLite SHA256 c5e98d49928768d8b5c009428147f0bceaa92f142e22e570e350a8728b236817

Run: python benchmark.py /path/to/ELS_R06_G04_Application02.zip reproduced_result.json

Original scikit-learn version 1.8.0. Python and NumPy versions not recorded. Compare output SHA256 158b75dba89fe6c24493a055e25b3a68b79b0fd959791b6fb123353a5fe306e8; script SHA256 56fef36b6e0ba4c534b33de6d8478fb52c8d429759db93942991ebe834773ae0. Archive verifies original bytes, not a new run.

Third-party source and paper copies NOT embedded; reread pinned source commit/path/blob, verify licensing and access before archival copies. Paper URLs may change. LCPRE full text blocked in MR136. Component research only: no full upstream runs, no independent labels or learner validation. No change to MR135, no formal admission; G05 LOCKED. Next MR137.
