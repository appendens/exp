![Title and abstract of Perfect Decompositions for Small-Space Parameterized Pattern Matching, by Ayumi Shinohara and Ryo Yoshinaka (2026).

Perfect Decompositions for Small-Space Parameterized Pattern
Matching

Ayumi Shinohara  Ryo Yoshinaka

Graduate School of Information Sciences, Tohoku University
Sendai, Japan

Abstract
Parameterized matching asks whether two strings are equal under a bijective renaming
of parameter symbols, with constant symbols fixed. We give a deterministic algorithm that
reports all parameterized occurrences of a length-m pattern in a length-n text in O(πn + m)
time and O(1 + |Π|) extra words after one-time initialization of parameter-indexed arrays.
Here Π is the parameter alphabet, and π is the maximum of one and the number of distinct
parameters in the pattern. The inputs are read-only and the output is streamed. This
removes the additive O(log m) workspace of the prefix-period method of Ideguchi et al.
(SPIRE 2023) while retaining its time bounds.
Our algorithm rests on a parameterized analogue of the Galil–Seiferas perfect decompo-
sition, constructible in O(m) time in the same workspace. The proof uses a next-distance
encoding of periodic bi-infinite completions to transfer classical periodicity and deletion
arguments to parameterized strings.](../../assets/parameterized-perfect-decomposition/abstract.png)
*Title and abstract of Perfect Decompositions for Small-Space Parameterized Pattern Matching, by Ayumi Shinohara and Ryo Yoshinaka (2026).

Perfect Decompositions for Small-Space Parameterized Pattern
Matching

Ayumi Shinohara  Ryo Yoshinaka

Graduate School of Information Sciences, Tohoku University
Sendai, Japan

Abstract
Parameterized matching asks whether two strings are equal under a bijective renaming
of parameter symbols, with constant symbols fixed. We give a deterministic algorithm that
reports all parameterized occurrences of a length-m pattern in a length-n text in O(πn + m)
time and O(1 + |Π|) extra words after one-time initialization of parameter-indexed arrays.
Here Π is the parameter alphabet, and π is the maximum of one and the number of distinct
parameters in the pattern. The inputs are read-only and the output is streamed. This
removes the additive O(log m) workspace of the prefix-period method of Ideguchi et al.
(SPIRE 2023) while retaining its time bounds.
Our algorithm rests on a parameterized analogue of the Galil–Seiferas perfect decompo-
sition, constructible in O(m) time in the same workspace. The proof uses a next-distance
encoding of periodic bi-infinite completions to transfer classical periodicity and deletion
arguments to parameterized strings.*

📄 Shinohara & Yoshinaka (2026) Perfect Decompositions for Small-Space Parameterized Pattern Matching https://arxiv.org/abs/2612.15136

^ matching up to renaming

Code can do the same thing under different variable names. Baker's parameterized matching makes that exact: parameters may be renamed by a bijection, constants must agree. AaBBaA matches CaDDaC under A ↦ C, B ↦ D, but AaB cannot match CaC: two parameters would share an image.

Shinohara and Yoshinaka report every such occurrence of a length-\(m\) pattern in a length-\(n\) text in \(O(\pi n + m)\) time and \(O(1 + |\Pi|)\) extra words, after one-time initialisation of arrays indexed by parameters: \(\pi\) counts the pattern's parameters (at least 1), \(\Pi\) is the parameter alphabet.

That removes the \(O(\log m)\) list of prefix periods that Ideguchi et al. kept in 2023, as Galil and Seiferas once went from a logarithmic list of periods to constant space for ordinary strings.

^ periods up to renaming

A shift \(p\) is a period of \(w\) when \(w\) less its last \(p\) letters p-matches \(w\) less its first \(p\). The witness may move every parameter, so blocks agree only up to a permutation: \((\mathtt{AaBBaA})^3\mathtt{AaB}\) has period 3, its blocks alternating under A ↔ B.

![Left: Baker's previous-distance encoding. The strings x = AaBBaA and y = CaDDaC, parameters coloured and constants plain, both encode as 0 a 0 1 a 5, each parameter replaced by the distance back to its previous occurrence or 0 at its first; so they match under A ↦ C, B ↦ D. AaB and CaC encode as 0 a 0 and 0 a 2, and do not match, since two parameters cannot share an image.

Right: w = (AaBBaA)³AaB above a copy of itself shifted three places. On the overlap each letter above is the image of the one below under A ↔ B with a fixed; periods 1 and 2 fail, because A meets a and a meets B, so period(w) = 3. With two parameters k = π + 5 = 7, and |w| = 21 = 7·3, so 3 is a 7-HRP period.

Below: parameters may be renamed by any bijection and constants must agree; a shift by p is a period when the overlapping copies match, and the witness may move every parameter, so consecutive blocks agree only up to a permutation. A k-HRP period is a p that is the minimum period of the prefix of length kp, a word with at most one is k-simple, and the paper takes k = π + 5.](../../assets/parameterized-perfect-decomposition/fig_01.png)
*Left: Baker's previous-distance encoding. The strings x = AaBBaA and y = CaDDaC, parameters coloured and constants plain, both encode as 0 a 0 1 a 5, each parameter replaced by the distance back to its previous occurrence or 0 at its first; so they match under A ↦ C, B ↦ D. AaB and CaC encode as 0 a 0 and 0 a 2, and do not match, since two parameters cannot share an image.

Right: w = (AaBBaA)³AaB above a copy of itself shifted three places. On the overlap each letter above is the image of the one below under A ↔ B with a fixed; periods 1 and 2 fail, because A meets a and a meets B, so period(w) = 3. With two parameters k = π + 5 = 7, and |w| = 21 = 7·3, so 3 is a 7-HRP period.

Below: parameters may be renamed by any bijection and constants must agree; a shift by p is a period when the overlapping copies match, and the witness may move every parameter, so consecutive blocks agree only up to a permutation. A k-HRP period is a p that is the minimum period of the prefix of length kp, a word with at most one is k-simple, and the paper takes k = π + 5.*

A k-HRP period, for highly repeating prefix, is a \(p\) that is the minimum period of the prefix of length \(kp\). With \(k = \pi + 5\), any two of them are more than a factor four apart, and a word with at most one is \(k\)-simple.

^ splitting the pattern

A matcher with one stored period fails on \((\mathtt{A}^6\mathtt{b})^6\): period 1 governs prefixes up to length 6, period 7 the whole. So the pattern is split \(P = uv\), with \(v\) \(k\)-simple, \(|u| < \tfrac43\,\mathrm{period}(v)\), and every parameter of \(P\) occurring in \(v\).

![The pattern P = (AAAAAAb)⁶, with one parameter, so k = 6, drawn as 42 cells with positions 0, 7, …, 42 marked and the first b outlined in red. A blue arrow spans the first six letters: period 1, reach 6. A green arrow spans all of P: period 7, reach 42.

Below, the split P = uv with u = A, shaded, and v = A⁵b(A⁶b)⁵, separated by a red bar. Deleting one symbol keeps period 7 but 6·7 = 42 is more than |v| = 41, so v has no 6-HRP period, and |u| = 1 is less than 4/3·7.

Footer: a scan storing one period cannot serve P itself, since period 1 governs prefixes up to length 6 and period 7 the rest; the decomposition removes the conflict before the text is read. With one more block, P = (AAAAAAb)⁷, the same deletion leaves v with the single 6-HRP period 7 and reach 48. The decomposition guarantees that v has at most one k-HRP period, that |u| is less than 4/3·period(v), and that v contains every parameter of P.](../../assets/parameterized-perfect-decomposition/fig_02.png)
*The pattern P = (AAAAAAb)⁶, with one parameter, so k = 6, drawn as 42 cells with positions 0, 7, …, 42 marked and the first b outlined in red. A blue arrow spans the first six letters: period 1, reach 6. A green arrow spans all of P: period 7, reach 42.

Below, the split P = uv with u = A, shaded, and v = A⁵b(A⁶b)⁵, separated by a red bar. Deleting one symbol keeps period 7 but 6·7 = 42 is more than |v| = 41, so v has no 6-HRP period, and |u| = 1 is less than 4/3·7.

Footer: a scan storing one period cannot serve P itself, since period 1 governs prefixes up to length 6 and period 7 the rest; the decomposition removes the conflict before the text is read. With one more block, P = (AAAAAAb)⁷, the same deletion leaves v with the single 6-HRP period 7 and reach 48. The decomposition guarantees that v has at most one k-HRP period, that |u| is less than 4/3·period(v), and that v contains every parameter of P.*

The scan matches \(v\) by a constant-time test per symbol, shifting by the stored period inside its reach and restarting \(l/k + 1\) ahead otherwise: \(O(kn) = O(\pi n)\) tests. Occurrences of \(v\) lie \(\mathrm{period}(v)\) apart, which pays for checking \(u\), and \(v\)'s match fixes the renaming \(u\) must use.

![Left: the suffix scan for P = AAAAAAb on T = CCCCCCCCb, where v = P, p₁ = 1 and the reach is R = 6, drawn as T above three windows. At a = 0 six A's match C's and b meets C: since kp₁ ≤ 6 ≤ R, shift by 1 and keep 5. At a = 1 the kept five A's are grey, one more A matches and b meets C at position 7: shift by 1, keep 5. At a = 2 one more A matches and b matches b, so 2 is reported; then l = 7 exceeds R, and the scan restarts ⌊7/6⌋ + 1 = 2 ahead. It stops at a = 4 after 11 extension tests, and no text position is read more than twice.

Right: patterns P = A₁⋯A_π b against texts T = (C₀C₁⋯C_π)ʳ, in which P never occurs: the measured extension tests per start position are 2, 3, 4, 5, 6, 7 for π = 1 to 6, on the line π + 1, so the factor π in O(πn + m) is attained.

Below: the test is constant-time per symbol, since a constant must agree, a parameter seen before must meet the same text symbol, and a new one must meet a parameter not yet in the window. Checked against brute force on 9,000 random patterns and texts: every occurrence found, none extra, and never more than 0.56·((k + 1)n + |v|) tests.](../../assets/parameterized-perfect-decomposition/fig_03.png)
*Left: the suffix scan for P = AAAAAAb on T = CCCCCCCCb, where v = P, p₁ = 1 and the reach is R = 6, drawn as T above three windows. At a = 0 six A's match C's and b meets C: since kp₁ ≤ 6 ≤ R, shift by 1 and keep 5. At a = 1 the kept five A's are grey, one more A matches and b meets C at position 7: shift by 1, keep 5. At a = 2 one more A matches and b matches b, so 2 is reported; then l = 7 exceeds R, and the scan restarts ⌊7/6⌋ + 1 = 2 ahead. It stops at a = 4 after 11 extension tests, and no text position is read more than twice.

Right: patterns \(P = A_1\cdots A_\pi b\) against texts \(T = (C_0C_1\cdots C_\pi)^r\), in which P never occurs: the measured extension tests per start position are 2, 3, 4, 5, 6, 7 for π = 1 to 6, on the line π + 1, so the factor \(\pi\) in \(O(\pi n + m)\) is attained.

Below: the test is constant-time per symbol, since a constant must agree, a parameter seen before must meet the same text symbol, and a new one must meet a parameter not yet in the window. Checked against brute force on 9,000 random patterns and texts: every occurrence found, none extra, and never more than 0.56·((k + 1)n + |v|) tests.*

^ a code that forgets names

The split is found as Galil and Seiferas found theirs, by deleting short prefixes until one HRP period remains. Their argument uses the literal repetition of a primitive word, while here blocks repeat only up to renaming.

So a periodic p-string is extended to a bi-infinite word that keeps applying the witness, and each parameter is replaced by the distance to its next occurrence. The code is an ordinary word with the same minimum period, and the classical arguments run on it.

![The word X = AaBAC·BaCBA·CaACB, period 5 witnessed by the cycle A ↦ B ↦ C ↦ A, drawn over positions −5 to 19. Under X, its previous-distance code 0 a 0 3 0 3 a 3 3 6 3 a 3 3 6 has zeros, outlined in red, at the first occurrences, positions 0, 2 and 4; its next-distance code 3 a 3 6 3 3 a 3 6 3 3 a 0 0 0 has zeros at the last occurrences, 12, 13 and 14. Neither is 5-periodic.

Below, the completion W from −5 to 19, CaACB AaBAC BaCBA CaACB AaBAC, with X boxed in blue and green bars every five positions: the blocks f⁻¹(B), B, f(B), f²(B), f³(B) = B, continuing both ways by the same renaming. Its next-distance code is (3, a, 3, 6, 3) repeated.

Footer: replacing each parameter by the distance to its next occurrence forgets the names and keeps the pattern of repetition, so a period up to renaming becomes an ordinary period of the code, with the same minimum (checked on 3,000 random witnessed-periodic words). Classical arguments about deleting a period apply to the code, and the code of a long enough substring agrees with it except near its right end. The code appears only in the proofs.](../../assets/parameterized-perfect-decomposition/fig_04.png)
*The word X = AaBAC·BaCBA·CaACB, period 5 witnessed by the cycle A ↦ B ↦ C ↦ A, drawn over positions −5 to 19. Under X, its previous-distance code 0 a 0 3 0 3 a 3 3 6 3 a 3 3 6 has zeros, outlined in red, at the first occurrences, positions 0, 2 and 4; its next-distance code 3 a 3 6 3 3 a 3 6 3 3 a 0 0 0 has zeros at the last occurrences, 12, 13 and 14. Neither is 5-periodic.

Below, the completion W from −5 to 19, CaACB AaBAC BaCBA CaACB AaBAC, with X boxed in blue and green bars every five positions: the blocks f⁻¹(B), B, f(B), f²(B), f³(B) = B, continuing both ways by the same renaming. Its next-distance code is (3, a, 3, 6, 3) repeated.

Footer: replacing each parameter by the distance to its next occurrence forgets the names and keeps the pattern of repetition, so a period up to renaming becomes an ordinary period of the code, with the same minimum (checked on 3,000 random witnessed-periodic words). Classical arguments about deleting a period apply to the code, and the code of a long enough substring agrees with it except near its right end. The code appears only in the proofs.*

Finite codes fail because a first or last occurrence has no neighbour, and its 0 breaks the period. The completion has no ends, only the last \(\pi q\) codes of a substring depend on how it continues, and the bound on deletions holds whatever follows.

^ what is left

Open: whether the factor \(\pi\) can be lowered while storing one HRP period; the smallest threshold below \(\pi + 5\) that keeps the factor-four separation; and codes that do the same for order-preserving and Cartesian-tree matching.
