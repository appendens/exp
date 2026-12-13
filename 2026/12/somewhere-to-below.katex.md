![Title and abstract of The Representation Theory of Somewhere-to-Below Shuffles, by Darij Grinberg (2026).

The representation theory of somewhere-to-below shuffles
Darij Grinberg
Submitted: Sep 29, 2025; Accepted: Apr 15, 2026; Published: Jun 5, 2026
© The author. Released under the CC BY license (International 4.0).

Abstract

The somewhere-to-below shuffles are the elements t_ℓ := cyc_ℓ + cyc_(ℓ,ℓ+1) + cyc_(ℓ,ℓ+1,ℓ+2) + ⋯ + cyc_(ℓ,ℓ+1,…,n) (for ℓ ∈ {1, 2, …, n}) in the group algebra 𝐤[Sₙ] of the n-th symmetric group Sₙ. Their linear combinations are called the one-sided cycle shuffles. We determine the eigenvalues of the action of any one-sided cycle shuffle on any Specht module 𝒮^λ of Sₙ.

Keywords: symmetric group, permutations, card shuffling, top-to-random shuffle, group algebra, filtration, Specht module, representation theory, substitutional analysis.
Mathematics Subject Classifications: 05E99, 20C30, 60J10](../../assets/somewhere-to-below/abstract.png)
*Title and abstract of The Representation Theory of Somewhere-to-Below Shuffles, by Darij Grinberg (2026).

The representation theory of somewhere-to-below shuffles
Darij Grinberg
Submitted: Sep 29, 2025; Accepted: Apr 15, 2026; Published: Jun 5, 2026
© The author. Released under the CC BY license (International 4.0).

Abstract

The somewhere-to-below shuffles are the elements t_ℓ := cyc_ℓ + cyc_(ℓ,ℓ+1) + cyc_(ℓ,ℓ+1,ℓ+2) + ⋯ + cyc_(ℓ,ℓ+1,…,n) (for ℓ ∈ {1, 2, …, n}) in the group algebra 𝐤[Sₙ] of the n-th symmetric group Sₙ. Their linear combinations are called the one-sided cycle shuffles. We determine the eigenvalues of the action of any one-sided cycle shuffle on any Specht module 𝒮^λ of Sₙ.

Keywords: symmetric group, permutations, card shuffling, top-to-random shuffle, group algebra, filtration, Specht module, representation theory, substitutional analysis.
Mathematics Subject Classifications: 05E99, 20C30, 60J10*

📄 Grinberg (2026) The Representation Theory of Somewhere-to-Below Shuffles https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i2p55

^ the shuffles

Take the card in position \(\ell\) of an \(n\)-card deck and push it down to some position \(j \ge \ell\), the cards it passes moving up one. Summing over \(j\) gives \(t_\ell = \mathrm{cyc}_\ell + \mathrm{cyc}_{\ell,\ell+1} + \cdots + \mathrm{cyc}_{\ell,\dots,n}\) in the group algebra of \(S_n\). \(t_1\) is the classic top-to-random shuffle.

![Five decks of five cards A to E drawn as coloured stacks with positions 1 to 5. The first is the original deck A, B, C, D, E. The others show the four terms of t₂: cyc₂ leaves it unchanged; cyc₂₃ gives A, C, B, D, E; cyc₂₃₄ gives A, C, D, B, E; cyc₂₃₄₅ gives A, C, D, E, B, with the moved card B outlined each time. A note says t₂ sends the card in position 2 to some position j ≥ 2 while the cards it passes move up one, that t_ℓ/(n − ℓ + 1) is this move made uniformly at random, and that t₁ is top-to-random.](../../assets/somewhere-to-below/fig_01.png)
*Five decks of five cards A to E drawn as coloured stacks with positions 1 to 5. The first is the original deck A, B, C, D, E. The others show the four terms of \(t_2\): \(\mathrm{cyc}_2\) leaves it unchanged; \(\mathrm{cyc}_{2,3}\) gives A, C, B, D, E; \(\mathrm{cyc}_{2,3,4}\) gives A, C, D, B, E; \(\mathrm{cyc}_{2,3,4,5}\) gives A, C, D, E, B, with the moved card B outlined each time. A note says \(t_2\) sends the card in position 2 to some position \(j \ge 2\) while the cards it passes move up one, that \(t_\ell/(n-\ell+1)\) is this move made uniformly at random, and that \(t_1\) is top-to-random.*

Grinberg and Lafrenière found that these \(n\) operators, though they do not commute, commute up to nilpotent error terms: any combination \(\omega_1 t_1 + \cdots + \omega_n t_n\) has explicitly computable eigenvalues, integers for integer weights, at most a Fibonacci number \(f_{n+1}\) of them distinct.

^ per Specht module

This paper asks the question one irreducible representation at a time: what is the spectrum on each Specht module \(\mathcal{S}^\lambda\)? The answer is indexed by lacunar subsets \(I\) of \(\{1, \dots, n-1\}\), those with no two consecutive elements, which is where the Fibonacci numbers come from.

For lacunar \(I\) let \(m(I,k)\) be the distance from \(k\) up to the next element of \(I \cup \{n+1\}\). Theorem: on \(\mathcal{S}^\lambda\) the eigenvalues of \(\sum\omega_k t_k\) are the numbers \(\sum\omega_k m(I,k)\), each with multiplicity \(c_I^\lambda\), a Littlewood–Richardson coefficient.

![A table of the 8 lacunar subsets I of {1, 2, 3, 4} for n = 5, with the vector m(I,1), …, m(I,5) and the module of the filtration: ∅: 5, 4, 3, 2, 1, H5; {1}: 0, 4, 3, 2, 1, H0 * Z5; {2}: 1, 0, 3, 2, 1, H1 * Z4; {3}: 2, 1, 0, 2, 1, H2 * Z3; {4}: 3, 2, 1, 0, 1, H3 * Z2; {1,3}: 0, 1, 0, 2, 1, H0 * Z2 * Z3; {1,4}: 0, 2, 1, 0, 1, H0 * Z3 * Z2; {2,4}: 1, 0, 1, 0, 1, H1 * Z2 * Z2. A note defines m(I,k) as the distance from k up to the next element of I ∪ {6}, the eigenvalue attached to I as Σ ωₖ m(I,k), Hⱼ as the trivial module, Zⱼ as the Specht module (j−1,1) and * as the induction product.](../../assets/somewhere-to-below/fig_02.png)
*A table of the 8 lacunar subsets I of {1, 2, 3, 4} for n = 5, with the vector m(I,1), …, m(I,5) and the module of the filtration: ∅: 5, 4, 3, 2, 1, H5; {1}: 0, 4, 3, 2, 1, H0 * Z5; {2}: 1, 0, 3, 2, 1, H1 * Z4; {3}: 2, 1, 0, 2, 1, H2 * Z3; {4}: 3, 2, 1, 0, 1, H3 * Z2; {1,3}: 0, 1, 0, 2, 1, H0 * Z2 * Z3; {1,4}: 0, 2, 1, 0, 1, H0 * Z3 * Z2; {2,4}: 1, 0, 1, 0, 1, H1 * Z2 * Z2. A note defines m(I,k) as the distance from k up to the next element of I ∪ {6}, the eigenvalue attached to I as Σ ωₖ m(I,k), Hⱼ as the trivial module, Zⱼ as the Specht module (j−1,1) and * as the induction product.*

Here \(c_I^\lambda\) is the coefficient of \(s_\lambda\) in \(h_{j_1}\,s_{(j_2-1,1)}\,s_{(j_3-1,1)}\cdots\), the \(j\)'s being the gaps of \(I \cup \{n+1\}\) counted from 1. It comes from Fibonacci filtration of the group algebra, whose layers are induction products \(H_{j_1} * Z_{j_2} * \cdots\) of trivial & \((j-1,1)\) modules.

^ examples and checks

Computing \(n = 5\) directly, by projecting \(\mathbf{k}[S_5]\) onto each isotypic component and diagonalising a random combination: the trivial module sees only \(I = \varnothing\), the sign module only {2, 4}, and \(\mathcal{S}^{(2,2,1)}\) sees {2, 4} twice. Every row sums to the dimension \(f^\lambda\).

![A heat-map table for n = 5 of the multiplicity of the eigenvalue attached to each lacunar subset on each Specht module, computed by projecting the group algebra onto isotypic components. S^(5), f = 1: ∅ once. S^(4,1), f = 4: {1}, {2}, {3}, {4} once each. S^(3,2), f = 5: {2}, {3}, {1,3}, {1,4}, {2,4} once each. S^(3,1,1), f = 6: {2}, {3}, {4}, {1,3}, {1,4}, {2,4} once each. S^(2,2,1), f = 5: {3}, {1,3}, {1,4} once and {2,4} twice. S^(2,1,1,1), f = 4: {1,3}, {1,4} once and {2,4} twice. S^(1,1,1,1,1), f = 1: {2,4} once. Each row sums to f.](../../assets/somewhere-to-below/fig_03.png)
*A heat-map table for \(n = 5\) of the multiplicity of the eigenvalue attached to each lacunar subset on each Specht module, computed by projecting the group algebra onto isotypic components. S^(5), f = 1: ∅ once. S^(4,1), f = 4: {1}, {2}, {3}, {4} once each. S^(3,2), f = 5: {2}, {3}, {1,3}, {1,4}, {2,4} once each. S^(3,1,1), f = 6: {2}, {3}, {4}, {1,3}, {1,4}, {2,4} once each. S^(2,2,1), f = 5: {3}, {1,3}, {1,4} once and {2,4} twice. S^(2,1,1,1), f = 4: {1,3}, {1,4} once and {2,4} twice. S^(1,1,1,1,1), f = 1: {2,4} once. Each row sums to \(f\).*

For \(t_1\) alone the eigenvalue of \(I\) is \(\min(I \cup \{n+1\}) - 1\), so on the regular representation it runs over \(0, 1, \dots, n-2\) and \(n\), never \(n-1\). For \(n = 6\) the multiplicities 265, 264, 135, 40, 15, 1 count permutations with 0, 1, 2, 3, 4, 6 fixed points.

![Three bar charts of the eigenvalue multiplicities of top-to-random t₁ on the whole group algebra, bars predicted from lacunar sets and crosses from direct diagonalisation, which agree. n = 4: eigenvalues 0, 1, 2, 4 with multiplicities 9, 8, 6, 1. n = 5: 0, 1, 2, 3, 5 with 44, 45, 20, 10, 1. n = 6: 0, 1, 2, 3, 4, 6 with 265, 264, 135, 40, 15, 1. In each, an arrow marks that n − 1 never occurs.](../../assets/somewhere-to-below/fig_04.png)
*Three bar charts of the eigenvalue multiplicities of top-to-random \(t_1\) on the whole group algebra, bars predicted from lacunar sets and crosses from direct diagonalisation, which agree. \(n = 4\): eigenvalues 0, 1, 2, 4 with multiplicities 9, 8, 6, 1. \(n = 5\): 0, 1, 2, 3, 5 with 44, 45, 20, 10, 1. \(n = 6\): 0, 1, 2, 3, 4, 6 with 265, 264, 135, 40, 15, 1. In each, an arrow marks that \(n - 1\) never occurs.*

The full predicted spectrum of a random combination on \(\mathbf{k}[S_n]\) matched direct diagonalisation for \(n = 3, 4, 5\), and the top-to-random spectrum for \(n = 4, 5, 6\). Grinberg expects a \(q\)-deformation in the Hecke algebra to carry most of this over.
