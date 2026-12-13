---
title: "Permutations Avoiding Bipartite Partially Ordered Patterns Have a Regular Insertion Encoding"
authors:
  - Christian Bean
  - Émile Nadeau
  - Jay Pantone
  - Henning Ulfarsson
year: 2024
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v31i3p3
posted: 2026-12-12 19:56
tw:
bsky:
---

![Title and abstract of Permutations Avoiding Bipartite Partially Ordered Patterns Have a Regular Insertion Encoding, by Christian Bean, Émile Nadeau, Jay Pantone and Henning Ulfarsson (2024).

Permutations Avoiding Bipartite Partially Ordered
Patterns Have a Regular Insertion Encoding
Christian Bean
Émile Nadeau
Jay Pantone
Henning Ulfarsson
Submitted: Jan 2, 2024; Accepted: Apr 8, 2024; Published: Jul 12, 2024
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

We prove that any class of permutations defined by avoiding a partially ordered pattern (POP) with height at most two has a regular insertion encoding and thus has a rational generating function. Then, we use Combinatorial Exploration to find combinatorial specifications and generating functions for hundreds of other permutation classes defined by avoiding a size 5 POP, allowing us to resolve several conjectures of Gao and Kitaev (2019) and of Chen and Lin (2024).
Mathematics Subject Classifications: 05A15, 05-08, 68W30](../../assets/bipartite-pop-insertion-encoding/abstract.png)
*Title and abstract of Permutations Avoiding Bipartite Partially Ordered Patterns Have a Regular Insertion Encoding, by Christian Bean, Émile Nadeau, Jay Pantone and Henning Ulfarsson (2024).

Permutations Avoiding Bipartite Partially Ordered
Patterns Have a Regular Insertion Encoding
Christian Bean
Émile Nadeau
Jay Pantone
Henning Ulfarsson
Submitted: Jan 2, 2024; Accepted: Apr 8, 2024; Published: Jul 12, 2024
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

We prove that any class of permutations defined by avoiding a partially ordered pattern (POP) with height at most two has a regular insertion encoding and thus has a rational generating function. Then, we use Combinatorial Exploration to find combinatorial specifications and generating functions for hundreds of other permutation classes defined by avoiding a size 5 POP, allowing us to resolve several conjectures of Gao and Kitaev (2019) and of Chen and Lin (2024).
Mathematics Subject Classifications: 05A15, 05-08, 68W30*

📄 Bean et al. (2024) Permutations Avoiding Bipartite Partially Ordered Patterns Have a Regular Insertion Encoding https://www.combinatorics.org/ojs/index.php/eljc/article/view/v31i3p3

^ patterns as posets

A partially ordered pattern (POP) is a poset on positions 1…k. A permutation contains it if some k entries, read left to right, have values obeying every relation, with unrelated pairs free. Λ: 1 < 3, 2 < 3 asks for an entry larger than two entries to its left.

Avoiding a POP means avoiding every size-k permutation that obeys it, so a POP is a compact way to name a basis. A chain is an ordinary pattern: 2 < 3 < 1 < 4 is just 3124. Λ gives Av(123, 213), the permutations counted by 2ⁿ⁻¹; the N shape gives a basis of five.

![Three partially ordered patterns drawn as Hasse diagrams on positions, each above the plots of its basis. Λ: 1 < 3, 2 < 3, bipartite (height 2), basis 123 and 213. N: 1 < 3, 2 < 3, 2 < 4, bipartite, basis 1234, 1243, 2134, 2143, 3142. The chain 2 < 3 < 1 < 4, height 4, basis the single permutation 3124. The title says a partially ordered pattern constrains only some pairs of values by position, and the class avoiding it has as basis every permutation of that size obeying the order.](../../assets/bipartite-pop-insertion-encoding/fig_01.png)
*Three partially ordered patterns drawn as Hasse diagrams on positions, each above the plots of its basis. Λ: 1 < 3, 2 < 3, bipartite (height 2), basis 123 and 213. N: 1 < 3, 2 < 3, 2 < 4, bipartite, basis 1234, 1243, 2134, 2143, 3142. The chain 2 < 3 < 1 < 4, height 4, basis the single permutation 3124. The title says a partially ordered pattern constrains only some pairs of values by position, and the class avoiding it has as basis every permutation of that size obeying the order.*

^ regular encodings

The insertion encoding builds a permutation by inserting 1, 2, …, n into slots, one letter per step. When a class's encodings form a regular language, an automaton exists and the generating function is rational, computable by Vatter's algorithm.

Albert, Linton and Ruškuc decided when: Av(B) has a regular encoding exactly when B contains a permutation of each of four kinds, split into lower and upper values with each part monotone: up below and up above, down–down, up–down, down–up.

![Four permutation plots of size 5, each split by a dashed line into lower values (green) and upper values (purple): increasing below and above, 13245; decreasing below and above, 52413; increasing below and decreasing above, 15243; decreasing below and increasing above, 32415. The title states the Albert–Linton–Ruškuc criterion: Av(B) has a regular insertion encoding exactly when B contains a permutation of each of these four kinds.](../../assets/bipartite-pop-insertion-encoding/fig_02.png)
*Four permutation plots of size 5, each split by a dashed line into lower values (green) and upper values (purple): increasing below and above, 13245; decreasing below and above, 52413; increasing below and decreasing above, 15243; decreasing below and increasing above, 32415. The title states the Albert–Linton–Ruškuc criterion: Av(B) has a regular insertion encoding exactly when B contains a permutation of each of these four kinds.*

^ the theorem

Theorem: Av(P) for a POP P has a regular insertion encoding exactly when P is bipartite, of height at most 2, with no chain a < b < c. So every such class has a rational generating function, and one can be computed.

Bipartite gives regular: let L be the elements below something and U the rest. Every relation points from L up to U, so giving L the smallest values and U the largest, each block increasing or decreasing, always obeys P. That is a basis element of each of the four kinds.

![Top, the proof that bipartite implies regular for N: with L = {1, 2} the bottoms of 2-chains and U = {3, 4}, giving L the small values and U the large ones, each block up or down, yields 1234, 1243, 2134 and 2143, all obeying N, one of each kind. Bottom, the proof that a 3-chain prevents regularity, with plots of 123 and 3124: every basis element shows the same pattern on the chain's three positions, and any split leaves two of them on one side in a fixed order, ruling out at least one kind; checked, 123 lies in 3 of the 4 kinds and 3124 in 1.](../../assets/bipartite-pop-insertion-encoding/fig_03.png)
*Top, the proof that bipartite implies regular for N: with L = {1, 2} the bottoms of 2-chains and U = {3, 4}, giving L the small values and U the large ones, each block up or down, yields 1234, 1243, 2134 and 2143, all obeying N, one of each kind. Bottom, the proof that a 3-chain prevents regularity, with plots of 123 and 3124: every basis element shows the same pattern on the chain's three positions, and any split leaves two of them on one side in a fixed order, ruling out at least one kind; checked, 123 lies in 3 of the 4 kinds and 3124 in 1.*

A 3-chain blocks it: every basis element shows the same pattern on the chain's three positions, and any split into lower and upper values leaves two of them together in a fixed order, so some kind never occurs. 3124 lies in only one of the four kinds.

^ checks and counts

Checked over every labelled poset on 3, 4 and 5 points (19, 219, 4,231): the four-kinds test passes for exactly the bipartite ones, 13, 87 and 841. Up to reversal and complement that is 223 on five points, the paper's count of regular size-5 classes.

![Left, the most slots open at once in the insertion encoding for sizes 1 to 8: Λ stays at 2 and N at 3 from size 5, while Av(123) and Av(3124) reach 4 by size 7. Right, a table: labelled posets on 3, 4 and 5 points number 19, 219 and 4,231; of these 13, 87 and 841 are bipartite, and the same 13, 87 and 841 pass the four-kinds test; up to reversal and complement there are 223 bipartite posets on 5 points. Counts for sizes 1 to 8: Λ 1, 2, 4, 8, 16, 32, 64, 128; N 1, 2, 6, 19, 59, 180, 544, 1637; Av(123) 1, 2, 5, 14, 42, 132, 429, 1430; Av(3124) 1, 2, 6, 23, 103, 512, 2740, 15485.](../../assets/bipartite-pop-insertion-encoding/fig_04.png)
*Left, the most slots open at once in the insertion encoding for sizes 1 to 8: Λ stays at 2 and N at 3 from size 5, while Av(123) and Av(3124) reach 4 by size 7. Right, a table: labelled posets on 3, 4 and 5 points number 19, 219 and 4,231; of these 13, 87 and 841 are bipartite, and the same 13, 87 and 841 pass the four-kinds test; up to reversal and complement there are 223 bipartite posets on 5 points. Counts for sizes 1 to 8: Λ 1, 2, 4, 8, 16, 32, 64, 128; N 1, 2, 6, 19, 59, 180, 544, 1637; Av(123) 1, 2, 5, 14, 42, 132, 429, 1430; Av(3124) 1, 2, 6, 23, 103, 512, 2740, 15485.*

The authors then ran Combinatorial Exploration on all size-5 POP classes, confirming four conjectures of Gao and Kitaev and refuting one: that class has 443,592 permutations of size 10, not the conjectured 443,594. One conjecture, Av(45123, 45213), stays open.

^ beyond height two

Height 3 can be far wilder: Av(1234, 1324), a POP class, is conjectured to have a generating function that is not even D-finite. Conjecture: a POP class has a rational generating function exactly when its poset is bipartite.
