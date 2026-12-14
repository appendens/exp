![Title and abstract of Shortest-Border Factorizations of Sturmian Words, by Daniel Gabrić, Narad Rampersad and Jeffrey Shallit (2026).

Shortest-Border Factorizations of Sturmian Words

Abstract
In the shortest-border factorization of a word, one computes its shortest border,
removes it from both ends, and iterates on the result. We study properties of the
shortest-border factorization of prefixes of Sturmian words. We consider the width of
such a factorization (i.e., the number of terms), the length of the longest term, and
the length of the shortest term. We also examine in more detail the shortest-border
factorization of prefixes of a specific Sturmian word, namely the famous Fibonacci word
f = 01001010 ⋯ .](../../assets/shortest-border-sturmian/abstract.png)
*Title and abstract of Shortest-Border Factorizations of Sturmian Words, by Daniel Gabrić, Narad Rampersad and Jeffrey Shallit (2026).

Shortest-Border Factorizations of Sturmian Words

Abstract
In the shortest-border factorization of a word, one computes its shortest border,
removes it from both ends, and iterates on the result. We study properties of the
shortest-border factorization of prefixes of Sturmian words. We consider the width of
such a factorization (i.e., the number of terms), the length of the longest term, and
the length of the shortest term. We also examine in more detail the shortest-border
factorization of prefixes of a specific Sturmian word, namely the famous Fibonacci word
f = 01001010 ⋯ .*

📄 Gabrić, Rampersad & Shallit (2026) Shortest-Border Factorizations of Sturmian Words https://arxiv.org/abs/2612.15745

^ peeling borders

A border of a word is a proper prefix that is also a suffix. The shortest-border factorization strips the shortest border from both ends and repeats; what is left unbordered is a single term. So 0100 = (0)(10)(0) and 01001 = (01)(0)(01). Its width is the number of terms.

For any words, \(\operatorname{width}(xyx) = 2\operatorname{width}(x) + \operatorname{width}(y)\). On Sturmian words the terms are rigid: an unbordered factor longer than one letter is \(0v1\) or \(1v0\) with \(v\) a palindrome, and in one word all such terms face the same way.

^ three numbers suffice

Theorem 6: a finite Sturmian word \(w\) of length \(N\) has \(\operatorname{width}(w) = N - |\Delta(w)|\), where \(\Delta(w)\) sums \(2i - (N + 1)\) over the positions \(i\) of its 1s. For the first 20 letters of the Fibonacci word, \(\Delta = 12\) and the width is 8.

![The first 20 letters of the Fibonacci word, 01001010010010100101, with positions 1 to 20 above, split into its shortest-border factorization (01)(001)(01)(001)(001)(01)(001)(01), mirrored terms in matching colours. Arcs above join each pair of borders removed: step 1 the border 01, step 2 001, step 3 01, step 4 001.

Below each 1 is its weight ω(i) = 2i − 21: −17, −11, −7, −1, +5, +9, +15 and +19, summing to Δ = 12. Below each term is the number of letters it loses by grouping, |u| − 1: 1, 2, 1, 2, 2, 1, 2, 1, also summing to 12. So width = 20 − |Δ| = 8, the eight terms.](../../assets/shortest-border-sturmian/fig_01.png)
*The first 20 letters of the Fibonacci word, 01001010010010100101, with positions 1 to 20 above, split into its shortest-border factorization (01)(001)(01)(001)(001)(01)(001)(01), mirrored terms in matching colours. Arcs above join each pair of borders removed: step 1 the border 01, step 2 001, step 3 01, step 4 001.

Below each 1 is its weight \(\omega(i) = 2i - 21\): −17, −11, −7, −1, +5, +9, +15 and +19, summing to \(\Delta = 12\). Below each term is the number of letters it loses by grouping, |u| − 1: 1, 2, 1, 2, 2, 1, 2, 1, also summing to 12. So \(\operatorname{width} = 20 - |\Delta| = 8\), the eight terms.*

Why: in a term \(0v1\) the palindrome's 1s cancel in pairs, leaving \(\Delta = |u| - 1\), the letters it loses to grouping. Since \(\Delta(xyx) = 2\Delta(x) + \Delta(y)\) and all terms face one way, these add up, and \(|\Delta|\) counts every letter lost.

Balance is essential: 1100 is unbordered, width 1, yet \(N - |\Delta| = 0\). \(\Delta\) also counts scattered 01s minus 10s, zero on a balanced word exactly when it is a palindrome, and it splits over a product: \(\Delta(xy) = \Delta(x) + \Delta(y) + |x|\,|y|_1 - |x|_1\,|y|\).

^ prefixes of infinite words

For the Sturmian word of slope \(\alpha\) and intercept \(\beta\), with \(\rho = \{\alpha + \beta\}\), the \(j\)th 1 sits at \(\lceil (j - \rho)/\alpha \rceil\), so every prefix width is an explicit floor sum. Normalised, \(\operatorname{width}/N = 1 - |1 - \rho - \{N\alpha + \rho\}| + o(1)\): a tent.

![Left: for the Fibonacci word, α = (3 − √5)/2, β = 0 and ρ ≈ 0.382, the normalised width of each prefix of length 30 to 20,000 plotted against {Nα + ρ}. The points lie along the tent 1 − |1 − ρ − x|, rising from about 0.38 at x = 0 to 1 at x = 1 − ρ and falling to about 0.62 at x = 1.

Right: the running mean of the normalised widths against N on a log scale, settling to 0.7361 at N = 20,000, on the line ½ + ρ(1 − ρ) = √5 − 3/2 ≈ 0.7361. All widths are computed as N − |Δ| from running totals of the 1s.](../../assets/shortest-border-sturmian/fig_02.png)
*Left: for the Fibonacci word, \(\alpha = (3 - \sqrt5)/2\), \(\beta = 0\) and \(\rho \approx 0.382\), the normalised width of each prefix of length 30 to 20,000 plotted against \(\{N\alpha + \rho\}\). The points lie along the tent \(1 - |1 - \rho - x|\), rising from about 0.38 at x = 0 to 1 at x = 1 − ρ and falling to about 0.62 at x = 1.

Right: the running mean of the normalised widths against N on a log scale, settling to 0.7361 at N = 20,000, on the line \(\tfrac12 + \rho(1 - \rho) = \sqrt5 - 3/2 \approx 0.7361\). All widths are computed as N − |Δ| from running totals of the 1s.*

Since \(\{N\alpha + \rho\}\) is equidistributed, the limit points of \(\operatorname{width}/N\) fill \([\min(\rho, 1 - \rho), 1]\), and its Cesàro mean tends to \(\tfrac12 + \rho(1 - \rho)\). For the Fibonacci word that is \(\sqrt5 - 3/2 \approx 0.736\).

^ how long a term can be

Theorem 11: in the factorization of any prefix of the characteristic word \(\mathbf c_\alpha\), no term is longer than \(\lceil 1/\min(\alpha, 1 - \alpha) \rceil\), and some prefix has a term that long. The proof reads each peeling step as rotations of the circle by \(\alpha\).

![The longest term in the factorizations of the prefixes of length up to 3,000 of the characteristic Sturmian word c_α, for 132 slopes α between 0.06 and 0.94, plotted against the staircase ⌈1/min(α, 1 − α)⌉ of Theorem 11. 130 of the points lie on the staircase, from 3 around α = ½ up to 17 near the ends. The Fibonacci slope, α ≈ 0.382, is circled, at 3.

The two below it, α ≈ 0.3328 and α ≈ 0.4706, have 1/min(α, 1 − α) just above an integer; the paper's lower-bound construction gives prefixes of length 3,896 and 6,546 on which they reach the bound, checked separately.](../../assets/shortest-border-sturmian/fig_03.png)
*The longest term in the factorizations of the prefixes of length up to 3,000 of the characteristic Sturmian word c_α, for 132 slopes α between 0.06 and 0.94, plotted against the staircase \(\lceil 1/\min(\alpha, 1 - \alpha) \rceil\) of Theorem 11. 130 of the points lie on the staircase, from 3 around α = ½ up to 17 near the ends. The Fibonacci slope, α ≈ 0.382, is circled, at 3.

The two below it, α ≈ 0.3328 and α ≈ 0.4706, have \(1/\min(\alpha, 1 - \alpha)\) just above an integer; the paper's lower-bound construction gives prefixes of length 3,896 and 6,546 on which they reach the bound, checked separately.*

The bound is attained by writing \(\mathbf c_\alpha\) in blocks \(0^{T-2}1\) and \(0^{T-1}1\) following a long palindromic prefix of a second mechanical word: every term is then a whole block, and one is the longer block, of length \(T\).

^ the Fibonacci word

For \(\mathbf f = 01001010\cdots\), every term has length at most 3. Walnut certifies automata for the longest term in any factor, with 60 states, and for the most that can appear after position \(n\), which is exactly 3 when \(n = 2\lfloor \varphi k \rfloor + k\).

The prefix widths \(g(n)\) are Fibonacci-regular: two \(8 \times 8\) matrices read off the Zeckendorf digits of \(n\) give \(g(n)\), and an exact sum over \(n < F_n\). The authors credit ChatGPT 5.6 Pro with first drafts of the proofs in Sections 3 to 5.

![Left: the prefix widths g(n) of the Fibonacci word for n below 144, as bars under the diagonal g(n) = n, with the Fibonacci numbers 13 to 89 marked. Dark bars, at n = 1, 3, 6, 11, 19, 32, 53, 87 and 142, are the palindromic prefixes, where every term is a single letter and g(n) = n.

Right: g(9) from the linear representation. Nine is 8 + 1, Zeckendorf digits 10001; the row vector u = [1 0 0 0 0 0 0 0] passes through μ(1), μ(0), μ(0), μ(0), μ(1), becoming the unit vectors in positions 2, 3, 4, 6 and 8, and its product with v = [0 1 1 3 3 3 6 7] is 7. The prefix f[0..8] = 010010100 factorizes as (0)(10)(0)(1)(0)(10)(0), seven terms. The representation agrees with N − |Δ| for every n below 4,000.](../../assets/shortest-border-sturmian/fig_04.png)
*Left: the prefix widths g(n) of the Fibonacci word for n below 144, as bars under the diagonal \(g(n) = n\), with the Fibonacci numbers 13 to 89 marked. Dark bars, at n = 1, 3, 6, 11, 19, 32, 53, 87 and 142, are the palindromic prefixes, where every term is a single letter and \(g(n) = n\).

Right: g(9) from the linear representation. Nine is 8 + 1, Zeckendorf digits 10001; the row vector u = [1 0 0 0 0 0 0 0] passes through μ(1), μ(0), μ(0), μ(0), μ(1), becoming the unit vectors in positions 2, 3, 4, 6 and 8, and its product with v = [0 1 1 3 3 3 6 7] is 7. The prefix f[0..8] = 010010100 factorizes as (0)(10)(0)(1)(0)(10)(0), seven terms. The representation agrees with N − |Δ| for every n below 4,000.*
