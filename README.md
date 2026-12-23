# A shelling for circular and Möbius ladders at k = 3 in Agarwal, Basak, Dubey and Ghosh's question

**Authors:** Haobo Ma, Wenlin Zhang

We answer Question 9.3 of Agarwal, Basak, Dubey and Ghosh (arXiv:2612.16996v1, §9.3, p. 32) affirmatively for k = 3 by constructing a shelling for both the circular and the Möbius ladder on 2n vertices for every n ≥ 5. We group disconnected triples by their least vertex and order their complements accordingly. The first vertex has three later neighbors, so we move the triple of these neighbors to the end and give one of them priority in the second block. The same construction works for a connected graph of maximum degree three whenever a vertex has three independent neighbors, two of which have just one common neighbor.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25545982](https://doi.org/10.5281/zenodo.25545982)
- Concept DOI: [https://doi.org/10.5281/zenodo.25545981](https://doi.org/10.5281/zenodo.25545981)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [agarwal-basak-dubey-ghosh-ladder-cut3-shellability](https://mathesis-omega-research.apps.chrono-ai.fun/papers/agarwal-basak-dubey-ghosh-ladder-cut3-shellability?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A shelling for circular and Möbius ladders at k = 3 in Agarwal, Basak, Dubey and Ghosh's question. Mathesis, version 2. https://doi.org/10.5281/zenodo.25545982

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73c513f02c33ef5ddbfe8d50c1f977642d2dd44/D5/S3/Combinatorics/Graph/LadderCut/LadderCut3Shelling.lean#L553) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73c513f02c33ef5ddbfe8d50c1f977642d2dd44/D5/S3/Combinatorics/Graph/LadderCut/LadderCut3Shelling.lean#L553) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73c513f02c33ef5ddbfe8d50c1f977642d2dd44/D5/S3/Combinatorics/Graph/LadderCut/LadderCut3Shelling.lean#L553) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73c513f02c33ef5ddbfe8d50c1f977642d2dd44/D5/S3/Combinatorics/Graph/LadderCut/LadderCut3Shelling.lean#L553) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
