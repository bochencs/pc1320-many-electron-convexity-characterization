# PC-1320 — Definability and sharp Borel bounds for electron-number convexity

This note gives partial results for OpenRSI Physics Commons issue **#3020** (PC-1320, Lewin Open Problem 2). It studies general external scalar potentials. **The open molecular case with integer nuclear charges singled out by the problem source is not addressed.** The results give neither an excess-charge criterion nor a geometric rule for nuclear configurations.

For three-dimensional spin-$\tfrac12$ electrons with kinetic energy $-\tfrac12\Delta$ and Coulomb repulsion, write $E(V,n)$ for the antisymmetric spectral bottom and $E(V,0)=0$. Convexity means $2E(V,n)\le E(V,n-1)+E(V,n+1)$ for every $n\ge1$. Strict failure means the reverse strict inequality at some $n$.

## Results for general potentials

* **Definability upper bound.** For the standard semibounded form realization, equations (1)–(3) in [the proof](PROOF.md) rewrite the variational definition of the energies as a countable $\Pi^0_3$ test for convexity on the potential alone. Each finite test uses rational polynomial signs in integrals of clipped functions of $V$ over bounded dyadic cubes. The full test has three countable quantifier blocks and provides no decision procedure.
* **Sharp Borel bounds.** For this realization the following classes are complete under continuous reductions from bit strings (Wadge reductions). The levels are relative to the indicated spaces of admissible potentials.

| Topology | Convexity | Strict failure |
| --- | --- | --- |
| Local convergence in measure | $\Pi^0_3$-complete | $\Sigma^0_3$-complete |
| Local $L^1$ convergence on locally integrable potentials | $\Pi^0_2$-complete | $\Sigma^0_2$-complete |

Equation (4) expresses strict failure in the second row as a countable union of closed convex regions. For the matching lower bounds, infinitely many active remote wells force exact linearity (6), while finitely many force a strict violation (7). A positive barrier supported on a set of arbitrarily small volume can make an individual well inactive. All examples are smooth and share a lower bound. Those for the second row are uniformly bounded in absolute value. The proof also treats direct operator sums separately.

## Verification

Run the finite checks and Lean lemmas with a matching Mathlib installation.

```sh
python3 -I -B verify_pc1320.py
sh check_lean.sh
```

The Python checks cover finite arithmetic and combinatorics. Lean verifies selected algebraic and logical implications. The continuum estimates and continuity proofs are in [PROOF.md](PROOF.md).
