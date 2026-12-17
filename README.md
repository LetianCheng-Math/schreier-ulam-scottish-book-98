# Two smooth generators on a closed ball

[Paper (7 pages)](output/pdf/paper.pdf) · [LaTeX](paper.tex) · [Historical scope and search record](literature/README.md) · [Checks](check.py)

**Research draft by Letian Cheng.** A proposed answer to the first question of Schreier and Ulam in Scottish Book Problem 98 (1935), with a distinction between approximation and exact generation.

For every $n\ge 1$, let $B$ be the closed unit ball in $\mathbb R^n$. There exist two fixed smooth self-maps of $B$ whose compositions approximate every continuous self-map uniformly. One may take

$$A(x)=\frac{e_1}{2}+\frac{x}{8}.$$

Only the other map $G$ stores information about the targets. For any chosen sequence of smooth maps $F_j:B\to B^\circ$, a single smooth $G$ can be chosen so that, for suitable integers $m_j$,

$$F_j=G\circ A\circ G^{m_j+1}\circ A\circ G^j\circ A^2.$$

The first part of the word sends the input to a small ball indexed by $j$. The stored value is so small that all derivatives converge at the accumulation point. Repeated doubling restores its size. A final smooth map returns the target while keeping the entire ball invariant.

## What the proof gives

| Question | Result | Pages |
| --- | --- | --- |
| Minimum number of smooth generators for uniform density | Two, also giving density for smooth targets in the smooth topology | 1–3 |
| Regularity of the same approximation pair | A single pair can belong to every Gevrey class of order greater than one | 4 |
| Can arbitrary countable families be represented exactly? | Two generators suffice for smooth targets with images in the interior and for unrestricted Lipschitz maps with Lipschitz generators | 2–3, 6 |
| What happens for arbitrary smooth self-maps? | The Sierpiński rank is infinite on every compact positive-dimensional smooth manifold with nonempty boundary | 5–6 |

## Scope and checks

The printed English entry defines analytic to mean infinitely differentiable. It uses the word *sphere*. The authors' earlier paper distinguishes the solid ball from its boundary. We give both answers. On the boundary sphere the degree obstruction rules out any finite family. The separate question about injective generators and the real-analytic version are outside this claim.

The argument was developed with AI assistance. It invokes no unproved conjecture. It has not been independently refereed or verified in Lean. The [literature notes](literature/README.md) explain the earlier continuous case and the limits of the prior-art search. No priority claim is made.

Run `python check.py` for exact rational checks on the constants and sample compositions. Run `python build.py` to rebuild the paper with pdfLaTeX, ReportLab, pypdf and PyMuPDF. The build script checks the page count, navigation and layout. Neither script verifies the mathematical proof.
