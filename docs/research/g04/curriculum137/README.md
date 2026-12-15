# MR137 — existing 64-group scope refinement
Baseline: ef33daf2636a1a5af2b43ff55af92f81540f1f72. No architecture expansion. This is research-only, not a formal syllabus.

The JSON conserves all 371 grouped EGP rows and splits each packet into candidate instructional scopes. 19 rows have detailed source-level review; 352 remain descriptor-scope candidates, not fully validated dependency or semantic admission. All 29 excluded EGP rows and 16 historical N gaps retain their restrictions. Do not treat scope count as lesson count. No hard dependencies are asserted.

Reproduction: Python standard library only; run `python validate_scope.py /path/to/ELS_R06_G04_Application02.zip ../curriculum134/MR134_acceptance_contract.json MR137_scope_refinement.json` from this directory. The pinned archive is at https://drive.google.com/file/d/1ACuYPth3Azq8rliMq_Rzx71EnOhTBFHY/view?usp=drivesdk . Structural partition and hold tests executed in the current tool runtime against pinned MR134/MR133; supplied Python checker is not yet run against the GitHub JSON. Record that limitation; no CI or full pedagogical validation. Original descriptions are referenced by ID, not redistributed in full. Source grammar citations and counterexamples are in JSON.

Next MR138 cross-group composition and teaching sequence comparison with explicit dependency gaps. Read cumulative meeting record and global research policy in JSON.
