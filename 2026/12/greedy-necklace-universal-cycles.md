---
title: "Generalizing the Classic Greedy and Necklace Constructions of de Bruijn Sequences and Universal Cycles"
authors:
  - Joe Sawada
  - Aaron Williams
  - Dennis Wong
year: 2016
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i1p24
posted: 2026-12-12 19:27
tw:
bsky:
---

![Title and abstract of Generalizing the Classic Greedy and Necklace Constructions of de Bruijn Sequences and Universal Cycles, by Joe Sawada, Aaron Williams and Dennis Wong (2016).

Generalizing the Classic Greedy and
Necklace Constructions of
de Bruijn Sequences and Universal Cycles
Joe Sawada
Aaron Williams
Dennis Wong
Submitted: Aug 26, 2015; Accepted: Jan 23, 2016; Published: Feb 5, 2016
Mathematics Subject Classifications: 05A05, 05A15

Abstract

We present a class of languages that have an interesting property: For each language 𝐋 in the class, both the classic greedy algorithm and the classic Lyndon word (or necklace) concatenation algorithm provide the lexicographically smallest universal cycle for 𝐋. The languages consist of length n strings over {1, 2, …, k} that are closed under rotation with their subset of necklaces also being closed under replacing any suffix of length i by i copies of k. Examples include all strings (in which case universal cycles are commonly known as de Bruijn sequences), strings that sum to at least s, strings with at most d cyclic descents for a fixed d > 0, strings with at most d cyclic decrements for a fixed d > 0, and strings avoiding a given period. Our class is also closed under both union and intersection, and our results generalize results of several previous papers.](../../assets/greedy-necklace-universal-cycles/abstract.png)
*Title and abstract of Generalizing the Classic Greedy and Necklace Constructions of de Bruijn Sequences and Universal Cycles, by Joe Sawada, Aaron Williams and Dennis Wong (2016).

Generalizing the Classic Greedy and
Necklace Constructions of
de Bruijn Sequences and Universal Cycles
Joe Sawada
Aaron Williams
Dennis Wong
Submitted: Aug 26, 2015; Accepted: Jan 23, 2016; Published: Feb 5, 2016
Mathematics Subject Classifications: 05A05, 05A15

Abstract

We present a class of languages that have an interesting property: For each language 𝐋 in the class, both the classic greedy algorithm and the classic Lyndon word (or necklace) concatenation algorithm provide the lexicographically smallest universal cycle for 𝐋. The languages consist of length n strings over {1, 2, …, k} that are closed under rotation with their subset of necklaces also being closed under replacing any suffix of length i by i copies of k. Examples include all strings (in which case universal cycles are commonly known as de Bruijn sequences), strings that sum to at least s, strings with at most d cyclic descents for a fixed d > 0, strings with at most d cyclic decrements for a fixed d > 0, and strings avoiding a given period. Our class is also closed under both union and intersection, and our results generalize results of several previous papers.*

📄 Sawada et al. (2016) Generalizing the Classic Greedy and Necklace Constructions of de Bruijn Sequences and Universal Cycles https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i1p24

^ universal cycles

A universal cycle for a set S of length-n strings is a cyclic sequence of length |S| in which every string of S appears exactly once as a window. For S = all k-ary strings this is a de Bruijn sequence; Chung, Diaconis and Graham asked about other sets in 1992.

Two classic routes to the smallest de Bruijn sequence. Greedy: start from kⁿ⁻¹ and keep appending the smallest symbol that makes a new window. Necklace (FKM): list necklaces in lexicographic order and concatenate their aperiodic prefixes. For n = 2, k = 3 both give 112132233.

^ the theorem

Sawada, Williams and Wong run both on a subset S. Theorem 1: if S is closed under rotation and its necklaces stay in S when any suffix of length i is replaced by kⁱ, the two constructions output the same cycle, and it is the lexicographically smallest universal cycle for S.

Strings of length 4 over {1, 2, 3} with digit sum at least 10: the necklaces 1333, 2233, 2323, 2333, 3333 have aperiodic prefixes 1333 · 2233 · 23 · 2333 · 3, giving 133322332323333, a cycle through all 15 strings. The greedy run gives the same.

![Left, the necklaces of length 4 over {1, 2, 3} with digit sum at least 10, in lexicographic order, each with its aperiodic prefix: 1333 → 1333, 2233 → 2233, 2323 → 23, 2333 → 2333, 3333 → 3; their concatenation 1333 · 2233 · 23 · 2333 · 3 = 133322332323333. Right, that sequence drawn as a ring of 15 coloured symbols with its 15 cyclic windows listed, 1333, 3332, 3322, 3223, 2233, 2332, 3323, 3232, 2323, 3233, 2333, 3333, 3331, 3313, 3133, which are all 15 strings with digit sum at least 10, each once; a note says the greedy run from 333 gives the same cycle.](../../assets/greedy-necklace-universal-cycles/fig_01.png)
*Left, the necklaces of length 4 over {1, 2, 3} with digit sum at least 10, in lexicographic order, each with its aperiodic prefix: 1333 → 1333, 2233 → 2233, 2323 → 23, 2333 → 2333, 3333 → 3; their concatenation 1333 · 2233 · 23 · 2333 · 3 = 133322332323333. Right, that sequence drawn as a ring of 15 coloured symbols with its 15 cyclic windows listed, 1333, 3332, 3322, 3223, 2233, 2332, 3323, 3232, 2323, 3233, 2333, 3333, 3331, 3313, 3133, which are all 15 strings with digit sum at least 10, each once; a note says the greedy run from 333 gives the same cycle.*

The condition says raising a tail to all k's never leaves the language. Digit sums only grow, so sum ≥ s qualifies; so do at most d cyclic descents or decrements, at least ℓ copies of k, avoiding a cyclic factor that omits k, and periods drawn from a set containing n.

![Left, the k-suffix closure for digit sum at least 8 with n = 4 and k = 3: from the necklace 1223 (sum 8), replacing suffixes of length 1 to 4 by 3s gives 1223, 1233, 1333, 3333, with sums 8, 9, 10, 12, all in the language. Right, a rotation-closed language that fails: strings of length 3 over {1, 2, 3} with no cyclic factor 13 contain the necklace 111 but not 113.](../../assets/greedy-necklace-universal-cycles/fig_02.png)
*Left, the k-suffix closure for digit sum at least 8 with n = 4 and k = 3: from the necklace 1223 (sum 8), replacing suffixes of length 1 to 4 by 3s gives 1223, 1233, 1333, 3333, with sums 8, 9, 10, 12, all in the language. Right, a rotation-closed language that fails: strings of length 3 over {1, 2, 3} with no cyclic factor 13 contain the necklace 111 but not 113.*

Theorem 2 compresses the condition to one step: the language must be closed under τ, which turns the rightmost symbol below k into k. Such languages form an ideal of a poset on strings, and the class is closed under union and intersection.

^ tests and failures

Testing on twelve languages: whenever the hypothesis holds, greedy and necklace concatenation agree and match the smallest universal cycle found by exhaustive search. Aperiodic strings fail the condition only at kⁿ, which Corollary 1 allows.

![A table of twelve languages tested by computer, with size, whether the necklaces are k-suffix closed, whether greedy equals necklace concatenation, and whether both are the lexicographically smallest universal cycle. All strings for (n, k) = (2, 3), (3, 3), (4, 3), (5, 2); digit sum at least 10 and at least 8 for n = 4, k = 3; at most one cyclic descent; at most one cyclic decrement; at least two 3s; no cyclic factor 12: all yes. Aperiodic strings for n = 4, k = 2: closure fails only at 2222, as Corollary 1 allows, and both checks pass. No cyclic factor 13 for n = 3, k = 3: closure fails and both checks fail.](../../assets/greedy-necklace-universal-cycles/fig_03.png)
*A table of twelve languages tested by computer, with size, whether the necklaces are k-suffix closed, whether greedy equals necklace concatenation, and whether both are the lexicographically smallest universal cycle. All strings for (n, k) = (2, 3), (3, 3), (4, 3), (5, 2); digit sum at least 10 and at least 8 for n = 4, k = 3; at most one cyclic descent; at most one cyclic decrement; at least two 3s; no cyclic factor 12: all yes. Aperiodic strings for n = 4, k = 2: closure fails only at 2222, as Corollary 1 allows, and both checks pass. No cyclic factor 13 for n = 3, k = 3: closure fails and both checks fail.*

Without the hypothesis both break. Length-3 strings over {1,2,3} avoiding the cyclic factor 13 are rotation-closed, but 111 is a necklace and 113 is excluded. Necklace concatenation misses four strings; greedy gives a universal cycle, but not the smallest.

![Three outputs for the 18 strings of length 3 over {1, 2, 3} with no cyclic factor 13. Necklace concatenation, 1 · 112 · 122 · 123 · 2 · 223 · 233 · 3 = 111212212322232333, is not a universal cycle: its windows include 331 and 311, outside the language, and miss 211, 312, 231 and 332. Greedy gives 221112122231232333, a universal cycle but not the smallest. Exhaustive search finds the smallest, 111212223123233322.](../../assets/greedy-necklace-universal-cycles/fig_04.png)
*Three outputs for the 18 strings of length 3 over {1, 2, 3} with no cyclic factor 13. Necklace concatenation, 1 · 112 · 122 · 123 · 2 · 223 · 233 · 3 = 111212212322232333, is not a universal cycle: its windows include 331 and 311, outside the language, and miss 211, 312, 231 and 332. Greedy gives 221112122231232333, a universal cycle but not the smallest. Exhaustive search finds the smallest, 111212223123233322.*

^ what follows

Corollary 3: every language in the class has a universal cycle, and the theorem covers earlier constructions by Moreno (rotations of the largest necklaces) and Au (aperiodic strings). Left open: exactly when FKM, or greedy, works.
