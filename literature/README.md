# Scope and prior-art search

This record describes a search made on 17 December 2026. The search found no public claim in the checked material that proves the smooth closed-ball statement in all dimensions. Earlier theorems establish the continuous-generator case. A negative search cannot settle priority.

## Identifying the problem

- [Ulam's English transcription, printed p. 28, Problem 98](https://www.osti.gov/servlets/purl/7218289#page=34) gives the question and specifies infinite differentiability. The entry itself is undated. [Roman Duda, p. 57](https://www.ams.org/bookstore/pspdf/hmath-40-prev.pdf#page=16) places the first 110 entries in 1935.
- The English word *sphere* creates an ambiguity. See [Schreier and Ulam (1934), pp. 102–103](https://matwbn.icm.edu.pl/ksiazki/fm/fm23/fm2319.pdf) for the explicit definition of the solid ball and its distinction from the boundary. This supports the ball interpretation but does not resolve the missing linguistic evidence by itself.
- [Mauldin's second edition, p. 183](https://doi.org/10.1007/978-3-319-22897-6) retains a remark listing the first question as open. It is a historical status report. The [Functor Foundation statement](https://github.com/Functor-Foundation/scottish-book/blob/3b3f0b51282389a4199d029e2d7769605f7503fe/FormalConjectures/ScottishBook/98.lean) makes the same ball interpretation and separately explains the degree argument for the boundary sphere. Its main Lean statement has a proof placeholder in this snapshot.

## What is classical

[Schreier and Ulam](https://doi.org/10.4064/fm-23-1-102-118) treat finite continuous generation for approximation. [Jarník and Knichal (1935)](https://dml.cz/manakin/handle/10338.dmlcz/500746) give a two-generator theorem on the interval. [Magill (1980), Theorems 1.1, 1.2 and 1.6](https://www.mathnet.ru/eng/rm3374) records these developments and the exact continuous countable-family result on cells due independently to Cook and Ingram and to Subbiah. In particular, neither the number two for continuous maps nor encoding a sequence by composition is claimed here as a discovery.

The smooth approximation proof combines an independently adjustable amplitude with an exactly reversible scaling on a small region. For arbitrary smooth targets, the contact-order obstruction rules out even a finite family of smooth generators containing the indicated countable set. A statement about continuous generators gives neither implication.

## GitHub checks

[The branch manifest](branches.csv) lists the commit actually inspected for each branch. Counts include forks and repeated commits. Branches change while a search runs. A branch head here is a snapshot, not a complete historical archive.

| Search scope | Repositories | Branches | Nondefault branches |
| --- | ---: | ---: | ---: |
| Content search on branch tips | 35 | 728 | 693 |
| File paths on branch tips | 3 | 95 | 92 |

- The content search covered 654 distinct tip commits. It included MathNotSlop, solved-conjectures, 15 forks of solved-conjectures, Toolbloxindex/solved-problems, kiwi-math-slopdrop, Topology-Open-Problems, AI-Has-Taste, formal-conjectures and Scottish Book projects. Identical file objects were deduplicated. Text and extractable PDF text were matched with patterns for the authors, problem number, Jarník and Knichal, Sierpiński rank, semigroups and smooth approximation. Selected hits were inspected for the actual theorem. Scanned images, general binary files and files above 30 MB were outside that search. The three oversized files were compressed certificates.
- The path search covered openai/math, google-deepmind/formal-papers and wustep/maths. For facebookresearch/atlas-lean, separately from the table, the search screened 22,428 public branch names, selected partial directory listings and indexed code. It did not read the contents of every branch there.
- The search also used indexed GitHub code, README and issue searches and multilingual web queries. Priority checks included both the Scottish Book label and the terminology of semigroups of continuous self-maps. Indexes can miss recent uploads, private work and differently titled results.

### Specific comparison with the Chuyang Chen repository

The [linked repository](https://github.com/chuyangchen-math/mathematical-research-notes/tree/015f4577774ee6427dc34f1962a6797c6138df29) had one public branch and the tag [v1.0](https://github.com/chuyangchen-math/mathematical-research-notes/tree/v1.0). All 30 reachable commits were searched, covering 293 distinct text blobs and 12 PDF blobs. The [Problem 129 paper](https://github.com/chuyangchen-math/mathematical-research-notes/blob/015f4577774ee6427dc34f1962a6797c6138df29/notes/problem-129/paper.tex#L49-L83) claims a counterexample to Nikliborc's question about the Newtonian potential of a shell. It was excluded as a research target. The two Ulam notes about [escape time](https://github.com/chuyangchen-math/mathematical-research-notes/tree/015f4577774ee6427dc34f1962a6797c6138df29/notes/problem-164) and [greedy matching](https://github.com/chuyangchen-math/mathematical-research-notes/tree/015f4577774ee6427dc34f1962a6797c6138df29/notes/problem-165) concern different questions. The search did not assess the validity of those papers.
