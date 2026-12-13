![Title and abstract of Quantifying Noninvertibility in Discrete Dynamical Systems, by Colin Defant and James Propp (2020).

Quantifying Noninvertibility in
Discrete Dynamical Systems

Colin Defant
Department of Mathematics
Princeton University
Princeton, NJ, U.S.A.

James Propp

Submitted: Mar 27, 2020; Accepted: Aug 17, 2020; Published: Sep 4, 2020
© The authors.

Abstract

Given a finite set X and a function f : X → X, we define the degree of noninvertibility of f to be deg(f) = (1/|X|) Σ_(x∈X) |f⁻¹(f(x))|. This is a natural measure of how far the function f is from being bijective. We compute the degrees of noninvertibility of some specific discrete dynamical systems, including the Carolina solitaire map, iterates of the bubble sort map acting on permutations, bubble sort acting on multiset permutations, and a map that we call “nibble sort.” We also obtain estimates for the degrees of noninvertibility of West's stack-sorting map and the Bulgarian solitaire map. We then turn our attention to arbitrary functions and their iterates. In order to compare the degree of noninvertibility of an arbitrary function f : X → X with that of its iterate fᵏ, we prove that max_(f:X→X, |X|=n) deg(fᵏ)/deg(f)^γ = Θ(n^(1−1/2ᵏ⁻¹)) for every real number γ ⩾ 2 − 1/2ᵏ⁻¹. We end with several conjectures and open problems.
Mathematics Subject Classifications: 05A05, 05A17, 37E15](../../assets/quantifying-noninvertibility/abstract.png)
*Title and abstract of Quantifying Noninvertibility in Discrete Dynamical Systems, by Colin Defant and James Propp (2020).

Quantifying Noninvertibility in
Discrete Dynamical Systems

Colin Defant
Department of Mathematics
Princeton University
Princeton, NJ, U.S.A.

James Propp

Submitted: Mar 27, 2020; Accepted: Aug 17, 2020; Published: Sep 4, 2020
© The authors.

Abstract

Given a finite set X and a function f : X → X, we define the degree of noninvertibility of f to be deg(f) = (1/|X|) Σ_(x∈X) |f⁻¹(f(x))|. This is a natural measure of how far the function f is from being bijective. We compute the degrees of noninvertibility of some specific discrete dynamical systems, including the Carolina solitaire map, iterates of the bubble sort map acting on permutations, bubble sort acting on multiset permutations, and a map that we call “nibble sort.” We also obtain estimates for the degrees of noninvertibility of West's stack-sorting map and the Bulgarian solitaire map. We then turn our attention to arbitrary functions and their iterates. In order to compare the degree of noninvertibility of an arbitrary function f : X → X with that of its iterate fᵏ, we prove that max_(f:X→X, |X|=n) deg(fᵏ)/deg(f)^γ = Θ(n^(1−1/2ᵏ⁻¹)) for every real number γ ⩾ 2 − 1/2ᵏ⁻¹. We end with several conjectures and open problems.
Mathematics Subject Classifications: 05A05, 05A17, 37E15*

📄 Defant & Propp (2020) Quantifying Noninvertibility in Discrete Dynamical Systems https://www.combinatorics.org/ojs/index.php/eljc/article/view/v27i3p51

^ degree

The degree of a map \(f: X \to X\) is the average, over \(x\), of the size of the fibre \(f^{-1}(f(x))\) that \(x\) lies in, which is \(\frac{1}{|X|}\sum_y |f^{-1}(y)|^2\). It is 1 for a bijection and \(|X|\) for a constant map, and a \(k\)-to-1 map has degree \(k\). So \(|X| \deg f\) counts pairs \(x, x'\) with \(f(x) = f(x')\).

On \(\{1, 2, 3\}\), the map \(1 \to 2,\ 2 \to 3,\ 3 \to 3\) has degree \(5/3\), but its square is constant, with degree \(3 > (5/3)^2\). Degree is not submultiplicative. It lies between \(|X|/|\mathrm{image}|\) (by Cauchy–Schwarz) and the largest fibre; a uniformly random function on \(n\) points averages \(2 - 1/n\).

![Arrow diagrams of two maps on {1, 2, 3}. Left, f sends 1 to 2, 2 to 3 and 3 to 3, so the targets 1, 2, 3 have 0, 1 and 2 preimages and deg f = (1 + 2 + 2)/3 = 5/3. Middle, f∘f sends everything to 3, which has 3 preimages, so deg f² = 3, the most possible. Right, the definition deg f = average over x of |f⁻¹(f(x))| = (1/|X|) Σ_y |f⁻¹(y)|², with three notes: it is 1 exactly for bijections and |X| for constants; |X|/|image| ≤ deg f ≤ largest fibre; a uniformly random function on n points has expected degree 2 − 1/n (about 1.90 for n = 10, and 1.901 in 20,000 samples).](../../assets/quantifying-noninvertibility/fig_01.png)
*Arrow diagrams of two maps on {1, 2, 3}. Left, f sends 1 to 2, 2 to 3 and 3 to 3, so the targets 1, 2, 3 have 0, 1 and 2 preimages and deg f = (1 + 2 + 2)/3 = 5/3. Middle, f∘f sends everything to 3, which has 3 preimages, so deg f² = 3, the most possible. Right, the definition deg f = average over x of |f⁻¹(f(x))| = (1/|X|) Σ_y |f⁻¹(y)|², with three notes: it is 1 exactly for bijections and |X| for constants; |X|/|image| ≤ deg f ≤ largest fibre; a uniformly random function on n points has expected degree 2 − 1/n (about 1.90 for n = 10, and 1.901 in 20,000 samples).*

^ bubble sort

Bubble sort \(B\) makes one left-to-right pass, swapping each adjacent pair out of order. On \(S_3\) it sends four permutations to 123 and two to 213, so \(\deg B = (16 + 4)/6 = 10/3\). In general \(\deg B = (n + 1)(n + 2)/6\), and for \(k < n\), \(\deg B^k = \frac{(n + k^2 + k)!\,(k!)^2}{n!\,(k^2 + 2k)!}\).

![Left, one bubble-sort pass B on the six permutations of 3: 123, 132, 213 and 312 go to 123 (4 preimages), 231 and 321 go to 213 (2 preimages), and 132, 231, 312, 321 have none, so deg B = (4² + 2²)/6 = 10/3. Right, a table of deg B, deg B² and deg B³ for n = 2 to 8, computed by brute force over Sₙ: deg B is 2, 10/3, 5, 7, 28/3, 12, 15; deg B² is 2, 6, 15, 33, 66, 858/7, 429/2; deg B³ is 2, 6, 24, 408/5, 1224/5, 23256/35, 11628/7. A note says every entry equals (n + k² + k)! (k!)² / (n! (k² + 2k)!) whenever k < n, for example deg B = (n + 1)(n + 2)/6, with n = 2, k = 3 the exception because B³ is constant there. A second note says why: on inversion tables (for each value, how many larger values sit to its left) one pass of B lowers every nonzero entry by 1, checked on all of S₇.](../../assets/quantifying-noninvertibility/fig_02.png)
*Left, one bubble-sort pass B on the six permutations of 3: 123, 132, 213 and 312 go to 123 (4 preimages), 231 and 321 go to 213 (2 preimages), and 132, 231, 312, 321 have none, so deg B = (4² + 2²)/6 = 10/3. Right, a table of deg B, deg B² and deg B³ for n = 2 to 8, computed by brute force over Sₙ: deg B is 2, 10/3, 5, 7, 28/3, 12, 15; deg B² is 2, 6, 15, 33, 66, 858/7, 429/2; deg B³ is 2, 6, 24, 408/5, 1224/5, 23256/35, 11628/7. A note says every entry equals (n + k² + k)! (k!)² / (n! (k² + 2k)!) whenever k < n, for example deg B = (n + 1)(n + 2)/6, with n = 2, k = 3 the exception because B³ is constant there. A second note says why: on inversion tables (for each value, how many larger values sit to its left) one pass of B lowers every nonzero entry by 1, checked on all of S₇.*

Why: record, for each value \(j\), how many larger values sit to its left. These entries are independent, the \(j\)th uniform on \(0, \dots, n - j\), and one pass lowers each positive entry by 1. So \(\pi\)'s fibre has size \(\prod_j\) (2 if the \(j\)th entry is 0 or 1, else 1), and every moment factorises.

The same pass on words with \(a_i\) copies of each letter \(i\) has degree \(\prod_j \bigl(\frac{2a_j}{a_{j+1} + \cdots + a_r + 1} + 1\bigr)\). With every \(a_i = 1\) the product telescopes back to \((n + 1)(n + 2)/6\). A check by brute force on multiplicities \((3, 2, 1)\) gives \(15/2\), as the formula does.

^ stack-sorting

West's stack-sorting map pushes entries through a stack: \(s(LnR) = s(L)\,s(R)\,n\), with \(n\) the largest entry. On \(S_3\), five permutations sort to 123 and 231 goes to 213, so the degree is \(13/3\). Computed exactly up to \(n = 12\), the degree \(d_{12} \approx 2490.14\) grows by about 1.97 per step.

![Two panels on West's stack-sorting map s. Left, the exact degree dₙ of s on Sₙ for n = 1 to 12 on a log scale, rising from 1, 2, 4.333, 9.333 to 1263 at n = 11 and 2490 at n = 12, close to a straight line. Right, three sequences against n: dₙ^(1/n), rising from 1 through 1.75 at n = 4 to about 1.92 at n = 12; the ratio dₙ/dₙ₋₁, peaking near 2.17 at n = 3 and settling towards 1.97; and the proven lower bound (dₙ/(n + 1)²)^(1/(n + 1)), rising from 1.03 at n = 7 to 1.2299 at n = 12, above the paper's 1.12462 drawn as a dotted line. A shaded band marks the conjectured limit (1.68, 1.73). The title says the limit of dₙ^(1/n) exists and lies in [1.12462, 4].](../../assets/quantifying-noninvertibility/fig_03.png)
*Two panels on West's stack-sorting map s. Left, the exact degree dₙ of s on Sₙ for n = 1 to 12 on a log scale, rising from 1, 2, 4.333, 9.333 to 1263 at n = 11 and 2490 at n = 12, close to a straight line. Right, three sequences against n: dₙ^(1/n), rising from 1 through 1.75 at n = 4 to about 1.92 at n = 12; the ratio dₙ/dₙ₋₁, peaking near 2.17 at n = 3 and settling towards 1.97; and the proven lower bound (dₙ/(n + 1)²)^(1/(n + 1)), rising from 1.03 at n = 7 to 1.2299 at n = 12, above the paper's 1.12462 drawn as a dotted line. A shaded band marks the conjectured limit (1.68, 1.73). The title says the limit of dₙ^(1/n) exists and lies in [1.12462, 4].*

The authors prove the limit of \(d_n^{1/n}\) exists. Gluing permutations makes the sequence nearly supermultiplicative, so a Fekete-type lemma turns each exact value into a lower bound, \((d_n/(n + 1)^2)^{1/(n + 1)}\): \(d_9\) gives their 1.12462, and \(d_{12}\) gives 1.2299. The upper bound is 4.

4 is the growth rate of the Catalan numbers, which count the identity's preimages, the stack-sortable permutations; for \(n \le 8\) that is also the largest fibre. Sampling at \(n = 100\) and 300, they conjecture a limit in \((1.68, 1.73)\), so the ratios near 1.97 must keep falling.

^ games and chips

Nibble sort swaps only the first descent. Its degree has an exact formula, checked here up to \(n = 8\), and tends to \(4e - 9 \approx 1.87313\). On binary words, swapping the first 10 to 01, and chip-firing on a cycle both have degree exactly \(3/2\): same fibres, different dynamics.

Bulgarian solitaire takes a card from each of \(\ell\) piles to make a new pile: \((8,3,3,1,1) \to (7,5,2,2)\). A partition \(\lambda\) has as many preimages as distinct parts \(\ge \ell - 1\). The degree's lim inf is at least 2, it is at most about \(\sqrt{2n/3}\), and they conjecture it tends to 3.

![Bulgarian solitaire degree, computed exactly on all partitions of n for n = 1 to 50, plotted against n with grey vertical lines at the triangular numbers 1, 3, 6, 10, 15, 21, 28, 36, 45. The values start at 1, 1, 1.67, 1.40, zigzag upwards with small dips, cross 2 near n = 23 and reach about 2.22 at n = 50. A dashed line at 2 marks the proved lim inf ≥ 2, and a dotted line at 3 the conjectured limit.](../../assets/quantifying-noninvertibility/fig_04.png)
*Bulgarian solitaire degree, computed exactly on all partitions of n for n = 1 to 50, plotted against n with grey vertical lines at the triangular numbers 1, 3, 6, 10, 15, 21, 28, 36, 45. The values start at 1, 1, 1.67, 1.40, zigzag upwards with small dips, cross 2 near n = 23 and reach about 2.22 at n = 50. A dashed line at 2 marks the proved lim inf ≥ 2, and a dotted line at 3 the conjectured limit.*

Carolina solitaire does the same on compositions, keeping order: \((3,1,3,7,1,8) \to (6,2,2,6,7)\). Here the degree is exact: \(\eta_n/2^{n-1}\), where \(\sum \eta_n x^n = \frac{1 - x}{\sqrt{1 - 4x + 4x^2 - 4x^3 + 4x^4}}\), OEIS A217661. Brute force agrees for \(n \le 11\), ending at \(599/32\).

^ composition

For arbitrary maps on \(n\) points, iterating can amplify degree: the most \(\deg(f^k)/\deg(f)^\gamma\) can be is \(\Theta(n^{1 - 1/2^{k-1}})\) for \(\gamma > 2 - 1/2^{k-1}\), so \(\deg(f^2)/\deg(f)^2\) reaches order \(\sqrt{n}\). For composition, \(\deg(f \circ g) \le \sqrt{n}\,\sqrt{\deg f}\,\deg g\).

Equality there needs \(f\) constant and \(g\) a bijection; running through all pairs of maps on 3 and 4 points finds exactly those 18 and 96. Open: the stack-sorting and Bulgarian limits, alternating adjacent-swap sorts, and whether \(\max \deg(f^2)/\deg(f)^{3/2}\) over \(\sqrt{n}\) converges.
