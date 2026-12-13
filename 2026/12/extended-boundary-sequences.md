---
title: "On Extended Boundary Sequences of Morphic and Sturmian Words"
authors:
  - Michel Rigo
  - Manon Stipulanti
  - Markus A. Whiteland
year: 2024
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v31i1p9
posted: 2026-12-12 20:47
tw:
bsky:
---

![Title and abstract of On extended boundary sequences of morphic and Sturmian words, by Michel Rigo, Manon Stipulanti and Markus A. Whiteland (2024).](../../assets/extended-boundary-sequences/abstract.png)
*Title and abstract of On extended boundary sequences of morphic and Sturmian words, by Michel Rigo, Manon Stipulanti and Markus A. Whiteland (2024).*

📄 Rigo et al. (2024) On Extended Boundary Sequences of Morphic and Sturmian Words https://www.combinatorics.org/ojs/index.php/eljc/article/view/v31i1p9

Slide two windows of length ℓ along an infinite word, n places apart, and record every pair (u, v) of contents that ever occurs. That set is the nth term of the ℓ-boundary sequence; ℓ = 1 is Chen and Wen's original. It keeps which pairs are possible, not where or how often.

The Fibonacci word 0100101001001… has no 11, so with ℓ = 1 only the pair (1, 1) can be missing. It takes two values: a when no two 1s lie exactly n apart, b when all four pairs occur. It runs a b b a b b b b a b b a …, with a at n = 1, 4, 9, 12, 17, 22, ….

![Top, the first 40 letters of the Fibonacci word 0100101001001010010100100101001001010010, indexed from 0, with two length-2 windows boxed seven places apart: u = 01 at positions 3–4 and v = 00 at positions 10–11. The caption says the boundary set at distance n holds all pairs (u, v) of length-ℓ factors with v starting n places after u, anywhere in the word; the letters in between are free, and only which pairs are possible is recorded, not where or how often. Bottom, the ℓ = 1 boundary sequence for n = 1 to 60: a, b, b, a, b, b, b, b, a, …, with a (red) at n = 1, 4, 9, 12, 17, 22, 25, 30, 33, 38, 43, 46, 51, 56, 59. Under each n ≥ 2 the window f[n−2]f[n−1] is printed, red where it is 00. A note says a = {(0,0), (0,1), (1,0)}, meaning no 1 sits n places after another 1, b is all four pairs, and for n ≥ 2 the term is a exactly when that window is 00: a sliding block code on the characteristic word, here f itself.](../../assets/extended-boundary-sequences/fig_01.png)
*Top, the first 40 letters of the Fibonacci word 0100101001001010010100100101001001010010, indexed from 0, with two length-2 windows boxed seven places apart: u = 01 at positions 3–4 and v = 00 at positions 10–11. The caption says the boundary set at distance n holds all pairs (u, v) of length-ℓ factors with v starting n places after u, anywhere in the word; the letters in between are free, and only which pairs are possible is recorded, not where or how often. Bottom, the ℓ = 1 boundary sequence for n = 1 to 60: a, b, b, a, b, b, b, b, a, …, with a (red) at n = 1, 4, 9, 12, 17, 22, 25, 30, 33, 38, 43, 46, 51, 56, 59. Under each n ≥ 2 the window f[n−2]f[n−1] is printed, red where it is 00. A note says a = {(0,0), (0,1), (1,0)}, meaning no 1 sits n places after another 1, b is all four pairs, and for n ≥ 2 the term is a exactly when that window is 00: a sliding block code on the characteristic word, here f itself.*

The main theorem: in an addable numeration system S, where an automaton can check that two representations sum to a third, if x is S-automatic then so is every ℓ-boundary sequence of x. Base k and Zeckendorf (Fibonacci) are addable; both sequences are then morphic.

Why addition: (u, v) lies in the nth set exactly when some i has u at position i and v at i + n. That is a first-order statement about x with +, and in an addable system those define automatic sequences, which is how Walnut computes them. A finite-kernel argument also works.

With ℓ = 2 the Fibonacci word has six boundary sets, five of size 6 and one of size 5 that occurs only at n = 2. The sequence a b c d e f b c d b c d e f … is the fixed point of a→bc, b→de, c→f, d→bc, e→d, f→bc, after two start markers; checked here up to n = 121.

![Six 3-by-3 grids, rows u and columns v among the length-2 factors 00, 01, 10 of the Fibonacci word (11 never occurs), shading the pairs in each boundary set: a has 5 pairs, (00,10), (01,00), (01,01), (10,01), (10,10); b, c, d, e and f have 6 pairs each, each missing a different three of the nine. Below, the ℓ = 2 boundary sequence for n = 2 to 121 as coloured cells: a b c d e f b c d b c d e f b c d e f b c d b c d e f …, with a only at n = 2. A note says the whole sequence is the fixed point of #→#$, $→a, a→bc, b→de, c→f, d→bc, e→d, f→bc with # and $ dropped: a morphic word, as for any Fibonacci-automatic input.](../../assets/extended-boundary-sequences/fig_02.png)
*Six 3-by-3 grids, rows u and columns v among the length-2 factors 00, 01, 10 of the Fibonacci word (11 never occurs), shading the pairs in each boundary set: a has 5 pairs, (00,10), (01,00), (01,01), (10,01), (10,10); b, c, d, e and f have 6 pairs each, each missing a different three of the nine. Below, the ℓ = 2 boundary sequence for n = 2 to 121 as coloured cells: a b c d e f b c d b c d e f b c d e f b c d b c d e f …, with a only at n = 2. A note says the whole sequence is the fixed point of #→#$, $→a, a→bc, b→de, c→f, d→bc, e→d, f→bc with # and $ dropped: a morphic word, as for any Fibonacci-automatic input.*

For Thue–Morse with ℓ = 2 there are seven sets, read off from n: one at even powers of 2 (4, 16, 64), one at odd powers from 8, one at every odd n ≥ 5, and all 16 pairs at the other even n from 10. A 2-uniform morphism generates it; checked to n = 141.

![Seven 4-by-4 grids, rows u and columns v among 00, 01, 10, 11, for the boundary sets of the Thue–Morse word with ℓ = 2: a and b have 10 pairs, c, d and f have 12, e has 14 and g has all 16. Below, the sequence for n = 2 to 141: a b c d e d f d g d g d g d c d g d …, alternating d at odd n with g at most even n. A note says c occurs at n = 4, 16, 64 (even powers of 2), f at 8, 32, 128 (odd powers of 2 above 2), d at every odd n ≥ 5 and g at the other even n from 10, and that the sequence is the fixed point of #→#$, $→ab, a→cd, b→ed, c→fd, d→gd, e→gd, f→cd, g→gd: 2-automatic.](../../assets/extended-boundary-sequences/fig_03.png)
*Seven 4-by-4 grids, rows u and columns v among 00, 01, 10, 11, for the boundary sets of the Thue–Morse word with ℓ = 2: a and b have 10 pairs, c, d and f have 12, e has 14 and g has all 16. Below, the sequence for n = 2 to 141: a b c d e d f d g d g d g d c d g d …, alternating d at odd n with g at most even n. A note says c occurs at n = 4, 16, 64 (even powers of 2), f at 8, 32, 128 (odd powers of 2 above 2), d at every odd n ≥ 5 and g at the other even n from 10, and that the sequence is the fixed point of #→#$, $→ab, a→cd, b→ed, c→fd, d→gd, e→gd, f→cd, g→gd: 2-automatic.*

Without addability, anything goes. Take the 0/1 indicator of a sparse set: its ℓ = 1 term is b exactly when n is a difference of two members. For squares that gives the period b a b b (n ≢ 2 mod 4); for triangular numbers, constant b; for pentagonal and beyond, aperiodic.

In suitable non-addable systems, squares, triangular numbers and their boundary sequences are all automatic. It can also fail: in base 1, 3, 7, 15, …, 2ʲ⁺¹ − 1, the indicator of those numbers is automatic, but its boundary sequence, b at the differences 2ᵐ⁺¹ − 2ʲ⁺¹, is not.

![Top, four ℓ = 1 boundary sequences for k = 1 to 64, each the 0/1 indicator of a sparse set, where b means all four pairs and a means k is not a difference of two members. Squares: period babb, b unless k ≡ 2 mod 4. Triangular numbers: constant b. Pentagonal numbers n(3n − 1)/2: baabbabaabbbbaabb…, aperiodic, as proved for all s-gonal numbers with s ≥ 3. The set 1, 3, 7, 15, … (2ʲ⁺¹ − 1): b exactly at differences 2ᵐ⁺¹ − 2ʲ⁺¹, namely 2, 4, 6, 8, 12, 14, 16, 24, 28, 30, …, not automatic for the base 1, 3, 7, 15, …. Bottom, a log-scale plot for the Sturmian word of slope π/10 of the frequency α − ‖nα‖ of the pair (1, 1) at distance n, for n up to 300 where positive. Most values lie between 0.01 and 0.3; n = 227 is circled at 6.0 × 10⁻⁶: possible, but about once per 166,000 letters. The title says the boundary set records possibility, not frequency.](../../assets/extended-boundary-sequences/fig_04.png)
*Top, four ℓ = 1 boundary sequences for k = 1 to 64, each the 0/1 indicator of a sparse set, where b means all four pairs and a means k is not a difference of two members. Squares: period babb, b unless k ≡ 2 mod 4. Triangular numbers: constant b. Pentagonal numbers n(3n − 1)/2: baabbabaabbbbaabb…, aperiodic, as proved for all s-gonal numbers with s ≥ 3. The set 1, 3, 7, 15, … (2ʲ⁺¹ − 1): b exactly at differences 2ᵐ⁺¹ − 2ʲ⁺¹, namely 2, 4, 6, 8, 12, 14, 16, 24, 28, 30, …, not automatic for the base 1, 3, 7, 15, …. Bottom, a log-scale plot for the Sturmian word of slope π/10 of the frequency α − ‖nα‖ of the pair (1, 1) at distance n, for n up to 300 where positive. Most values lie between 0.01 and 0.3; n = 227 is circled at 6.0 × 10⁻⁶: possible, but about once per 166,000 letters. The title says the boundary set records possibility, not frequency.*

By a pumping argument, their representations in that base form no regular language, though in base 2 they are just 1…10…0 and both words are 2-automatic. A second base, 1, 4, 15, 54, …, fails likewise: the addability hypothesis cannot simply be dropped.

Sturmian words code rotation by an irrational slope α. Their factors depend only on α, so every Sturmian word of slope α has the same boundary sequence. After the first term, it is a sliding block code of width 2ℓ applied to the characteristic word of slope α.

For ℓ = 1, n ≥ 2: the nth term lacks a pair just when letters n − 2 and n − 1 of the characteristic word are both the rarer letter. It held here for six slopes, three starting points each, all n below 500. It is also a morphic image of a characteristic word of shifted slope.

That shifted slope drops the leading partial quotients of α's continued fraction, so for quadratic irrationals, where the expansion is eventually periodic, the boundary sequence is morphic. The Fibonacci word, of slope 1/φ², is the simplest case.

Possible is not frequent. At slope π/10 the pair (1, 1) sits 227 apart with frequency α − ‖227α‖ ≈ 6.0 × 10⁻⁶, because 226α lies within 10⁻⁵ of 71 (the 355/113 approximation to π). In one such word it first appears at position 102,796, yet the boundary set has it from the start.
