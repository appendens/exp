---
title: "Monotone Enumeration of Minimal Unique Substrings in Compressed Space"
authors:
  - Tomohiro I
  - Dominik Köppl
year: 2026
url: https://arxiv.org/abs/2612.07135v1
posted: 2026-12-08 23:42
tw: https://x.com/appendens/status/2130425221731557788
bsky: https://bsky.app/profile/permutans.bsky.social/post/3n46ukes6ws2z
---

![Title and abstract of Monotone Enumeration of Minimal Unique Substrings in Compressed Space, by Tomohiro I and Dominik Köppl (2026).

Monotone Enumeration of Minimal Unique Substrings in
Compressed Space
Tomohiro I
Dominik Köppl

Abstract

We study the computation of minimal unique substrings (MUSs) of a text, where a MUS occurs exactly once in the text while all its proper substrings repeat. To this end, we introduce a generic framework, called staircase framework, that performs a sweep-line over the text. We express the staircase framework in terms of the run-length compressed Burrows–Wheeler transform (RLBWT) with r characters runs, a uniqueness oracle using query time t_U and space s_U, and the δ-index, which allows us to obtain various time-space tradeoffs, namely O(r log⁴ n) time and O(r) space, O((k + 1) t_U log n) time and O(s_U) space, or O((k + 1) log^(4+ε) n) time in δ-optimal space, where k is the number of MUSs. As an application, we compute net occurrences from the MUS stream with constant additional work per output. As a side product, we show how to augment the RLBWT with suffix array and LCP samples at the run boundaries in O(r log⁴ n) time.](../../assets/mus-staircase/abstract.png)
*Title and abstract of Monotone Enumeration of Minimal Unique Substrings in Compressed Space, by Tomohiro I and Dominik Köppl (2026).

Monotone Enumeration of Minimal Unique Substrings in
Compressed Space
Tomohiro I
Dominik Köppl

Abstract

We study the computation of minimal unique substrings (MUSs) of a text, where a MUS occurs exactly once in the text while all its proper substrings repeat. To this end, we introduce a generic framework, called staircase framework, that performs a sweep-line over the text. We express the staircase framework in terms of the run-length compressed Burrows–Wheeler transform (RLBWT) with r characters runs, a uniqueness oracle using query time t_U and space s_U, and the δ-index, which allows us to obtain various time-space tradeoffs, namely O(r log⁴ n) time and O(r) space, O((k + 1) t_U log n) time and O(s_U) space, or O((k + 1) log^(4+ε) n) time in δ-optimal space, where k is the number of MUSs. As an application, we compute net occurrences from the MUS stream with constant additional work per output. As a side product, we show how to augment the RLBWT with suffix array and LCP samples at the run boundaries in O(r log⁴ n) time.*

📄 Tomohiro I & Dominik Köppl (2026) Monotone Enumeration of Minimal Unique Substrings in Compressed Space https://arxiv.org/abs/2612.07135v1

^ the staircase

Uniqueness is preserved under extension: once a substring occurs only once, so does any substring containing it. Plotting this property for mississippi$ produces a monotone staircase whose outer corners are minimal unique substrings (MUSs) and inner corners are net occurrences.

![A triangular matrix of all substrings of T = mississippi$, indexed by starting position i (columns) and ending position j (rows). A red monotone staircase separates unique substrings from repeating ones. Its outer corners identify the minimal unique substrings m, sis, ip, pp, pi and $. Its inner corners identify five net occurrences: two occurrences of issi, two of p and one of i. These are repeating fragments whose immediate left and right extensions are unique.](../../assets/mus-staircase/fig_01.png)
*A triangular matrix of all substrings of T = mississippi$, indexed by starting position i (columns) and ending position j (rows). A red monotone staircase separates unique substrings from repeating ones. Its outer corners identify the minimal unique substrings m, sis, ip, pp, pi and $. Its inner corners identify five net occurrences: two occurrences of issi, two of p and one of i. These are repeating fragments whose immediate left and right extensions are unique.*

The staircase admits a monotone sweep: R(i) finds the earliest unique endpoint, L(R(i)) trims the fragment to a MUS starting at s, and enumeration resumes at s+1. Exploiting the piecewise constancy of R(i) reduces the sweep to O(r) samples, where r counts BWT runs.

![Stepwise enumeration of minimal unique substrings in mississippi$. The function R(i) finds the shortest unique substring starting at i, and L(R(i)) removes its hatched prefix to obtain a minimal unique substring, highlighted in blue. Red arrows advance the next starting position to s + 1. The successive starting positions 1, 2, 5, 9 and 10 yield m, sis, ip, pp and pi. The diagram stops at position 11, treating the terminal sentinel as absent from the enumeration.](../../assets/mus-staircase/fig_02.png)
*Stepwise enumeration of minimal unique substrings in mississippi$. The function R(i) finds the shortest unique substring starting at i, and L(R(i)) removes its hatched prefix to obtain a minimal unique substring, highlighted in blue. Red arrows advance the next starting position to s + 1. The successive starting positions 1, 2, 5, 9 and 10 yield m, sis, ip, pp and pi. The diagram stops at position 11, treating the terminal sentinel as absent from the enumeration.*

^ an interval exchange

The challenge is obtaining those samples from the run-length BWT alone. Its FL permutation is an interval exchange with r pieces, each mapping onto a BWT run. Distances along its single cycle from the sentinel give suffix-array values, linking compression to orbit queries.

![The inverse LF permutation (FL) for T = xyxxyxyx$ represented as an interval exchange. The upper bar partitions the first column F into four pieces labelled $, x₁, x₂ and y, of lengths 1, 1, 4 and 3. Coloured bands connect these pieces to their images, the four BWT runs. Starting at row 1, FL visits rows 1, 5, 8, 3, 6, 9, 4, 7 and 2. The traversal offsets give the corresponding suffix-array values, with offset zero representing the terminal suffix.](../../assets/mus-staircase/fig_03.png)
*The inverse LF permutation (FL) for T = xyxxyxyx$ represented as an interval exchange. The upper bar partitions the first column F into four pieces labelled $, x₁, x₂ and y, of lengths 1, 1, 4 and 3. Coloured bands connect these pieces to their images, the four BWT runs. Starting at row 1, FL visits rows 1, 5, 8, 3, 6, 9, 4, 7 and 2. The traversal offsets give the corresponding suffix-array values, with offset zero representing the terminal suffix.*

Rauzy induction contracts the permutation by comparing the rightmost domain and image intervals and removing as many points as the shorter contains. The first-return map bypasses those points, while concatenated return words retain the original traversal information.

![Three before-and-after diagrams of Rauzy induction, with α the rightmost domain piece and β the rightmost image piece. Hatched regions mark the final min(|α|, |β|) positions removed. When α is longer, β moves after α in the bottom order. When β is longer, its final |α| points form a new α piece after β in the top order. When their lengths are equal, α disappears and β inherits its image position. Each case concatenates the relevant return words to preserve the original permutation trajectories.](../../assets/mus-staircase/fig_04.png)
*Three before-and-after diagrams of Rauzy induction, with α the rightmost domain piece and β the rightmost image piece. Hatched regions mark the final min(|α|, |β|) positions removed. When α is longer, β moves after α in the bottom order. When β is longer, its final |α| points form a new α piece after β in the top order. When their lengths are equal, α disappears and β inherits its image position. Each case concatenates the relevant return words to preserve the original permutation trajectories.*

Applied to FL, Rauzy induction reduces the nine-position permutation to a singleton whose return word encodes the entire original cycle. The offsets of $ and x₁ recover selected suffix-array values; the next challenge is to extract such offsets without expanding the word.

![Successive interval exchanges and their return words illustrate Rauzy induction on the FL permutation of xyxxyxyx$. The domain contracts through sizes 9, 6, 5, 4, 3, 2 and 1. Each step removes a hatched region and updates a return word. At the final singleton, the word $ x₂ y x₂ x₂ y x₂ y x₁ represents the complete original permutation cycle. The singleton labels $ and x₁ appear at offsets 0 and 8, corresponding to suffix-array values 9 and 8 for rows 1 and 2.](../../assets/mus-staircase/fig_05.png)
*Successive interval exchanges and their return words illustrate Rauzy induction on the FL permutation of xyxxyxyx$. The domain contracts through sizes 9, 6, 5, 4, 3, 2 and 1. Each step removes a hatched region and updates a return word. At the final singleton, the word $ x₂ y x₂ x₂ y x₂ y x₁ represents the complete original permutation cycle. The singleton labels $ and x₁ appear at offsets 0 and 8, corresponding to suffix-array values 9 and 8 for rows 1 and 2.*

^ counting, not spelling

Rather than retain return words, the authors track their lengths and counts of visits to a subset Y. A tree of weighted offsets preserves the locations of marked points as intervals disappear, allowing orbit distances and visit counts to be recovered from a chosen origin.

![A worked example of weighted Rauzy induction on an eleven-position interval exchange, with marked points p₁ = 1, p₂ = 5 and origin p₀ = 6. The dotted interval ψ represents subset Y. A table records successive induction steps, weights counting traversal length and visits to Y, and mark-tree updates. The final tree gives cumulative weights (0,0), (8,3) and (9,3) for the three marked points. Relative to p₀, these become (2,0), (10,3) and (0,0). An explicit permutation cycle independently verifies the offsets and visit counts.](../../assets/mus-staircase/fig_06.png)
*A worked example of weighted Rauzy induction on an eleven-position interval exchange, with marked points p₁ = 1, p₂ = 5 and origin p₀ = 6. The dotted interval ψ represents subset Y. A table records successive induction steps, weights counting traversal length and visits to Y, and mark-tree updates. The final tree gives cumulative weights (0,0), (8,3) and (9,3) for the three marked points. Relative to p₀, these become (2,0), (10,3) and (0,0). An explicit permutation cycle independently verifies the offsets and visit counts.*

Strict Rauzy steps accumulate weights and prefix offsets; ties merge the trees of marked points. The eleven-position example contracts to a singleton encoding the entire cycle, yet the algorithm retains only aggregate statistics and the tree, never the expanded return word.

![A complete trace of the weighted induction from Figure 6. Each row shows the current interval exchange, its images, the hatched positions being removed, the winning or disappearing interval, the modified return word and weight, and any new mark-tree nodes. The domain contracts from eleven positions to one. The final return word represents the entire original cycle, with weight (11,3), indicating eleven traversal steps and three visits to Y. The return words are shown for verification; the algorithm stores only weights, accumulated prefix weights and mark trees.](../../assets/mus-staircase/fig_07.png)
*A complete trace of the weighted induction from Figure 6. Each row shows the current interval exchange, its images, the hatched positions being removed, the winning or disappearing interval, the modified return word and weight, and any new mark-tree nodes. The domain contracts from eleven positions to one. The final return word represents the entire original cycle, with weight (11,3), indicating eleven traversal steps and three visits to Y. The return words are shown for verification; the algorithm stores only weights, accumulated prefix weights and mark trees.*

The same counting machinery turns LCP recovery into a prefix-equivalence problem. Thresholding the piecewise-decreasing PLCP array identifies starts of prefix classes in suffix order. Counting them along the Φ⁻¹ cycle yields class identifiers for testing prefix equality.

![Two tables show xyxxyxyx$ in text order and lexicographic suffix order. The PLCP values in text order are 3, 2, 1, 3, 2, 1, 0, 0, 0. Violet cutoffs identify positions where PLCP is below the threshold ℓ = 2. In suffix order, these positions begin new length-2 prefix classes. Counting class boundaries along the Φ⁻¹ cycle gives class identifiers 1, 2, 3, 4, 4, 4, 5, 5, 5. Highlighted positions 3 and 8 have different identifiers, establishing PLCP[1] < 4; its actual value is 3.](../../assets/mus-staircase/fig_08.png)
*Two tables show xyxxyxyx$ in text order and lexicographic suffix order. The PLCP values in text order are 3, 2, 1, 3, 2, 1, 0, 0, 0. Violet cutoffs identify positions where PLCP is below the threshold ℓ = 2. In suffix order, these positions begin new length-2 prefix classes. Counting class boundaries along the Φ⁻¹ cycle gives class identifiers 1, 2, 3, 4, 4, 4, 5, 5, 5. Highlighted positions 3 and 8 have different identifiers, establishing PLCP[1] < 4; its actual value is 3.*

^ the result

Consecutive Rauzy steps with the same winner form a phase: quotient and remainder replace repeated rotations. Combined with run-boundary sampling and the staircase sweep, this yields MUS enumeration from the run-length BWT in O(r log^4 n) time and O(r) space.

![Seven panels illustrate an accelerated Rauzy phase on a nineteen-position interval exchange. The winning interval γ repeatedly defeats intervals ζ₁ and ζ₂, which rotate in the bottom order. Five elementary steps reduce the domain size from 19 to 7 and the width of γ from 13 to 1. The final panel represents the same phase through the division 12 = 2 × 5 + 2: two complete rotations of the losing intervals followed by one additional step. The return word of γ is appended twice to that of ζ₁ and three times to that of ζ₂.](../../assets/mus-staircase/fig_09.png)
*Seven panels illustrate an accelerated Rauzy phase on a nineteen-position interval exchange. The winning interval γ repeatedly defeats intervals ζ₁ and ζ₂, which rotate in the bottom order. Five elementary steps reduce the domain size from 19 to 7 and the width of γ from 13 to 1. The final panel represents the same phase through the division 12 = 2 × 5 + 2: two complete rotations of the losing intervals followed by one additional step. The return word of γ is appended twice to that of ζ₁ and three times to that of ζ₂.*

The argument returns to the staircase: consecutive MUSs sis and ip delimit issi, a repeating fragment made unique by either one-character extension. Thus the inner corners (net occurrences) follow directly from the outer corners, with constant additional work per output.

![An alignment of substrings of mississippi$ demonstrates the relationship between consecutive minimal unique substrings and net occurrences. The MUSs sis at positions 4–6 and ip at positions 8–9 are highlighted in blue. Between their outer endpoints lies the net occurrence issi at positions 5–8, highlighted in orange. It also occurs at positions 2–5, but its left extension sissi contains the first MUS and its right extension issip contains the second. Both extensions are therefore unique, although issi itself repeats.](../../assets/mus-staircase/fig_10.png)
*An alignment of substrings of mississippi$ demonstrates the relationship between consecutive minimal unique substrings and net occurrences. The MUSs sis at positions 4–6 and ip at positions 8–9 are highlighted in blue. Between their outer endpoints lies the net occurrence issi at positions 5–8, highlighted in orange. It also occurs at positions 2–5, but its left extension sissi contains the first MUS and its right extension issip contains the second. Both extensions are therefore unique, although issi itself repeats.*
