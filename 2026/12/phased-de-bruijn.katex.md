![Title and abstract of Phased Multi de Bruijn Sequences, by Glenn Tesler (2026).

Phased Multi de Bruijn sequences
Glenn Tesler
Submitted: Jul 23, 2022; Accepted: Nov 25, 2025; Published: Apr 14, 2026
© The author. Released under the CC BY-ND license (International 4.0).

Abstract

We introduce phased multi de Bruijn sequences, a generalization of de Bruijn sequences. A phased string is a string whose positions sequentially rotate through several alphabets; e.g., “0Ax1Ay1By0Az1Bx” rotates through alphabets Ω₀ = {0, 1}, Ω₁ = {A, B}, and Ω₂ = {x, y, z}. We consider cyclic phased strings in which all possible phased k-mers (phased strings of length k) occur with particular multiplicities, depending on their “phase” (the alphabet they start in). For example, consider the cycle (s) = (0Ax1Ay1By0Az0By1Bx0Ay0Bx1Bz1Ax0Bz1Az) in these alphabets. All possible phased 2-mers starting in phases 0, 1, and 2 respectively have multiplicities 3, 2, and 2; e.g., “0A” occurs three times, “Ax” occurs twice, and “z0” occurs twice (including the occurrence that wraps around the cycle). We determine parameters (k, number of phases, alphabet sizes, and multiplicities) for which this is possible. Then we count the total number of phased multi de Bruijn sequences for these parameters. This extends classical de Bruijn sequences and multi de Bruijn sequences (our previous generalization of de Bruijn sequences in which all possible k-mers over one alphabet occur m times each). Our method of counting the sequences uses a change of basis for the Laplacian matrix; this also gives a new proof for the number of classical de Bruijn sequences, as they are a special case of this framework.
Mathematics Subject Classifications: 05C30, 05C38, 05C45, 05A15](../../assets/phased-de-bruijn/abstract.png)
*Title and abstract of Phased Multi de Bruijn Sequences, by Glenn Tesler (2026).

Phased Multi de Bruijn sequences
Glenn Tesler
Submitted: Jul 23, 2022; Accepted: Nov 25, 2025; Published: Apr 14, 2026
© The author. Released under the CC BY-ND license (International 4.0).

Abstract

We introduce phased multi de Bruijn sequences, a generalization of de Bruijn sequences. A phased string is a string whose positions sequentially rotate through several alphabets; e.g., “0Ax1Ay1By0Az1Bx” rotates through alphabets Ω₀ = {0, 1}, Ω₁ = {A, B}, and Ω₂ = {x, y, z}. We consider cyclic phased strings in which all possible phased k-mers (phased strings of length k) occur with particular multiplicities, depending on their “phase” (the alphabet they start in). For example, consider the cycle (s) = (0Ax1Ay1By0Az0By1Bx0Ay0Bx1Bz1Ax0Bz1Az) in these alphabets. All possible phased 2-mers starting in phases 0, 1, and 2 respectively have multiplicities 3, 2, and 2; e.g., “0A” occurs three times, “Ax” occurs twice, and “z0” occurs twice (including the occurrence that wraps around the cycle). We determine parameters (k, number of phases, alphabet sizes, and multiplicities) for which this is possible. Then we count the total number of phased multi de Bruijn sequences for these parameters. This extends classical de Bruijn sequences and multi de Bruijn sequences (our previous generalization of de Bruijn sequences in which all possible k-mers over one alphabet occur m times each). Our method of counting the sequences uses a change of basis for the Laplacian matrix; this also gives a new proof for the number of classical de Bruijn sequences, as they are a special case of this framework.
Mathematics Subject Classifications: 05C30, 05C38, 05C45, 05A15*

📄 Tesler (2026) Phased Multi de Bruijn Sequences https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i2p2

^ phased sequences

A de Bruijn sequence is a cycle in which every length-\(k\) word over an alphabet appears exactly once. Tesler lets the alphabet change with position, cycling through \(p\) alphabets, and asks each phased \(k\)-mer to appear a number of times \(m_i\) set by the phase it starts in.

An example with alphabets {0,1}, {A,B}, {x,y,z} and \(k = 2\): a 36-symbol cycle in which each 2-mer starting in phase 0 appears three times and each one starting in phase 1 or 2 twice. This one comes from a random Euler circuit; the abstract shows another.

![Left, a cycle of 36 coloured symbols read clockwise, 0Az1Ax0Ax1By0Bx1Bx0Bz0Ay1Az1Bz0By1Ay, whose positions cycle through phase 0 {0, 1} in blue, phase 1 {A, B} in orange and phase 2 {x, y, z} in green. Right, three count tables of its 2-mers: every 2-mer from {0, 1} into {A, B} occurs 3 times; every 2-mer from {A, B} into {x, y, z} occurs twice; every 2-mer from {x, y, z} into {0, 1} occurs twice, including the one that wraps around.](../../assets/phased-de-bruijn/fig_01.png)
*Left, a cycle of 36 coloured symbols read clockwise, 0Az1Ax0Ax1By0Bx1Bx0Bz0Ay1Az1Bz0By1Ay, whose positions cycle through phase 0 {0, 1} in blue, phase 1 {A, B} in orange and phase 2 {x, y, z} in green. Right, three count tables of its 2-mers: every 2-mer from {0, 1} into {A, B} occurs 3 times; every 2-mer from {A, B} into {x, y, z} occurs twice; every 2-mer from {x, y, z} into {0, 1} occurs twice, including the one that wraps around.*

^ when they exist

Not every choice of \(m\) works. Phase \(i\) has \(\theta_i = q_i q_{i+1}\cdots q_{i+k-1}\) possible \(k\)-mers, and a cycle passes through each phase equally often, so \(m_0\theta_0 = m_1\theta_1 = \cdots\) is needed. Corollary 11: that compatibility suffices, and the cycle has length \(p\,m_i\theta_i\).

Compatibility can force large multiplicities: with alphabet sizes 2, 4, 6 and \(k \equiv 1 \pmod 3\) the smallest solution is \(m = (6, 3, 2)\). When \(p\) divides \(k\) every phase sees each alphabet equally often and all the \(m_i\) must agree (Lemma 5).

![A table of compatible parameters. For alphabet sizes (2, 4, 6) and k from 1 to 6: θ = (2, 4, 6), (8, 24, 12), (48, 48, 48), (96, 192, 288), (384, 1152, 576), (2304, 2304, 2304); smallest multiplicities (6, 3, 2), (3, 1, 2), (1, 1, 1), (6, 3, 2), (3, 1, 2), (1, 1, 1); cycle lengths 36, 72, 144, 1728, 3456, 6912. For sizes (2, 3): smallest multiplicities alternate (3, 2) for odd k and (1, 1) for even k, with lengths 12, 12, 72, 72, 432, 432. Unequal multiplicities are highlighted in red; a note gives the rule mᵢ = lcm(θ)/θᵢ.](../../assets/phased-de-bruijn/fig_02.png)
*A table of compatible parameters. For alphabet sizes (2, 4, 6) and \(k\) from 1 to 6: θ = (2, 4, 6), (8, 24, 12), (48, 48, 48), (96, 192, 288), (384, 1152, 576), (2304, 2304, 2304); smallest multiplicities (6, 3, 2), (3, 1, 2), (1, 1, 1), (6, 3, 2), (3, 1, 2), (1, 1, 1); cycle lengths 36, 72, 144, 1728, 3456, 6912. For sizes (2, 3): smallest multiplicities alternate (3, 2) for odd \(k\) and (1, 1) for even \(k\), with lengths 12, 12, 72, 72, 432, 432. Unequal multiplicities are highlighted in red; a note gives the rule \(m_i = \operatorname{lcm}(\theta)/\theta_i\).*

^ counting circuits

The proof runs through a phased de Bruijn multigraph. Vertices are phased \((k-1)\)-mers; each phase-\(i\) \(k\)-mer becomes \(m_i\) parallel edges from its prefix to its suffix; sequences are Euler circuits. The graph is always strongly connected, and balanced exactly under compatibility.

![The phased de Bruijn multigraph for alphabets {0, 1}, {A, B}, {x, y, z} and k = 2, drawn in three columns. Blue edges run from 0 and 1 to A and B, each standing for 3 parallel copies; orange edges from A and B to x, y and z, 2 copies each; green edges curve back from x, y and z to 0 and 1, 2 copies each. A note checks the balance: 0 and 1 have in-degree 3·2 and out-degree 2·3, both 6; A and B have 2·3 and 3·2, both 6; x, y and z have 2·2 and 2·2, both 4.](../../assets/phased-de-bruijn/fig_03.png)
*The phased de Bruijn multigraph for alphabets {0, 1}, {A, B}, {x, y, z} and k = 2, drawn in three columns. Blue edges run from 0 and 1 to A and B, each standing for 3 parallel copies; orange edges from A and B to x, y and z, 2 copies each; green edges curve back from x, y and z to 0 and 1, 2 copies each. A note checks the balance: 0 and 1 have in-degree 3·2 and out-degree 2·3, both 6; A and B have 2·3 and 3·2, both 6; x, y and z have 2·2 and 2·2, both 4.*

The BEST theorem counts Euler circuits through spanning arborescences, and Tesler gets those from the Laplacian's spectrum after a change of basis. Linearisations beginning with a given phase-\(i\) \(k\)-mer number \(W/\theta_i\), with \(W = \prod_j \bigl((m_j q_j)!/(m_j!)^{q_j}\bigr)^{n_{j+1}}\).

Here \(n_j\) counts the phased \((k-1)\)-mers starting in phase \(j\). One phase with \(m = 1\) gives \((q!)^{q^{k-1}}/q^k\), the classical count of van Aardenne-Ehrenfest and de Bruijn (binary case: Sainte-Marie, 1894); one phase with general \(m\) gives Tesler's multi de Bruijn count.

^ checks

Exhaustive search on small cases agrees for every starting phase: alphabets of sizes 2 and 3 with \(k = 2\) give 48 sequences from a fixed 2-mer when \(m = (1, 1)\), and 291,600 when \(m = (2, 2)\). For the 36-symbol example the formula gives 174,960,000 from each phase-0 start.

![A table comparing exhaustive search with the formula W/θᵢ for the number of linearised sequences beginning with a fixed k-mer. One phase of size 2, k = 3, m = 1: 2 and 2. One phase of size 2, k = 2, m = 2: 9 and 9. Two phases of sizes 2 and 2, k = 2, m = (1, 1): 4 and 4. Sizes 2 and 3, k = 2, m = (1, 1): 48 and 48. Sizes 2 and 3, k = 2, m = (2, 2): 291,600 and 291,600, for every starting phase.](../../assets/phased-de-bruijn/fig_04.png)
*A table comparing exhaustive search with the formula W/θᵢ for the number of linearised sequences beginning with a fixed k-mer. One phase of size 2, k = 3, m = 1: 2 and 2. One phase of size 2, k = 2, m = 2: 9 and 9. Two phases of sizes 2 and 2, k = 2, m = (1, 1): 4 and 4. Sizes 2 and 3, k = 2, m = (1, 1): 48 and 48. Sizes 2 and 3, k = 2, m = (2, 2): 291,600 and 291,600, for every starting phase.*

Counting cycles rather than linearisations means correcting for cycles that repeat a shorter one: a sum over divisors \(r\) of \(g = \gcd(m_i)\), weighted by Euler's \(\varphi(r)\), of the counts with multiplicities \(m/r\).

^ applications

The closing sections turn outward: phased multi de Bruijn sequences are universal cycles for walks in periodic irreducible Markov chains, and Section 5 applies the counts to shuffling a deck when its suits are shifted.
