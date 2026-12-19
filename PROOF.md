# Definability and sharp Borel bounds for electron-number convexity in general external potentials

## Abstract

For general external scalar potentials and the standard energy form we give a definability upper bound and matching Borel lower bounds. Equations (1)–(3) recode the variational definition of the spectral bottom as a countable \(\Pi^0_3\) characterization of electron-number convexity using the potential alone. The same rational polynomial tests on clipped integrals over bounded three-dimensional dyadic cubes work for all admissible potentials. Convexity is \(\Pi^0_3\)-complete under local convergence in measure. For locally integrable potentials with local \(L^1\) convergence, strict failure is \(\Sigma^0_2\)-complete and convexity is \(\Pi^0_2\)-complete. Smooth potentials with a common lower bound suffice for the reductions. The third-level construction uses repulsive barriers of vanishing volume.

These are partial results for OpenRSI Physics Commons #3020 (PC-1320). The countable reformulation gives no decision procedure or geometric rule. It does not address the integer-charge molecular case singled out as open by the problem source or settle the associated excess-charge question.

## Statement and interpretation

Write \(E(V,n)\) for the antisymmetric \(n\)-electron spectral bottom, with \(E(V,0)=0\). Let \(\mathcal C\) consist of potentials for which
\[
 2E(V,n)\le E(V,n-1)+E(V,n+1)\qquad(n\ge1).
\]
Its relative complement \(\mathcal F\) consists of potentials with a strict violation at some \(n\). All Borel levels are relative to the indicated admissible potential space, with a fixed realization in every sector. We use \(\Sigma^0_2\) for countable unions of closed sets, \(\Pi^0_2\) for their complements and \(\Pi^0_3\) for countable intersections of \(\Sigma^0_2\) sets.

Here and below functions are identified almost everywhere. The standard energy form for the Hamiltonian in the question is
\[
 q_n(u)=\tfrac12\|\nabla u\|^2+
 \int\left(\sum_i V(x_i)+\sum_{i<j}|x_i-x_j|^{-1}\right)|u|^2 .
\]
Integration includes summation over two spin values per variable. Use antisymmetry in the combined variables. The finite energy domain is
\[
 {\cal D}_n=\{u\in H^1_{\rm a}:\int\sum_i |V(x_i)|\,|u|^2<∞\}.
\]
The test applies whenever the scalar Hamiltonian is the semibounded form sum, including the closure of this form. No relative bound strictly below one, local integrability, decay, eigenfunction, or binding hypothesis is imposed. The only fact needed about the realization is that the spectral bottom is the infimum on unit vectors of this domain. This follows for a form closure by density in the shifted form norm and the spectral theorem, since the spectral projection onto \([E,E+\varepsilon]\) is nonzero for each \(\varepsilon>0\) at the spectral bottom \(E\). For locally integrable potentials we prove below that the same infimum results from smooth compact tests. We also give a version for a directly defined semibounded self-adjoint operator sum or its unique self-adjoint closure. Whenever both constructions apply they agree, as the form operator extends the arithmetic sum on its common domain. Adding extra boundary or point-interaction data would change the specified Hamiltonian.

Grouping the external terms before requiring absolute integrability gives the same finite form domain. Write \(G=\sum_i V(x_i)\) and \(S_i=G-V(x_i)\). If \(\int|G||u|^2\) is finite, then almost every one-particle slice is in the kinetic domain and has finite absolute potential integral by \(|V(x_i)|\le|G|+|S_i|\), since \(S_i\) is constant on that slice. Write \(V_-=\max(0,-V)\). Where \(S_i<0\), we have \(V_-(x_i)\le|G|\). Where \(S_i\ge0\), the positive part of \(V(x_i)\) is bounded by \(|G|\), so the one-particle form lower bound \(-C\) yields on each such slice
\[
 \int V_-(x_i)|u|^2 \le \tfrac12\|\nabla_i u\|^2+C\|u\|^2+\int |G||u|^2 .
\]
Integrate in the remaining variables. All negative terms are integrable, hence so are the positive terms.

### The test

Record, for every bounded dyadic cube \(Q\) and positive integer \(k\),
\[
 a_{Q,k}=\int_Q \min(|V|,k),\qquad
 b_{Q,k}=\int_Q\min(V_-,k).
\]
For each \(n\ge0\) and rational \(r\), a label \(f=(R,s,t)\) consists of positive integers \(R,s\) and a rational \(t<r\). A second label \(z=(k,A,d,\delta,p)\) consists of positive integers \(k,A,d,p\) and a positive rational \(\delta\). The following finite rule defines \(P_n(f,z)\). It is a conjunction of **strict positive signs** of rational polynomials in finitely many records. A constant true or false sign can use \(1\) or \(-1\), respectively. At \(n=0\) use the constant test \(0>t\).

For \(n>0\), form the following universal array on the cube \(B=(-R,R)^3\).

1. Use the spatial factors \(R^{-1/2}\sin(\pi j(x+R)/(2R))\), one in each of the three coordinates, with \(1\le j\le d\) independently. Adjoin the two spin basis vectors. Take all normalized alternating products of \(n\) distinct resulting functions in a fixed order, meaning determinants divided by \(\sqrt{n!}\). Call them \(u_\alpha\). Reject the label if this list is empty.
2. The diagonal entry for each product starts at \(\pi^2/(8R^2)\) times the sum of all its squared indices. Other entries start at zero. Add the integral of \(u_\alpha u_\beta\) times
\[
 \sum_i[\min(|V(x_i)|,k)-2\min(V_-(x_i),s)]
       +\sum_{i<j}\min(A,1/|x_i-x_j|).
\]
The capped pair kernel equals \(A\) at coincidence. Use a **symmetric rational-affine** approximation \(J\) to this array with operator norm error at most \(e=2^{-p}\). The construction just below specifies how to do this from the records.
3. Set \(D=n(k+2s)+\binom n2 A\), \(M=(d+1)^2/R^2\). Write \(\Delta_i(A')\) for the leading principal minor of order \(i\) of a matrix \(A'\). For a list of length \(m>0\) require
\[
 \delta(M-t-D)>D^2,\qquad
 \Delta_i\big(J-(t+\delta+e)I\big)>0\quad(1\le i\le m).
\]
Only the minors have variable entries. Use the same sign list to define \(P_n^{[w]}\) for each positive integer \(w\), replacing every sign \(h>0\) by \(h\ge 1/w\). Thus \(P_n\) is the union over \(w\) of these closed tests.

Here are explicit implementation details for the approximation in step 2. For a list of length \(m\), approximate each upper triangular entry to absolute error at most \(e/m\) and reflect it. The absolute row sum bound gives the required norm control. In each spin summand, treat each term separately. Partition each copy of \(B\) into dyadic cubes of common side \(2^{-\ell}\). For the pair terms approximate the whole integrand on each product cell by a rational constant. For the terms containing the input field approximate just the coefficient multiplying the clipped field by a rational constant. Integrating that constant against the field uses one record times the volumes of the other cells. Use the value at the cell center to within a rational tolerance, plus a bound on variation. For example, each sine factor is bounded by 1 and its derivative by \(2d\). The capped kernel is bounded by \(A\) and has Lipschitz constant at most \(2A^2\) in the position pair by the reverse triangle inequality. Sums and products have bounds obtained by addition and the product rule, taking the determinant expansion literally. These give rational bounds on variation by multiplying by \(3n\,2^{-\ell}\). Multiply scalar errors by the volume, and for clipped terms also by \(k\) or \(s\) and the absolute integer coefficient. Add over summands and include the diagonal constant error. Increase \(\ell\) using center and diagonal tolerances \(2^{-\ell}\) until the sum is at most \(e/m\). This terminates. Rational interval approximations to the constants suffice throughout, for example by the alternating series for \(\pi/4\), bisection for square roots and Taylor's formula for the sine. Fix the first adequate refinement and any deterministic such rounding convention once and for all.

**Characterization.** Keep precisely the potentials whose records satisfy the following rule.

* For every \(n\ge1\), every rational pair \(r_-,r_+\) with midpoint \(r_0=(r_-+r_+)/2\), and every pair \(f_-,f_+\) at \(r_-,r_+\),
* there exist \(z_-,z_+\), a positive integer \(w\), and \(f_0\) at \(r_0\),
* such that for **every** \(z_0\) the disjunction below holds.
\[
 P_{n-1}^{[w]}(f_-,z_-)\quad\lor\quad
 P_{n+1}^{[w]}(f_+,z_+)\quad\lor\quad
 \neg P_n(f_0,z_0).
 \tag{1}
\]

The list involves neither an unknown state nor a spectral quantity. The quantifiers are over integers after enumerating rationals and tuples. It describes an infinite intersection of countable unions of closed sets cut out by the displayed signs. The result does not promise a terminating membership algorithm or a simple geometric rule for nuclear positions.

## Proof of the test

For fixed \(R,s,k\) consider the Dirichlet problem on \(B^n\) with the clipped one-particle expression in step 2 and the full repulsion. Write \(b(k)\) for its bottom. Unit vectors with bounded energy have bounded kinetic norm because the negative term is bounded below by \(-2ns\). They have a subsequence converging strongly in the Hilbert norm, by expansion in box sines and the kinetic tail bound. The kinetic energy is lower semicontinuous by finite partial sums. Nonnegative multipliers are lower semicontinuous by first bounding them by a constant and then increasing the constant. These observations apply to increasing sequences of multipliers by retaining each fixed earlier one before taking the limit.

Consequently \(b(k)\) is the increasing limit of the corresponding numbers with the pair kernel capped at \(A\). Indeed, the upper bound is immediate by comparison. For a finite limiting lower bound, take near minimizers with the cap increasing, pass to the compact subsequence and use the preceding lower semicontinuity for each fixed cap. This proves the reverse inequality. The argument also shows that \(\sup_k b(k)\) is the bottom with one-body field \(|V|-2\min(V_-,s)\), permitting the value \(+∞\) for an empty unit domain.

For a fixed pair cap, let the low subspace be the span in step 1. The kinetic form on its orthogonal complement is at least \(M\) times the squared norm, since at least one sine index exceeds \(d\) and \(\pi^2/8>1\). This follows by orthogonal expansion in the sine products and antisymmetrization, which commutes with the total kinetic energy. The absolute bound on the multiplication part is \(D\). If the signs pass, the low block exceeds \(t+\delta\) by the principal minor criterion. For a vector with low and high norms \(x,y\), the form minus \(t\) times its squared norm is bounded below by
\[
 \delta x^2-2Dxy+(M-t-D)y^2 .
\]
This two-by-two form is strictly positive definite, hence bounds a positive multiple of \(x^2+y^2\). Conversely, if the capped bottom exceeds \(t\), choose a rational \(\delta\) less than half the gap. Increase \(d\) until the scalar condition holds and the list is nonempty. The exact low block dominates the same spectral lower bound. Increasing \(p\) until \(2e<\delta\) gives all the required minors. Thus
\[
 b(k)>t\quad\Longleftrightarrow\quad
 \exists A,d,\delta,p\quad P_n(f,z).
 \tag{2}
\]

For fixed box and a unit vector of finite absolute potential energy, increasing \(s\) decreases its limiting expression to the actual form. The infima over the vector and \(s\) commute. Exhausting space by boxes causes no loss. Multiply by identical smooth one-body cutoffs, equal to one on an expanding inner box and zero near the outer boundary, with uniformly vanishing gradient. This converges in kinetic norm, and absolute potential and pair expectations converge by domination. For completeness, the pair integral is always finite on the kinetic domain. For compact smooth functions integration by parts in \(x_i\), using \(\operatorname{div}(y/|y|)=2/|y|\) at \(y=x_i-x_j\), bounds it by \(\|u\|\|\nabla_i u\|\), with the inner sphere boundary tending to zero. Approximation and Fatou extend the bound to the kinetic domain. This also gives continuity there by applying it to differences and using Cauchy–Schwarz in the weighted norm.

Zero extension from a Dirichlet box gives the reverse comparison. We have proved
\[
 E(V,n)=\inf_{R,s}\sup_k b(k),\qquad
 E(V,n)<r\quad\Longleftrightarrow\quad
 \exists f\ \forall z\ \neg P_n(f,z).
 \tag{3}
\]
The zero sector obeys the latter formula directly. Using the absolute value in the first clip is important. It retains the finite absolute potential domain even for a highly singular negative part.

A strict violation at \(n\) is equivalent, by rational density, to having both neighboring energies strictly below their respective \(r_\pm\) and the middle one at least \(r_0\), for some pair as in (1). Substitute (3) and negate. Whenever a neighbor supplies a positive sign list it has a positive rational margin \(1/w\). Otherwise the middle sector must supply the universal negative test. This gives exactly (1), including equality cases and thresholds of continuous spectrum.

For either clip \(g\) in a record, \(|g(a)-g(b)|\le k\min(1,|a-b|)\). Its integral over \(Q\) is therefore continuous under local convergence in measure. Each disjunct in (1) is relatively closed, including the negation of the finite open sign test. Intersecting over \(z_0\), taking the countable union over the witnesses and then intersecting over the outer data gives \(\mathcal C\in\Pi^0_3\).

## Scope and the locally integrable case

If \(V\) is locally integrable, smooth compactly supported antisymmetric vectors are dense in the finite domain for the norm controlling the kinetic term, the Hilbert norm and \(\int\sum_i|V(x_i)|\,|u|^2\). After spatial cutoff, first truncate real and imaginary components at equal positive and negative levels. This preserves antisymmetry, converges in the weighted norm by domination, and converges in the kinetic norm by the weak derivative chain rule for truncation. Convolution with a smooth radial approximate identity then preserves antisymmetry. It converges in the kinetic norm and along a subsequence almost everywhere. Uniform boundedness on a common compact support gives weighted convergence. This also proves equality of the smooth test and finite-domain infima if the Hamiltonian is defined by the Friedrichs construction from smooth compact tests.

On this class there is a simpler description in the linear space of potentials. Use all nonzero finite rational complex linear combinations of alternating box sine products, normalized after zero extension, and the vacuum at zero. These are dense for evaluation of the infimum. Indeed compact smooth vectors inside a box have sine expansions converging uniformly with first derivatives, by odd reflection and repeated integration by parts in the Fourier coefficients. Approximate the resulting finite coefficients by rationals. The local weight is integrable, and the pair bound above handles the repulsion. Write \(A_u(V)=c_u+\int\rho_u V\) for each such test, with \(c_u\) the kinetic plus repulsion integral and \(\rho_u\) the spin-summed one-body marginal multiplied by the particle count. The vacuum has both coefficients zero.

Delete from potential space the following countable union of closed convex regions. For each \(n\ge1\), pair of neighboring tests \(u_-,u_+\) and positive rational \(\epsilon\), delete the intersection, over all middle tests \(u\), of the half spaces
\[
 2 A_u(V)\ \ge\ A_{u_-}(V)+A_{u_+}(V)+\epsilon .
 \tag{4}
\]
For a compact \(K\) supporting the density, \(|A_u(V)-A_u(V')|\le \sup|\rho_u|\int_K|V-V'|\), so these half spaces are closed for local \(L^1\) convergence. Taking the infimum on the left of (4) gives a strict violation. Conversely, given a positive gap \(g=2E(V,n)-E(V,n-1)-E(V,n+1)\), take neighboring trials within \(g/4\) of their respective infima and \(0<\epsilon<g/2\) rational. Then (4) holds for every middle test. Thus the union of the deleted regions, restricted to admissible potentials, is exactly \(\mathcal F\in\Sigma^0_2\), and \(\mathcal C\in\Pi^0_2\). The same upper bounds hold on bounded fields for local weak star convergence against integrable functions of compact support.

### Direct operator sums

Here are details if the given Hamiltonian is defined directly as an essentially self-adjoint semibounded arithmetic operator sum on the common domain of the kinetic and multiplication operators. This avoids assuming form-core information for that convention. The common domain uses \(H^2\) and square integrability of the external terms times the state. The pair terms impose no further constraint. Indeed integration by parts using \(\operatorname{div}(y/|y|^2)=1/|y|^2\) and Cauchy–Schwarz gives \(\|u/|x_i-x_j|\|\le2\|\nabla_i u\|\), first on smooth compact vectors and then by density. Spatial cutoff as above, also with bounded second derivatives tending to zero, yields a compactly supported graph core by the product rule.

We give the precise replacement for \(P_n\) in (1) for this convention. It still uses only clipped local three-dimensional measurements. Treat the multiplication terms as \(g_i=V(x_i)\) if defined separately. If the operator uses a single external multiplier, take instead one \(g=\sum_i V(x_i)\). For each term set
\[
 g_{i,k}=g_i\,h_k(V(x_i)),\qquad
 g_k=g\prod_i h_k(V(x_i))
\]
respectively, where \(h_k\) equals 1 up to absolute value \(k\), decreases linearly to zero by \(2k\), and vanishes beyond that. In this paragraph the records also include integrals on dyadic cubes of \(V^a h_k(V)^b\) for \(0\le a\le 2,\ 1\le b\le2\). All integrands are bounded and continuous functions of the real input. Use \(f=(R,M,K,t)\) with positive integers \(R,M,K\) and rational \(t<r\), and \(z=k\) ranging over integers \(k\ge K\). The zero convention is unchanged.

On the periodic box \((-R,R)^{3n}\), in the orthonormal plane wave and spin basis, take the following finite grid. Use frequencies of maximum coordinate size at most \(k^5\). Take real and imaginary coefficient parts in \([-M,M]\) in steps \(k^{-5-15n}\), then apply the orthogonal antisymmetrizer, the signed average of the coordinate and spin permutations. Write \(v\) for a resulting vector and \(c_{\ell,\sigma}\) for its coefficients. Test whether **some** grid vector satisfies all of
\[
 \begin{split}
 &\sum_{\ell,\sigma}(1+|\ell|^2)^2 |c_{\ell,\sigma}|^2\le M,\qquad
 \big|\|v\|^2-1\big|\le 1/k,\\
 &\int_{\text{outside the concentric half-size box}} |v|^2\le 1/k,\qquad
 \sum_{\text{terms}}\int |g_{\text{term},k}|^2 |v|^2\le M,\\
 &\tfrac12\|\nabla v\|^2+
 \int\left(\sum_{\text{terms}}g_{\text{term},k}
             +\sum_{i<j}\min(k,1/|x_i-x_j|)\right)|v|^2\le t.
 \end{split}
\]
Use exact coefficient arithmetic in the first line and rational polynomial approximations of error at most \(1/(10k)\) for each other left side. These are obtained by the same cell rule as before, using the derivative bounds of the finite Fourier sums. For the combined term expand the sum or square before integration, using products of the individual records by Fubini. Cells respect the half-size box. Define \(P_n(f,k)\) to be **failure** to find such a grid vector. It is a finite positive Boolean combination of strict polynomial signs, so the same closed margin rule applies.

To check (3), a normalized compact core vector of energy below \(t<r\) fits inside the half-size box for large \(R\). Choose \(M\) with strict slack for both norm bounds and the coefficient range. Project onto the stated frequencies, round and antisymmetrize. The omitted Fourier tail has Hilbert norm \(O(k^{-10})\) from the weighted sum and tends to zero in the kinetic norm. The rounding error in Hilbert norm is \(O(k^{-5-15n/2})\) by counting coefficients, and even after multiplying it by \(O(k^{10})\) for the weighted norm it tends to zero. Projection onto antisymmetry is a contraction in those norms. Thus the exterior mass and normalization tolerances hold. Errors for multiplication by clipped terms and their squares tend to zero since the suprema grow at most quadratically in \(k\). The unrounded core vector's clipped expectations converge by domination. All the tests pass for every sufficiently large \(k\).

In reverse, take successful vectors as \(k\) increases. The weighted bound gives a subsequence converging strongly in kinetic norm by Fourier truncation and with a periodic \(H^2\) limit by finite partial sums. This limit is normalized and supported in the half-size box, hence extends by zero to \(H^2\) in full space. Extract almost everywhere convergence as well. Fatou gives its required square integrability against each multiplier. More precisely the clipped multipliers times the varying vectors converge weakly in the Hilbert space to the true products. They are bounded there and converge strongly on each subset where all \(|V(x_i)|\) are bounded by a fixed integer, which exhausts the box up to null sets. Pairing with the strongly converging vectors gives convergence of the signed expectations. The capped pair terms have the required lower semicontinuity by Fatou. The limit energy is at most \(t\), proving (3) for the operator version. The local integral simplification (4) applies whenever the finite-domain form convention holds, in particular to ordinary locally square integrable potentials with an essentially self-adjoint sum on smooth compact tests.

### A common rule when the realization is unspecified

Even given just the promise that one of the preceding realizations is well defined and semibounded, the potential data suffice. Let \(\gamma_n\) be the infimum on the finite form domain with separate absolute values. The proof of the cut identity (3) describes this infimum even if it is unbounded below, since all the compactness arguments precede removal of the negative cutoff. Use (3) to test if \(\gamma_1\) is bounded below, by asking if some strict cut at a negative integer fails.

If it is, use the form rule (1). Slicing and nonnegative repulsion give \(q_n\ge n\gamma_1\) on unit vectors. Even when only the direct realization \(H\) is given, its core belongs to the finite domain by the grouping argument. Choose \(c\) so \(q_c=q_n+c\|\cdot\|^2\) is nonnegative. For every finite-domain \(u\) and core \(v\), positivity on \(u-v\) and integration by parts imply
\[
 q_c(u)\ge 2\operatorname{Re}\langle u,(H+c)v\rangle-\langle v,(H+c)v\rangle.
\]
The inequality passes to \(v\) in the operator domain by graph approximation. Take \(v\) to be the spectral projection of \(u\) onto energies at most \(m\). The right side is at least \((\inf\sigma(H)+c)\|v\|^2\). Sending \(m\) upwards gives \(\gamma_n\ge\inf\sigma(H)\), and testing core vectors gives the opposite inequality.

If \(\gamma_1\) is unbounded below, use the grouped direct operator rule. Indeed the form construction cannot then be the promised realization even in a higher sector. For fixed \(n\ge2\), choose \(n\) mutually separated compact one-particle orbitals of finite energy inside disjoint balls, possible by density of the one-particle arithmetic domain followed by smooth cutoff. Split unit vectors of energy tending to minus infinity by a smooth square partition of unity consisting of one cutoff per ball equal to one on a neighborhood of the corresponding orbital support, and an exterior cutoff. The bounded gradient cost in the localization identity proved below implies some normalized piece has arbitrarily negative energy, with the same label along a subsequence. Its support is separated from at least \(n-1\) of the orbitals. Forming a determinant with these gives unbounded negative energy because the extra one-particle terms and cross repulsions are uniformly bounded. Finally the grouped arithmetic sum is a symmetric extension of the separate sum, so if the latter is essentially self-adjoint, both have the same closure by maximality of self-adjoint operators. This explains why one direct rule suffices.

This selection uses only additional countable logical operations on signs. The sharp complexity claims below concern the usual fixed form convention. No optimality is asserted for the extra selection step.

## Why the levels are sharp

Completeness here means membership in the stated Borel class together with hardness under Wadge reductions. In other words, every set of that level in the space of infinite bit strings must be a continuous preimage of the indicated potential class. We proved membership in (1)–(4). For hardness we construct smooth scalar potentials depending continuously on the bits.

### Six fixed wells

We use the six locations and rounded weights of Di Marino, Lewin and Nenna, *Ground State Energy Is Not Always Convex in the Number of Electrons*, J. Phys. Chem. A **128** (2024), equations (22) and (27). We verify the needed facts directly. In the plane \(z=0\), group the locations in pairs
\[
 (\pm7/10,0),\qquad(\pm17/10,0),\qquad(0,\pm\sqrt{51}/10)
\]
with respective weights \(v_i=-2.1665,-1.4109,-1.9934\), shared within each pair. Write \(C(S)\) for the sum of the weights over a subset plus the sum of reciprocal distances of its unordered pairs, and \(C_j\) for its minimum at size \(j\). The following bounds suffice.
\[
 \min_j C_j>-3.646,\quad C_3>-3.614,\quad
 C_2<-3.618,\quad C_4<-3.644 .
 \tag{5}
\]
Indeed, at multiplicities \(a,b,c\in\{0,1,2\}\), the minimum is
\[
\begin{split}
 &-2.1665a-1.4109b-1.9934c+
 \tfrac57 [a=2]+\tfrac5{17}[b=2]+\tfrac5{\sqrt{51}}[c=2]\\
 &\quad+ac+\sqrt{5/17}\,bc+
 \begin{cases}5/12 & a=b=1,\\17ab/24 &\text{otherwise}.\end{cases}
\end{split}
\]
Only the interaction between the first two pairs depends on which representatives are used. The two possible cross distances are \(1\) and \(12/5\). Substitute \(0.7001400\) and \(0.5423261\) as lower bounds for \(5/\sqrt{51}\) and \(\sqrt{5/17}\), adding \(10^{-7}\) for upper bounds, as verified by squaring. Taking the minimum with \(c=j-a-b\) in range gives these enclosing intervals for \(j=0,\ldots,6\).
\[
 \begin{gathered}
 {}[0,0],\quad [-2.1665,-2.1665],\quad [-3.6188,-3.6187],\\
 {}[-3.6130,-3.6129],\quad [-3.6451,-3.6450],\\
 {}[-2.3950,-2.3948],\quad [-0.4305,-0.4303].
 \end{gathered}
\]
The minimizing multiplicities at sizes two and four are \((2,0,0)\) and \((0,2,2)\). In particular the two trial costs satisfy
\[
 \begin{aligned}
 -4.333+5/7 &<-3.618,\\
 -6.8086+5/17+0.7001401+4(0.5423262)&<-3.644
 \end{aligned}
\]
where the second line uses the upper endpoints for the two radicals.

### Scaling and localization

Take a real smooth compactly supported \(U\le0\) with one-particle bottom \(-1\). To obtain it, multiply a nonzero nonpositive bump by a large enough factor that a smooth unit vector supported where the bump is negative has negative expectation. The bottom is finite since the bump is bounded. The unitary dilation \(u(x)\mapsto a^{3/2}u(ax)\), with field \(U(x)\mapsto a^2U(ax)\), multiplies the bottom by \(a^2\), so we can normalize it as claimed.

Use a large common scale \(L\) and, for \(2\le d\le10\), set
\[
 U_d(x)=(d/L)U(\sqrt{d/L}\,x),\qquad
 F_n=L E(V,n)+n .
\]
The one-particle bottom for \(U_d\) is \(-d/L\). Write \(a_i\) for the six locations in (5), \(d_i=1-v_i\) and \(W=\sum_{i=1}^6 U_{d_i}(\,\cdot-La_i)\). For any field \(T\) write the shifted one-body and many-body forms as
\[
 \begin{aligned}
 t_T[f]&=\tfrac{L}{2}\|\nabla f\|^2+\int(1+LT)|f|^2,\\
 Q_{T,n}[u]&=\sum_{i=1}^n t_T^{(i)}[u]
      +\sum_{i<k}\int \frac L{|x_i-x_k|}|u|^2 .
 \end{aligned}
\]
The superscript denotes application on one coordinate, integrated over the others. Thus \(F_n\) is the infimum of \(Q_{V,n}\) on unit antisymmetric vectors. A single isolated well contributes at least \(1-d\) per unit squared norm, equal to \(v_i\) at a fixed well. The free lower bound is \(1\). All decimal constants below are exact. Set
\[
 \eta=10^{-4},\qquad \tau=10^{-5},\qquad
 \epsilon_j=\eta\,2^{-j}\quad(j\ge1),\qquad \sum_{j\ge1}\epsilon_j=\eta .
\]

**Localization identity and cost allocation.** Use real smooth cutoffs with locally finite supports and \(\sum_\ell\chi_\ell^2=1\). For a label vector \(\alpha\) put \(X_\alpha=\prod_i\chi_{\alpha_i}(x_i)\), \(u_\alpha=X_\alpha u\). For compactly supported \(u\) all sums meeting its support are finite. For every \(i\),
\[
 \sum_\alpha X_\alpha^2=1,\quad
 \sum_\alpha X_\alpha\nabla_i X_\alpha=0,\quad
 \sum_\alpha|\nabla_i X_\alpha|^2
   =\sum_\ell|\nabla\chi_\ell(x_i)|^2.
\]
The middle identity follows by differentiation and the last by summing the squares in every other coordinate. In particular \(\sum_\alpha\|u_\alpha\|^2=\|u\|^2\). Expanding
\[
 |\nabla_i(X_\alpha u)|^2=X_\alpha^2|\nabla_i u|^2+
 2X_\alpha\nabla_i X_\alpha\cdot\operatorname{Re}(\bar u\nabla_i u)
 +|\nabla_i X_\alpha|^2|u|^2
\]
and summing cancels the mixed terms. Since \(\sum_\alpha|u_\alpha|^2=|u|^2\), each multiplication term is recovered exactly. This gives the IMS identity
\[
 Q_{T,n}[u]=\sum_\alpha Q_{T,n}[u_\alpha]
     -\sum_i\int g_\chi(x_i)|u|^2,\qquad
 g_\chi=\tfrac{L}{2}\sum_\ell|\nabla\chi_\ell|^2 .
\]
If \(g_\chi\le\sum_\ell b_\ell\chi_\ell^2\), then
\(\sum_\alpha b_{\alpha_i}X_\alpha^2=\sum_\ell b_\ell\chi_\ell(x_i)^2\). Consequently
\[
 Q_{T,n}[u]\ \ge\
 \sum_\alpha\left(Q_{T,n}[u_\alpha]
              -\sum_i b_{\alpha_i}\|u_\alpha\|^2\right).
 \tag{I}
\]
We use the same formula for a subtracted constant per particle, which distributes exactly by the norm identity. Each piece remains antisymmetric within groups of equal labels. One can apply a group bound to each slice with the other variables fixed, then integrate. In particular, an estimate per unit squared norm on every nonzero piece passes to the original form. We count a pair only once, either within a group or between groups. All discarded pair terms are nonnegative.

For disjoint balls of radii \(s\), use the following partition. Fix a smooth angle \(\theta\) increasing from \(0\) to \(\pi/2\), constant \(0\) up to \(1/2\) and \(\pi/2\) from \(1\) on. At distance \(\rho\) from a center take the ball cutoff \(\cos\theta(\rho/s)\) and the exterior cutoff \(\sin\theta(\rho/s)\) inside that ball. Outside the balls take only the exterior cutoff, equal to one. On the transition annulus the sum of gradient squares is
\[
 (\sin^2\theta+\cos^2\theta)\,|\theta'(\rho/s)|^2/s^2 .
\]
It vanishes elsewhere. Thus \(g_\chi\le CL/s^2\) there, with \(C=\tfrac12\sup|\theta'|^2\).

### The six-well exterior estimate

The term *exterior* will mean the group outside the remote well cores. Its field is \(W\). Within that group we localize once more, into six balls and a free region. Take \(r=L^{3/4}\) and balls of radius \(r\) about \(La_i\). Choose \(L\) large enough that
\[
 CL/r^2<\eta,\qquad L/(2r)>30,\qquad
 b=2r/L<1,\qquad b/(1-b)<\tau .
\]
This is possible since \(L/r^2=L^{-1/2}\) and \(r/L=L^{-1/4}\). The minimum distance of distinct \(a_i\) is \(1\), so the balls are disjoint. In a common ball the shifted repulsion is at least \(L/(2r)\). For points \(x,y\) in different balls put \(D=|a_i-a_k|\), \(D'=|x-y|/L\). Then \(|D'-D|\le b\) and
\[
 \left|\frac L{|x-y|}-\frac1D\right|
 \le\frac{b}{D(D-b)}\le\frac b{1-b}<\tau .
\]
All well supports fit inside their half-balls since their radii are \(O(\sqrt L)\), uniformly in \(d\). Also fix a compact smooth unit trial for \(U\) of energy less than \(-1+\eta/10\), available by the compact approximation above. Its translated dilates have shifted energies less than \(1-d+\eta\) and fit inside the half-balls for sufficiently large \(L\). Fix such an \(L\) once and for all.

For \(m\) particles in the exterior group we need to bound
\(Q_{W,m}[u]-m\eta\|u\|^2\), reserving \(\eta\) per particle for the outer partition in (I). Apply (I) inside this group with every \(b_\ell=\eta\) since \(CL/r^2<\eta\). There are now **two** subtractions of \(\eta\) per particle. On a nonzero piece divide by its squared norm. Write \(S\) for the occupied balls, \(s=|S|\), \(m_i\) for their populations and \(m_0=m-\sum_{i\in S}m_i\) for the free population. The ball labels see only their own fields and the free label sees none. Select one representative particle in each occupied ball.

* The representatives give at least \(\sum_{i\in S}(v_i-2\eta)\). Their mutual repulsions give at least \(\sum_{i,k\in S,\,i<k}|a_i-a_k|^{-1}-\binom{s}{2}\tau\).
* In ball \(i\), keep the \(m_i-1\) distinct pairs of the representative with each extra particle. Each extra particle together with its pair contributes at least \(v_i-2\eta+L/(2r)>-9-2\eta+30>0.99\).
* Each of the \(m_0\) free particles gives at least \(1-2\eta=0.9998>0.99\). No further pair is needed.

Since \(m_0+\sum_{i\in S}(m_i-1)=m-s\), the resulting bound is
\[
 C(S)-2\eta s-\tbinom{s}{2}\tau+0.99(m-s)
 \ \ge\ C_s-2\eta s-15\tau+0.99(m-s).
\]
Here \(C_0=0\) and the vacuum has energy zero. Using (5), for all \(m\) the right side is greater than
\[
 -3.646-12\eta-15\tau=-3.64735>-3.648 .
\]
For \(m=3\) and \(s=3\) it is greater than
\[
 -3.614-6\eta-15\tau=-3.61475>-3.616 .
\]
For \(m=3\) and \(s\le2\) it is greater than
\[
 -3.646-4\eta-15\tau+0.99=-2.65655>-3.616 .
\]
The stated constants are uniform lower bounds after summing the pieces and taking infima. In particular we may use
\[
 Q_{W,m}[u]-m\eta\|u\|^2\ \ge\ c_{\rm ext}(m)\|u\|^2,\qquad
 c_{\rm ext}(m)=\begin{cases}-3.616&m=3,\\-3.648&m\ne3.\end{cases}
 \tag{E}
\]

For an upper bound on \(k=2,4\) particles use one of the compact trials in each ball of the indicated minimizing configuration in (5). Orbitals with disjoint spatial supports are orthogonal, even if all spins are up. In their normalized determinant the permutation products have disjoint supports, including for the gradients up to null sets. The one-body terms therefore sum to the orbital energies and the pair terms average the pair costs over the permutations. Thus the shifted trial energy is at most \(C_k+k\eta+\binom k2\tau\). The same reasoning will include additional disjoint orbitals below.

### Remote wells and the barrier inequality

Site \(j\ge1\) may be absent (zero field), active (a translate of \(U_{10-\epsilon_j}\)) or inactive (the same well plus a barrier). First work in coordinates centered at the site. Write \(P_j=U_{10-\epsilon_j}\), choose a cube \(D_j=I_j\times A_j\) enclosing its support, and let \(H>0\) bound \(|P_j|\). Subdivide \(I_j\) into \(N_j\) equal intervals \(I\) of length \(h=h_j\) so small that \(2Hh^2<1/2\). For \(0<w<h/2\) let \(J\) be the central interval of length \(w\) in each \(I\).

Choose a fixed bounded enlargement \(A'_j\) of the cross-section. Take a smooth function between zero and one equal to one on \(A_j\), supported inside \(A'_j\). Multiply it by a sum of smooth cutoffs between zero and one, one per interval \(I\), equal to one on \(J\) and supported in its concentric interval of length \(2w\). Multiply the product by \(2Hh/w\) to obtain \(B_{j,w}\). The longitudinal supports are disjoint. In particular
\[
 \begin{gathered}
 B_{j,w}=2Hh/w\ \text{on each }J\times A_j,\qquad
 |\operatorname{supp}B_{j,w}|\le 2N_jw|A'_j|,\\
 2HhN_j|A_j|\le\int B_{j,w}\le4HhN_j|A'_j| .
 \end{gathered}
 \tag{B}
\]
All widths fit inside one fixed bounded region at this site.

For \(f\in H^1(I)\) take its absolutely continuous representative. For \(x\in I,y\in J\),
\[
 \begin{aligned}
 |f(x)|^2
 &\le 2|f(y)|^2+2\left|\int_y^x f'(t)\,dt\right|^2\\
 &\le 2|f(y)|^2+2h\int_I|f'|^2 .
 \end{aligned}
\]
Average over \(y\) with measure \(dy/w\), then integrate over \(x\) to get
\[
 H\int_I|f|^2\le \frac{2Hh}{w}\int_J|f|^2
                         +2Hh^2\int_I|f'|^2 .
\]
Apply this on each interval to the first-coordinate slices of a one-particle vector \(v\), integrate over \(A_j\) and sum the spins. Since \(-P_j\le H\mathbf1_{D_j}\), summing yields
\[
 \int(-P_j)|v|^2
 \le H\int_{D_j}|v|^2
 \le\int B_{j,w}|v|^2+2Hh^2\int_{D_j}|\partial_1 v|^2 .
\]
In particular the **unshifted** one-body form satisfies
\[
 \begin{aligned}
 \tfrac12\|\nabla v\|^2+\int(P_j+B_{j,w})|v|^2
 &\ge (\tfrac12-2Hh^2)\int_{D_j}|\partial_1 v|^2
      +\tfrac12\int_{\mathbb R^3\setminus D_j}|\partial_1 v|^2\\
 &\quad+\tfrac12\big(\|\partial_2 v\|^2+\|\partial_3 v\|^2\big)\ge0 .
 \end{aligned}
 \tag{A}
\]
The inequality holds first on smooth compact tests and then on \(H^1\) by density since each fixed barrier and well is bounded. No cutoff at the slab or cube boundary was used. Thus there is no boundary localization cost in (A). Applied to an already localized vector, (A) gives \(t_{P_j+B_{j,w}}[v]\ge\|v\|^2\) **before** deducting the outer IMS error. The absent site satisfies the same estimate by the kinetic term alone.

### Outer partition and all remote occupancies

For the active well at \(j\) the shifted one-particle infimum is \(-9+\epsilon_j\). Choose a compact smooth unit trial within \(\epsilon_j\) of it, hence with shifted energy below \(-9+2\epsilon_j\). Choose a radius \(R_j>r\) such that its half-ball contains the well, all allowed barriers and that trial, and
\[
 CL/R_j^2<\epsilon_j/2 .
\]
Translate the data to centers \(y_j\) chosen successively. The closed balls \(D_j^*=\overline B(y_j,R_j)\) have distance from the origin greater than \(j\) and distance from each earlier remote ball and each of the six fixed balls greater than
\[
 10^5 L(j+6)2^j .
 \tag{S}
\]
At each step only finitely many bounded sets must be avoided, so these choices are possible independently of the site states. Write \(T_j\) for the translated field selected at site \(j\), and \(V=W+\sum_j T_j\).

The sum is locally finite. Every such \(V\) is smooth, with \(V\ge-M_*\) for \(M_*=10\sup|U|/L\) since negative supports are disjoint. Without barriers, \(|V|\le M_*\). These fields are admissible. Indeed, the domain of finite norm
\[
 \left(\|u\|_{H^1}^2+\int\sum_i V_+(x_i)|u|^2\right)^{1/2},
 \qquad V_+=\max(V,0),
\]
is complete. A Cauchy sequence has the same limit in the kinetic and weighted spaces by almost everywhere subsequence convergence on the positive-weight set. This domain contains the smooth compact tests. The bounded negative part preserves semiboundedness and closedness, and the pair estimate in the proof of (3) controls the repulsion in the same norm. It suffices below to work on compact tests by the cutoff and approximation arguments above.

Use the ball partition for \(D_j^*\) with labels \(j\ge1\) and exterior label \(0\). At a transition point of ball \(j\), only \(\chi_0,\chi_j\) occur, with squares summing to one. Since \(\epsilon_j/2\le\eta\),
\[
 g_\chi\le CL/R_j^2<\epsilon_j/2
       \le \eta\chi_0^2+(\epsilon_j/2)\chi_j^2 .
\]
Everywhere else \(g_\chi=0\), so globally
\(g_\chi\le\eta\chi_0^2+\sum_j(\epsilon_j/2)\chi_j^2\).
On the exterior label every remote field vanishes, and on label \(j\) only \(T_j\) can occur. In (I), for a piece \(v=u_\alpha\) write \(G_\ell=\{i:\alpha_i=\ell\}\), \(m_\ell=|G_\ell|\). With \(Q^{G}\) denoting the form in the displayed group, including just its internal pairs and integrated over the other coordinates, that piece's contribution on the right of (I) is exactly
\[
 \begin{aligned}
 &Q_{W,m_0}^{G_0}[v]-\eta m_0\|v\|^2\\
 &+\sum_{j\ge1}\left(Q_{T_j,m_j}^{G_j}[v]
                     -(\epsilon_j/2)m_j\|v\|^2\right)\\
 &+\sum_{\ell<k}\ \sum_{i\in G_\ell,\ p\in G_k}
            \int \frac L{|x_i-x_p|}|v|^2 .
 \end{aligned}
 \tag{G}
\]
Empty groups contribute zero. The last line is nonnegative. The first line has bound (E), with **no** further \(\epsilon_j\) deductions. The allocation in (I) charges each coordinate only its own label's cost.

For the second line fix \(j\) and put \(m=m_j\). The following estimates include \((\epsilon_j/2)m\) subtracted per unit squared norm.

1. If \(m=0\) the contribution is zero for every site state.
2. At an absent or inactive site apply the free bound or (A) to each coordinate of the piece and discard the internal repulsions. This gives \(m(1-\epsilon_j/2)\ge0.99m\). In (A) the gradient is that of the localized slice. Its full cost of localization has already been allowed in (G).
3. At an active site with \(m=1\), the full-space one-body bound gives \(-9+\epsilon_j-\epsilon_j/2=-9+\epsilon_j/2\). No further partition is made in this case.
4. At an active site with \(m\ge2\), apply (I) to the group alone for a single ball of radius \(r\) at \(y_j\) and its free exterior. The well lies in the half-ball. The inner cost is at most \(\eta\) per particle and the outer deduction persists unchanged under the norm identity. Thus the total deduction per particle is at most \(\eta+\epsilon_j/2\le2\eta\). If \(p\) of the \(m\) labels are in the ball, the other \(m-p\) are free. For \(p=0\) the lower bound is \(m(1-2\eta)\). For \(p\ge1\) retain the \(p-1\) pairs of one chosen ball particle with all the others in the ball. This yields at least
   \[
   \begin{aligned}
    &p(-9+\epsilon_j-2\eta)+(p-1)L/(2r)+(m-p)(1-2\eta)\\
    &\quad\ge -9-2\eta+(p-1)(-9-2\eta+30)+(m-p)(1-2\eta)\\
    &\quad\ge -9-2\eta+0.99(m-1)\ \ge\ -8.0102>-8.1 .
   \end{aligned}
   \]
   Both alternatives give at least \(-8.1\) after summation over inner labels.

Consequently every active site contributes at least \(-9\), with a gain of at least \(0.9\) when \(m_j\ne1\), including an empty active site. This estimate is uniform in the site index and the particle count.

### Remote repulsions and the energy dichotomy

For upper bounds take a determinant with one trial at each site of a finite set \(J\) of active indices and one at each of \(k\le6\) distinct fixed wells. Every orbital is supported inside its assigned ball. As in the fixed-well trial estimate there is exactly one particle per selected support, with no pair inside a support. The shifted one-body sum from the remote orbitals is at most \(-9|J|+2\sum_{j\in J}\epsilon_j\). Charge a remote–fixed pair to the remote index, and a remote–remote pair to the larger index. Each pair involving a remote orbital is charged exactly once. The count at \(j\) is
\[
 k+|\{i\in J:i<j\}|\le6+j-1=j+5 .
\]
By (S) its cost per pair is at most \(\tau\,2^{-j}/(j+6)\) pointwise. Thus the total shifted expectation \(P_{\rm rem}\) of these pairs satisfies
\[
 0\le P_{\rm rem}
 \le \tau\sum_{j\in J}2^{-j}\frac{j+5}{j+6}
 \le \tau\sum_{j\in J}2^{-j}<\tau .
 \tag{R}
\]
The last strict inequality uses finiteness of \(J\). If all \(j\in J\) exceed \(M\ge0\), with \(M\) an integer, the bound is at most \(\tau\,2^{-M}\), and \(\sum_{j\in J}\epsilon_j\le\eta\,2^{-M}\). Only the fixed–fixed pairs remain, estimated separately in (5) and the fixed trial bound.

**Infinitely many active sites.** For one particle the only nonempty group in (G) has lower bound \(-3.648\) in the exterior, \(-9+\epsilon_j/2\) at an active site, or \(1-\epsilon_j/2\) otherwise. It follows that \(t_V[f]\ge-9\|f\|^2\). Apply this to each coordinate before localization of the many-body problem and use nonnegative repulsion to obtain \(F_n\ge-9n\). For the reverse inequality choose \(n\) distinct active indices greater than \(M\), no fixed orbitals, and apply (R). Then
\[
 -9n\le F_n\le -9n+(2\eta+\tau)2^{-M}.
\]
Sending \(M\) to infinity, and including the vacuum, gives
\[
 E(V,n)=-10n/L\quad\text{for all }n .
 \tag{6}
\]

**Finitely many active sites.** Let \(J\) be the full set of active indices and \(B=|J|\), possibly zero. Set \(n=B+3\). In each outer piece let \(e=|\{j\in J:m_j\ne1\}|\) and \(p=\sum_{j\ge1,\ j\notin J}m_j\). By (G), (E) and the occupancy bounds the contribution per unit squared norm is at least
\[
 -9B+0.9e+0.99p+c_{\rm ext}(m_0).
\]
If \(e+p\ge1\), this is at least \(-9B+0.9-3.648=-9B-2.748\). Otherwise all \(B\) active sites are singly occupied, no other remote site is occupied, and \(m_0=B+3-B=3\). The bound is then \(-9B-3.616\). Summing with weights \(\|u_\alpha\|^2\) and taking the infimum gives \(F_{B+3}\ge-9B-3.616>-9B-3.617\).

For \(k=2,4\) take the indicated fixed trials and the \(B\) active trials. We have
\[
 \begin{aligned}
 F_{B+k}
 &\le -9B+C_k+k\eta+\tbinom k2\tau
          +2\sum_{j\in J}\epsilon_j+P_{\rm rem}\\
 &\le -9B+C_k+4\eta+6\tau+2\eta+\tau
   = -9B+C_k+0.00067 .
 \end{aligned}
\]
There are no IMS deductions in a trial upper bound. By (5) the last expression is less than \(-9B-3.61733\) for \(k=2\) and less than \(-9B-3.64333\) for \(k=4\). In particular
\[
 F_{B+2}<-9B-3.615,\qquad
 F_{B+3}>-9B-3.617,\qquad
 F_{B+4}<-9B-3.641 .
 \tag{7}
\]
The linear shifts cancel, so
\[
 \begin{aligned}
 &L\big(2E(V,B+3)-E(V,B+2)-E(V,B+4)\big)\\
 &\quad=2F_{B+3}-F_{B+2}-F_{B+4}\\
 &\quad>-2(3.617)+3.615+3.641=0.022 .
 \end{aligned}
\]
This proves strict failure for every finite \(B\) without assuming an attained infimum.

### Continuous Wadge reductions

Let \(X=\{0,1\}^{\mathbb N}\), with bits numbered from one, and let \([x|s]\) denote the cylinder of strings agreeing with \(x\) through bit \(s\). These cylinders form a neighborhood basis. For a bounded closed cube \(K\) define
\[
 p_K(V,V')=\int_K|V-V'|,\qquad
 d_K(V,V')=\int_K\min(1,|V-V'|).
\]
Finite intersections of balls of positive radii for \(p_K\) give the local \(L^1\) neighborhoods on locally integrable fields. Those for \(d_K\) give the neighborhoods for local convergence in measure. Indeed, for \(0<\delta<1\) and \(A=\{x\in K:|V(x)-V'(x)|>\delta\}\),
\[
 \delta |A|\le d_K(V,V')\le\delta |K|+|A| .
\]
These estimates give both neighborhood inclusions by first choosing \(\delta\) small for the upper estimate. A finite list of tests can be met using a single larger cube and the smallest radius. In both reductions, the set \(J_K=\{j:D_j^*\cap K\ne\varnothing\}\) is finite by the distance-to-origin condition. All centers, trials and barrier profiles are fixed in advance.

**Local integral convergence.** Given an arbitrary \(\Pi^0_2\) set \(P=\bigcap_{i\ge1}O_i\subset X\) with \(O_i\) open, put \(m_0(x)=0\) and
\[
 m_j(x)=\max\{0\le m\le j:[x|j]\subseteq O_i\ \text{for all }1\le i\le m\}.
\]
Shrinking the cylinder preserves all previously certified inclusions, so \(m_j\) is nondecreasing. If \(x\in P\), for any \(m\) the first \(m\) opens each contain some cylinder about \(x\). Take \(j\) at least \(m\) and at least all those cylinder lengths. Then \(m_j\ge m\). If \(x\notin O_i\), no cylinder about \(x\) is contained in \(O_i\), so every \(m_j<i\). Thus \(x\in P\) exactly when there are infinitely many strict increases.

Define \(\Phi(x)\) by making site \(j\) active on a strict increase \(m_j>m_{j-1}\) and absent otherwise. Each decision is constant on \([x|j]\). For \(q=\max(J_K\cup\{0\})\), every \(y\in[x|q]\) has the same decisions on \(J_K\). Hence
\[
 \int_K|\Phi(x)|\le M_*|K|,\qquad
 \sup_K|\Phi(y)-\Phi(x)|=0,\qquad p_K(\Phi(y),\Phi(x))=0 .
\]
This proves continuity at every \(x\) for the specified topology, also for local weak star tests on these bounded fields. In particular any sequence converging to \(x\) gives eventual equality on each fixed cube. Equations (6) and (7) give \(\Phi^{-1}(\mathcal C)=P\). For any \(\Sigma^0_2\) set \(S\), applying this construction to \(P=X\setminus S\) gives \(\Phi^{-1}(\mathcal F)=S\). Together with (4) this proves both second-level completeness statements.

**Local convergence in measure.** Let \(P=\bigcap_{i\ge1}\bigcup_{j\ge1}K_{ij}\) be an arbitrary \(\Pi^0_3\) subset of \(X\), with each \(K_{ij}\) closed. For row \(i\) start with \(c_{i,0}=0\) and set
\[
 \begin{aligned}
 c_{i,s}(x)&=\min\big(\{1\le j\le s:K_{ij}\cap[x|s]\ne\varnothing\}
                    \cup\{s+1\}\big),\\
 a_{i,s}(x)&=\mathbf1_{\{c_{i,s}(x)>c_{i,s-1}(x)\}} .
 \end{aligned}
\]
An excluded index stays excluded under refinement, and the new index at the next stage is \(s+1\), at least the preceding minimum. Thus \(c_{i,s}\) is nondecreasing. If \(x\in K_{ij}\), then \(c_{i,s}\le j\) for \(s\ge j\). Conversely a bounded sequence stabilizes at some integer \(j\). For all sufficiently large \(s\ge j\) this is an actual index meeting \([x|s]\). Closedness implies \(x\in K_{ij}\), since otherwise its open complement contains a cylinder about \(x\). Hence \(x\in P\) exactly when **each row has finitely many ones**. Every bit in column \(s\) depends only on \([x|s]\). For any finite set of array coordinates agreement through the largest specified column suffices, which proves continuity into the product space of arrays.

Assign the remote sites bijectively to tuples \((m,w_1,\ldots,w_m)\) with \(m\ge1\) and \(w_i\ge0\) integers. The assertion at a site is that in each row \(i\le m\) the last one is at position \(w_i\), with zero denoting no ones. For \(w_i>0\) this requires a one at \(w_i\), and for all \(w_i\) it requires zeros in every column greater than \(w_i\). For each \(m\) there is exactly one true tuple if each of the first \(m\) rows has finitely many ones, and none otherwise. In particular if \(i\) is the first row with infinitely many ones, precisely \(i-1\) sites are true. Arbitrarily long eligible prefixes give infinitely many true sites.

At site \(j\) keep the well in every input. A missing required one or a forbidden later one is detected as soon as its column is read. If the first detection is at column \(s\), add the translated barrier with width
\[
 w_{j,s}=h_j2^{-s-2}.
\]
With no detection add nothing. Write \(\Psi(x)\) for the resulting field. Every false assertion is detected at a finite stage, so (A) makes exactly those sites inactive. No true assertion is ever refuted. Equations (6) and (7) therefore give \(\Psi^{-1}(\mathcal C)=P\).

For continuity fix \(x,K\) and a tolerance \(\xi>0\). Write \(C_j^*=2N_j|A'_j|\) from (B). The barrier integral bound also gives the finite, input-independent estimate
\[
 \int_K|\Psi(x)|\le M_*|K|+
      \sum_{j\in J_K}4H_j h_jN_j|A'_j|,
\]
where \(H_j\) is the value of \(H\) at site \(j\). Choose \(q\) at least all first detection stages of false sites in \(J_K\) for \(x\), and large enough that
\[
 \sum_{j\in J_K}C_j^*h_j\,2^{-q-2}<\xi .
\]
For \(y\in[x|q]\) every column through \(q\) agrees. All the false sites under consideration have identical first detection stages, hence identical barriers. At each site true for \(x\), the input \(y\) either has no barrier or has a first detection \(s>q\). The common wells cancel, so on \(K\) the difference is supported on the union of just these new barriers. By (B),
\[
 d_K(\Psi(y),\Psi(x))
 \le |\{z\in K:\Psi(y)(z)\ne\Psi(x)(z)\}|
 \le \sum_{j\in J_K}C_j^*h_j\,2^{-q-2}<\xi .
\]
This cylinder lies in the preimage of the desired neighborhood. Equivalently, along any sequence converging to \(x\), existing barriers eventually agree on each fixed cube and new ones there have total support volume tending to zero. The lower integral bound in (B) explains the topology choice. Even one newly appearing barrier, measured on a cube containing its support, has integral bounded away from zero as its width shrinks. The argument controls local convergence in measure without requiring local \(L^1\) continuity.

Thus \(\Psi\) continuously reduces every such \(P\) to \(\mathcal C\). Together with (1) this gives \(\Pi^0_3\)-completeness, and by complementation \(\mathcal F\) is \(\Sigma^0_3\)-complete in the same topology.

### Sharpness and scope

For clarity, these completeness results distinguish the levels even on the smooth examples. Enumerate the basic cylinders of \(X\). Use a string \(c\) to mark an arbitrary subcollection and let \(U(c,x)\) mean that \(x\) lies in a marked cylinder. This is open jointly in \((c,x)\), and its sections exhaust the open sets. Interleave countably many codes by a fixed bijection of coordinate indices, writing \(c_i\) or \(c_{ij}\) for their continuous projections. Then
\[
 D_2(c,x)\ \Longleftrightarrow\ \exists i\ \neg U(c_i,x),\qquad
 D_3(c,x)\ \Longleftrightarrow\ \exists i\ \forall j\ U(c_{ij},x)
\]
are respectively \(\Sigma^0_2\) and \(\Sigma^0_3\), with all sets of the corresponding level as sections. For \(k=2,3\), the set \(\{x:\neg D_k(x,x)\}\) belongs to \(\Pi^0_k\) and cannot be a section of \(D_k\), by evaluating at its own proposed code. Continuous preimages preserve the levels by preservation of opens, complements and countable unions. Hence neither completeness result for convexity can be lowered to the dual class, and likewise for strict failure by complementation.

In summary, the countable variational reformulation (1)–(3) attains the \(\Pi^0_3\) bound for convexity in local measure. With local \(L^1\) convergence, (4) attains the \(\Sigma^0_2\) bound for strict failure, equivalently the \(\Pi^0_2\) bound for convexity. These conclusions concern general admissible fields and the specified topologies. The remote-well constructions impose no molecular Coulomb form and give no criterion for the open integer-charge molecular problem.
