---
title: "The Insertion Encoding of Cayley Permutations"
authors:
  - Christian Bean
  - Paul C. Bell
  - Abigail Ollson
year: 2026
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i3p26
posted: 2026-12-12 19:53
tw:
bsky:
---

![Title and abstract of The Insertion Encoding of Cayley Permutations, by Christian Bean, Paul C. Bell and Abigail Ollson (2026).

The Insertion Encoding of Cayley Permutations
Christian Bean
Paul C. Bell
Abigail Ollson
Submitted: May 23, 2025; Accepted: Jun 16, 2026; Published: Aug 7, 2026
© The authors. Released under the CC BY license (International 4.0).

Abstract

We introduce the vertical and horizontal insertion encodings for Cayley permutations which naturally generalise the insertion encoding for permutations. In both cases, we fully classify the Cayley permutation classes for which these languages are regular, and provide an algorithm for computing the rational generating functions. We use our algorithm to solve an open problem of Cerbai by enumerating the hare pop-stack sortable Cayley permutations.
Mathematics Subject Classifications: 05A05, 05A15, 05A18](../../assets/cayley-insertion-encoding/abstract.png)
*Title and abstract of The Insertion Encoding of Cayley Permutations, by Christian Bean, Paul C. Bell and Abigail Ollson (2026).

The Insertion Encoding of Cayley Permutations
Christian Bean
Paul C. Bell
Abigail Ollson
Submitted: May 23, 2025; Accepted: Jun 16, 2026; Published: Aug 7, 2026
© The authors. Released under the CC BY license (International 4.0).

Abstract

We introduce the vertical and horizontal insertion encodings for Cayley permutations which naturally generalise the insertion encoding for permutations. In both cases, we fully classify the Cayley permutation classes for which these languages are regular, and provide an algorithm for computing the rational generating functions. We use our algorithm to solve an open problem of Cerbai by enumerating the hare pop-stack sortable Cayley permutations.
Mathematics Subject Classifications: 05A05, 05A15, 05A18*

📄 Bean et al. (2026) The Insertion Encoding of Cayley Permutations https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i3p26

^ words with repeats

A Cayley permutation is a word using every value from 1 up to its maximum, repeats allowed: 312 and 2113 are, 13 is not. They are ordered set partitions in disguise, 21321 being {2,5}{1,4}{3} by positions, and are counted by the Fubini numbers 1, 3, 13, 75, 541, …

![Thirteen small plots, one for each Cayley permutation of size 3, positions across and values up: 111 in green (one value used); 112, 121, 122, 211, 212, 221 in orange (two values); 123, 132, 213, 231, 312, 321 in blue (three values). A note defines a Cayley permutation as a word in which every value from 1 to the maximum appears at least once, repeats allowed, and lists the counts by size, the Fubini numbers 1, 3, 13, 75, 541, 4683, 47293.](../../assets/cayley-insertion-encoding/fig_01.png)
*Thirteen small plots, one for each Cayley permutation of size 3, positions across and values up: 111 in green (one value used); 112, 121, 122, 211, 212, 221 in orange (two values); 123, 132, 213, 231, 312, 321 in blue (three values). A note defines a Cayley permutation as a word in which every value from 1 to the maximum appears at least once, repeats allowed, and lists the counts by size, the Fubini numbers 1, 3, 13, 75, 541, 4683, 47293.*

A word contains a pattern if some subsequence, relabelled to the smallest values in the same order, equals it: 2113 contains 211 via its first three letters. Av(B) is the class avoiding every pattern in B, and the basic question is how many members it has of each size.

^ inserting values

The insertion encoding of a permutation inserts 1, 2, …, n into slots ⋄ that mark where later values go; each step is a letter: fill the slot, or place at its left end, right end or middle. A class whose encodings form a regular language has a rational generating function.

The vertical encoding extends this to repeats: values go in increasing order, equal ones left to right, and each letter also records whether the value is a new maximum (1) or a repeat (0). So 31232 is m11 ℓ21 r20 f11 f10. A horizontal version reads the word the other way.

![The vertical insertion encoding of 31232, one row per step, slots drawn as diamonds and the newly placed value in red. ⋄; then m₁,₁ gives ⋄1⋄ (slot 1, a value with a slot on each side, new maximum); ℓ₂,₁ gives ⋄12⋄ (slot 2, value at the left end, new maximum); r₂,₀ gives ⋄12⋄2 (slot 2, value at the right end, repeat of the current maximum); f₁,₁ gives 312⋄2 (slot 1 filled, new maximum); f₁,₀ gives 31232 (slot 1 filled, repeat). The encoding is m11 ℓ21 r20 f11 f10.](../../assets/cayley-insertion-encoding/fig_02.png)
*The vertical insertion encoding of 31232, one row per step, slots drawn as diamonds and the newly placed value in red. ⋄; then m₁,₁ gives ⋄1⋄ (slot 1, a value with a slot on each side, new maximum); ℓ₂,₁ gives ⋄12⋄ (slot 2, value at the left end, new maximum); r₂,₀ gives ⋄12⋄2 (slot 2, value at the right end, repeat of the current maximum); f₁,₁ gives 312⋄2 (slot 1 filled, new maximum); f₁,₀ gives 31232 (slot 1 filled, repeat). The encoding is m11 ℓ21 r20 f11 f10.*

^ bounded slots

Regularity needs a bound on open slots, since each must still be filled. Theorem 6: Av(B) has boundedly many slots exactly when B meets each of nine families of vertical stackings, a lower and an upper pattern each increasing, decreasing or constant.

The engine is an Erdős–Szekeres argument with ties: any sequence of length n⁴ has a subsequence of length n that is increasing, decreasing or constant. Too many open slots force such a monotone or constant arrangement of values, and so one of the nine families.

^ examples and counts

A context-free example: a word avoids 211 and 312 exactly when every insertion goes into slot 1 (Proposition 1). A two-symbol grammar then generates the encodings and gives the little Schröder numbers 1, 3, 11, 45, 197, 903, …, whose generating function is not rational.

![Left, vertical encodings of six Cayley permutations. 1223 = ℓ11 ℓ11 ℓ10 f11, 13324 = ℓ11 m11 ℓ11 f10 f11 and 12213 = ℓ11 m10 ℓ11 f10 f11 avoid 211 and 312 and use only slot 1; 2113 = m11 ℓ20 f11 f11, 2312 = m11 ℓ11 f20 f11 and 312 = m11 f21 f11 contain a pattern and use slot 2. A note states Proposition 1, checked for all 5,316 Cayley permutations of size 1 to 6. Right, a log plot: all Cayley permutations, the grammar S → f | ℓC | rS | mSC, C → S | f₀ | ℓ₀C | r₀S | m₀SC giving 1, 3, 11, 45, 197, 903, 4279, 20793, and Av(211, 312) by brute force matching through size 7.](../../assets/cayley-insertion-encoding/fig_03.png)
*Left, vertical encodings of six Cayley permutations. 1223 = ℓ11 ℓ11 ℓ10 f11, 13324 = ℓ11 m11 ℓ11 f10 f11 and 12213 = ℓ11 m10 ℓ11 f10 f11 avoid 211 and 312 and use only slot 1; 2113 = m11 ℓ20 f11 f11, 2312 = m11 ℓ11 f20 f11 and 312 = m11 f21 f11 contain a pattern and use slot 2. A note states Proposition 1, checked for all 5,316 Cayley permutations of size 1 to 6. Right, a log plot: all Cayley permutations, the grammar S → f | ℓC | rS | mSC, C → S | f₀ | ℓ₀C | r₀S | m₀SC giving 1, 3, 11, 45, 197, 903, 4279, 20793, and Av(211, 312) by brute force matching through size 7.*

For slot-bounded classes the authors build the automaton from tilings, gridded diagrams tracking where pattern occurrences could still form; on three-pattern bases this averages 17.9 states against 180.7 before. 7,498 of the 8,191 sets of size-3 patterns give a regular encoding.

Payoff: the hare pop-stack sortable Cayley permutations, Av(231, 312, 2121), counted 1, 3, 11, 41, 151, 553, 2023, …, answering a question of Cerbai. Here Av(112, 212, 213, 312) stays at two slots and gives 3ⁿ⁻¹; brute force reproduces all four sequences to size 7.

![Left, the most slots open at once in the vertical encoding, for sizes 1 to 7: all Cayley permutations and Av(211, 312) reach 1, 1, 2, 2, 3, 3, 4; Av(231, 312, 2121) reaches 3 and stays there to size 7; Av(112, 212, 213, 312) never exceeds 2. Right, brute-force counts for sizes 1 to 7: Av(211, 312) 1, 3, 11, 45, 197, 903, 4279 (little Schröder, context-free); Av(112, 212, 213, 312) 1, 3, 9, 27, 81, 243, 729 (x/(1 − 3x), 2 slots); Av(231, 312, 2121) 1, 3, 11, 41, 151, 553, 2023 (hare pop-stack sortable); Av(123, 132) 1, 3, 11, 43, 171, 683, 2731 (regular horizontally). All four agree with the paper.](../../assets/cayley-insertion-encoding/fig_04.png)
*Left, the most slots open at once in the vertical encoding, for sizes 1 to 7: all Cayley permutations and Av(211, 312) reach 1, 1, 2, 2, 3, 3, 4; Av(231, 312, 2121) reaches 3 and stays there to size 7; Av(112, 212, 213, 312) never exceeds 2. Right, brute-force counts for sizes 1 to 7: Av(211, 312) 1, 3, 11, 45, 197, 903, 4279 (little Schröder, context-free); Av(112, 212, 213, 312) 1, 3, 9, 27, 81, 243, 729 (x/(1 − 3x), 2 slots); Av(231, 312, 2121) 1, 3, 11, 41, 151, 553, 2023 (hare pop-stack sortable); Av(123, 132) 1, 3, 11, 43, 171, 683, 2731 (regular horizontally). All four agree with the paper.*

^ limits

Limits: Av(111), Av(112), Av(121), Av(123), Av(132) have no regular encoding of either kind. Open: deciding which classes have context-free encodings, computing algebraic generating functions automatically, and the same programme for set partitions.
