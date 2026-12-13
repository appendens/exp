---
title: "A Connection Between Unbordered Partial Words and Sparse Rulers"
authors:
  - Aleksi Saarela
  - Aleksi Vanhatalo
year: 2026
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i1p40
posted: 2026-12-12 20:13
tw:
bsky:
---

![Title and abstract of A Connection Between Unbordered Partial Words and Sparse Rulers, by Aleksi Saarela and Aleksi Vanhatalo (2026).

A Connection Between Unbordered Partial Words
and Sparse Rulers
Aleksi Saarela
Aleksi Vanhatalo
Submitted: Jan 24, 2025; Accepted: Jan 19, 2026; Published: Feb 27, 2026
© The authors. Released under the CC BY license (International 4.0).

Abstract

Partial words are words that contain, in addition to letters, special symbols ◇ called holes. Two partial words a = a₀…aₙ and b = b₀…bₙ are compatible if, for all i, aᵢ = bᵢ or at least one of aᵢ, bᵢ is a hole. A partial word is unbordered if it does not have a proper nonempty prefix and a suffix that are compatible. Otherwise, the partial word is bordered.

A set R ⊆ {0, …, n} is called a complete sparse ruler of length n if, for all k ∈ {0, …, n}, there exists r, s ∈ R such that k = r − s. These are also known as restricted difference bases.

From the definitions it follows that the more holes a partial word has, the more likely it is to be bordered. By introducing a connection between unbordered partial words and sparse rulers, we improve the bounds on the maximum number of holes an unbordered partial word can have over alphabets of sizes 4 or greater. We also provide a counterexample for a previously reported theorem, depending on the reported values of the minimal number of marks in a length-135 ruler. We have not verified this value.

We then study a two-dimensional generalization of these results. We adapt methods from the one-dimensional case to solve the correct asymptotic for the number of holes that an unbordered two-dimensional binary partial word can have.
Mathematics Subject Classifications: 68R15](../../assets/unbordered-partial-words-sparse-rulers/abstract.png)
*Title and abstract of A Connection Between Unbordered Partial Words and Sparse Rulers, by Aleksi Saarela and Aleksi Vanhatalo (2026).

A Connection Between Unbordered Partial Words
and Sparse Rulers
Aleksi Saarela
Aleksi Vanhatalo
Submitted: Jan 24, 2025; Accepted: Jan 19, 2026; Published: Feb 27, 2026
© The authors. Released under the CC BY license (International 4.0).

Abstract

Partial words are words that contain, in addition to letters, special symbols ◇ called holes. Two partial words a = a₀…aₙ and b = b₀…bₙ are compatible if, for all i, aᵢ = bᵢ or at least one of aᵢ, bᵢ is a hole. A partial word is unbordered if it does not have a proper nonempty prefix and a suffix that are compatible. Otherwise, the partial word is bordered.

A set R ⊆ {0, …, n} is called a complete sparse ruler of length n if, for all k ∈ {0, …, n}, there exists r, s ∈ R such that k = r − s. These are also known as restricted difference bases.

From the definitions it follows that the more holes a partial word has, the more likely it is to be bordered. By introducing a connection between unbordered partial words and sparse rulers, we improve the bounds on the maximum number of holes an unbordered partial word can have over alphabets of sizes 4 or greater. We also provide a counterexample for a previously reported theorem, depending on the reported values of the minimal number of marks in a length-135 ruler. We have not verified this value.

We then study a two-dimensional generalization of these results. We adapt methods from the one-dimensional case to solve the correct asymptotic for the number of holes that an unbordered two-dimensional binary partial word can have.
Mathematics Subject Classifications: 68R15*

📄 Saarela & Vanhatalo (2026) A Connection Between Unbordered Partial Words and Sparse Rulers https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i1p40

^ holes and rulers

A partial word has letters and holes ◇, which mean "don't know". Two are compatible if they agree wherever both have letters. A border is a proper prefix compatible with the suffix of the same length. Holes make borders easy, so how many can an unbordered word hold?

A complete sparse ruler of length n is a set of marks in {0, …, n}, including both ends, whose differences give every distance from 0 to n. {0, 1, 4, 6} measures 1 through 6 with four marks. M₁(n) is the fewest marks possible.

^ the correspondence

Theorem 12: in an unbordered partial word of length n, the letter positions form a complete ruler of length n − 1. A border of length ℓ can only be blocked by two clashing letters at distance n − ℓ. Conversely, distinct letters on any such ruler's marks block every border.

![The partial word w = ab◇◇c◇d of length 7, letters at positions 0, 1, 4 and 6, the ruler {0, 1, 4, 6}, which measures every distance 1 to 6. Below, for each border length ℓ = 1 to 6, the prefix and suffix of length ℓ side by side with the clashing pair outlined: ℓ = 1, positions 0 and 6 hold a ≠ d (distance 6); ℓ = 2, positions 1 and 6, b ≠ d (distance 5); ℓ = 3, positions 0 and 4, a ≠ c (4); ℓ = 4, positions 1 and 4, b ≠ c (3); ℓ = 5, positions 4 and 6, c ≠ d (2); ℓ = 6, positions 0 and 1, a ≠ b (1). Each clash is a pair of marks at distance 7 − ℓ.](../../assets/unbordered-partial-words-sparse-rulers/fig_01.png)
*The partial word w = ab◇◇c◇d of length 7, letters at positions 0, 1, 4 and 6, the ruler {0, 1, 4, 6}, which measures every distance 1 to 6. Below, for each border length ℓ = 1 to 6, the prefix and suffix of length ℓ side by side with the clashing pair outlined: ℓ = 1, positions 0 and 6 hold a ≠ d (distance 6); ℓ = 2, positions 1 and 6, b ≠ d (distance 5); ℓ = 3, positions 0 and 4, a ≠ c (4); ℓ = 4, positions 1 and 4, b ≠ c (3); ℓ = 5, positions 4 and 6, c ≠ d (2); ℓ = 6, positions 0 and 1, a ≠ b (1). Each clash is a pair of marks at distance 7 − ℓ.*

So with enough letters the most holes is exactly n − M₁(n − 1), and word questions become ruler questions. Lower bounds on marks, going back to Rédei–Rényi and Leech, give at most n − √(2.43(n − 1)) holes, whatever the alphabet.

^ few letters

Good rulers are Wichmann's: gaps 1 r times, r + 1, 2r + 1 r times, 4r + 3 s times, 2r + 2 r + 1 times, 1 r times. That spans 4r(r + s + 2) + 3s + 3 with 4r + s + 3 marks, so M₁(n) ≤ √(3n) + 4. w(1, 2) has marks 0, 1, 3, 6, 13, 20, 24, 28, 29.

![The Wichmann ruler w(1, 2) drawn on a line from 0 to 29: gaps 1, 2, 3, 7, 7, 4, 4, 1 between marks 0, 1, 3, 6, 13, 20, 24, 28, 29. Beneath it, the partial word of length 30 with distinct letters a to i on the marks and holes elsewhere. A note says the ruler is complete for length 29 with 9 marks, which is optimal, and the word is unbordered with 21 holes; both were checked.](../../assets/unbordered-partial-words-sparse-rulers/fig_02.png)
*The Wichmann ruler w(1, 2) drawn on a line from 0 to 29: gaps 1, 2, 3, 7, 7, 4, 4, 1 between marks 0, 1, 3, 6, 13, 20, 24, 28, 29. Beneath it, the partial word of length 30 with distinct letters a to i on the marks and holes elsewhere. A note says the ruler is complete for length 29 with 9 marks, which is optimal, and the word is unbordered with 21 holes; both were checked.*

That needs a fresh letter per mark, about √(3n) of them. The authors recolour Wichmann words with just four letters, giving each region of the ruler its own small alphabet and checking the cross-region distances by hand: at least n − √(3n − 3) − 4 holes on four letters.

Exhaustive search here: four letters reach n − M₁(n − 1) at every length up to 17, three letters fall short at lengths 7, 10, 14 and 18, two letters well before. The authors conjecture that four letters always suffice.

![Left, the most holes in an unbordered partial word of length n: the curve n − M₁(n − 1) for an unlimited alphabet up to n = 45, exhaustive search values for 2, 3 and 4 letters, and the upper bound n − √(2.43(n − 1)). The 4-letter values equal n − M₁(n − 1) for every n up to 17; the 3-letter values fall short at n = 7, 10, 14 and 18; the 2-letter values fall further short. Right, the fewest marks M₁(n) of a complete ruler of length n, computed for n up to 45, between the curves √(2.43 n) and √(3 n), with Wichmann rulers marked at lengths 15, 22, 29, 36, 43 (7 to 11 marks, all optimal) and 35 (11 marks, one more than optimal).](../../assets/unbordered-partial-words-sparse-rulers/fig_03.png)
*Left, the most holes in an unbordered partial word of length n: the curve n − M₁(n − 1) for an unlimited alphabet up to n = 45, exhaustive search values for 2, 3 and 4 letters, and the upper bound n − √(2.43(n − 1)). The 4-letter values equal n − M₁(n − 1) for every n up to 17; the 3-letter values fall short at n = 7, 10, 14 and 18; the 2-letter values fall further short. Right, the fewest marks M₁(n) of a complete ruler of length n, computed for n up to 45, between the curves √(2.43 n) and √(3 n), with Wichmann rulers marked at lengths 15, 22, 29, 36, 43 (7 to 11 marks, all optimal) and 35 (11 marks, one more than optimal).*

^ a non-monotone ruler

M₁ is not monotone: the reported values M₁(135) = 21 and M₁(138) = 20 mean the hole count rises by 4 from length 136 to 139, so some single step gains 2. That contradicts an earlier published theorem, if the reported M₁(135), which the authors did not verify, is right.

^ two dimensions

In two dimensions, the most holes in a binary unbordered m × n partial word is mn − 2√2·√(mn) + O(√m + √n). The lower bound comes from two-dimensional rulers; the upper from Turán's theorem, since the letters' clash graph can have no clique larger than the alphabet.

Open: whether three letters never gain more than one hole per step, whether four letters always match the unlimited case, and when M₁(n + 1) < M₁(n) happens at all. The 2D words may also give better cross-bifix-free codes.
