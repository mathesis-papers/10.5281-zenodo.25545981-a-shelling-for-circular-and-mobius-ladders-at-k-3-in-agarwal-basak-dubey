Three-cut complexes of ladders

Build the self-contained note with Tectonic 0.17.0 by running
    tectonic note.tex
The first invocation may download LaTeX packages.

Run the finite check with Python 3.9 or later using
    python3 check.py
For n = 4 with t = 1 and for 5 <= n <= 12 with t in {0,1}, the script tests
connectivity by graph traversal, orders the complements of disconnected
triples, and checks every earlier and later facet pair for a common ridge
witness as in Section 2. The expected total is 8131928 pairs.

Theorem 1 has a Lean proof for both seams and all n >= 5. Proposition 2
and Corollaries 3 and 4 have written proofs in the note. The finite tests
check the indicated ladder orders.

Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
