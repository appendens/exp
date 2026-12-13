![Title and abstract of String Representation Based on Substring Equation Systems, by Hiroki Shibata and Hideo Bannai (2026).

String Representation Based on Substring Equation Systems

Hiroki Shibata∗¹ and Hideo Bannai†²

¹Joint Graduate School of Mathematics for Innovation, Kyushu University, Japan
²M&D Data Science Center, Institute of Biomedical Engineering, Institute of Science
Tokyo, Japan

October 14, 2026

Abstract
Repetitiveness measures quantify how much repetitive structure a string contains and serve as param-
eters for compressed representations and indexing data structures. Many compression schemes represent
strings by recording equalities between identical substrings. We study string compression based on sub-
string equation systems (SESs), which represent strings as unique solutions to substring-equality and
character-assignment constraints. We show that every string w has an SES of size O(χ(w)), where χ(w)
is the size of a smallest suffixient set for w with a unique terminal symbol appended. This result es-
tablishes the reachability of χ, which had been an open problem. We also prove that computing the
size s(w) of the smallest SES that represents w is NP-hard and (1 + ε)-inapproximable for some fixed
constant ε > 0. Finally, we prove that the size b(w) of the smallest bidirectional macro scheme (BMS)
representing w satisfies s(w) ≤ b(w) ≤ 4s(w). Hence, SES and BMS are equivalent up to a constant
factor, and this equivalence gives the new bound b(w) ∈ O(χ(w)).](../../assets/substring-equation-systems/abstract.png)
*Title and abstract of String Representation Based on Substring Equation Systems, by Hiroki Shibata and Hideo Bannai (2026).

String Representation Based on Substring Equation Systems

Hiroki Shibata∗¹ and Hideo Bannai†²

¹Joint Graduate School of Mathematics for Innovation, Kyushu University, Japan
²M&D Data Science Center, Institute of Biomedical Engineering, Institute of Science
Tokyo, Japan

October 14, 2026

Abstract
Repetitiveness measures quantify how much repetitive structure a string contains and serve as param-
eters for compressed representations and indexing data structures. Many compression schemes represent
strings by recording equalities between identical substrings. We study string compression based on sub-
string equation systems (SESs), which represent strings as unique solutions to substring-equality and
character-assignment constraints. We show that every string w has an SES of size O(χ(w)), where χ(w)
is the size of a smallest suffixient set for w with a unique terminal symbol appended. This result es-
tablishes the reachability of χ, which had been an open problem. We also prove that computing the
size s(w) of the smallest SES that represents w is NP-hard and (1 + ε)-inapproximable for some fixed
constant ε > 0. Finally, we prove that the size b(w) of the smallest bidirectional macro scheme (BMS)
representing w satisfies s(w) ≤ b(w) ≤ 4s(w). Hence, SES and BMS are equivalent up to a constant
factor, and this equivalence gives the new bound b(w) ∈ O(χ(w)).*

📄 Shibata & Bannai (2026) String Representation Based on Substring Equation Systems https://arxiv.org/abs/2604.04377

^ equalities, not copies

Many compressors write a string as copies of its earlier parts. A substring equation system states facts instead: \(w[i..i+\ell-1] = w[j..j+\ell-1]\), or \(w[k] = c\). It represents \(w\) when \(w\) is the only string of its length satisfying all of them, and its size is how many there are.

For ababbababbbabab$, four equalities and three letters fix all sixteen positions. Each equality ties position \(i+h\) to \(j+h\), letters spread from the three assigned positions along those ties, and after three steps nothing is left unknown.

![The string w = ababbababbbabab$, positions 1 to 16, with the letters at 6, 10 and 16 boxed: the character assignments w[6] = a, w[10] = b and w[16] = $. Below it, four equalities drawn as pairs of coloured bars joined by dotted lines: w[4..9] = w[10..15], w[5..7] = w[13..15], w[5] = w[7] and w[1..5] = w[6..10].

Underneath, the letters spreading along the equalities, step by step. Step 0 knows only positions 6, 10 and 16. Step 1 adds 1, 4, 5, 12 and 14, for 8 of 16. Step 2 adds 7, 8, 9, 11 and 13, for 13 of 16. Step 3 adds 2, 3 and 15, and all 16 positions read ababbababbbabab$.](../../assets/substring-equation-systems/fig_01.png)
*The string w = ababbababbbabab$, positions 1 to 16, with the letters at 6, 10 and 16 boxed: the character assignments w[6] = a, w[10] = b and w[16] = $. Below it, four equalities drawn as pairs of coloured bars joined by dotted lines: w[4..9] = w[10..15], w[5..7] = w[13..15], w[5] = w[7] and w[1..5] = w[6..10].

Underneath, the letters spreading along the equalities, step by step. Step 0 knows only positions 6, 10 and 16. Step 1 adds 1, 4, 5, 12 and 14, for 8 of 16. Step 2 adds 7, 8, 9, 11 and 13, for 13 of 16. Step 3 adds 2, 3 and 15, and all 16 positions read ababbababbbabab$.*

^ when the answer is unique

Join \(i+h\) to \(j+h\) for every equality to get the referencing graph. Its components are the classes of positions forced equal, so a system determines \(w\) exactly when every component holds an assignment: \(\kappa\) components need \(\kappa\) letters.

Drop \(w[5..7] = w[13..15]\) and positions 3, 8 and 14 split off with no letter, so abbbbabbbbbabbb$ fits as well. Drop \(w[5] = w[7]\) instead and nothing changes: the other equalities already join 5 and 7.

![The referencing graph of the same system: positions 1 to 16 in a row, with an arc joining i + h to j + h for each equality, coloured by equality, and each position coloured by its letter.

Above, with all four equalities, the positions fall into three components, the a's, the b's and the $, and each contains one of the boxed assignments at 6, 10 and 16, so ababbababbbabab$ is the only solution.

Below, without w[5..7] = w[13..15], positions 3, 8 and 14, marked with question marks, form a fourth component with no assignment, and both ababbababbbabab$ and abbbbabbbbbabbb$ satisfy the remaining constraints.](../../assets/substring-equation-systems/fig_02.png)
*The referencing graph of the same system: positions 1 to 16 in a row, with an arc joining i + h to j + h for each equality, coloured by equality, and each position coloured by its letter.

Above, with all four equalities, the positions fall into three components, the a's, the b's and the $, and each contains one of the boxed assignments at 6, 10 and 16, so ababbababbbabab$ is the only solution.

Below, without w[5..7] = w[13..15], positions 3, 8 and 14, marked with question marks, form a fourth component with no assignment, and both ababbababbbabab$ and abbbbabbbbbabbb$ satisfy the remaining constraints.*

^ from a suffixient set

The main theorem: every string \(w\) has a system of size \(O(\chi(w))\), where \(\chi\) is the size of a smallest suffixient set of \(w\$\). Whether every string fits in \(O(\chi)\) words had been open, and Navarro, Romana and Urbina had conjectured that it did not.

Sort the suffixient positions \(e_1, \dots, e_\chi\) by the colexicographic order of the prefixes \(w[1..e_i-1]\) before them. Neighbours share a longest common suffix of length \(\ell_i\), and each pair gives one equality: the \(\ell_i\) letters before \(e_i\) equal the \(\ell_i\) before \(e_{i+1}\).

![The five positions of a smallest suffixient set of ababbababbbabab$, in the colexicographic order of the prefix before each: e = 10, 16, 8, 6 and 11. Each row shows the prefix w[1..e − 1] right-aligned against a dotted line, then the letter w[e] in a solid box: ababbabab then b; ababbababbbabab then $; ababbab then a; ababb then a; ababbababb then b.

Shading marks the longest common suffix of neighbouring rows, and each gives an equality: ℓ = 6 gives w[4..9] = w[10..15]; ℓ = 3 gives w[5..7] = w[13..15]; ℓ = 1 gives w[5] = w[7]; ℓ = 5 gives w[1..5] = w[6..10].](../../assets/substring-equation-systems/fig_03.png)
*The five positions of a smallest suffixient set of ababbababbbabab$, in the colexicographic order of the prefix before each: e = 10, 16, 8, 6 and 11. Each row shows the prefix w[1..e − 1] right-aligned against a dotted line, then the letter w[e] in a solid box: ababbabab then b; ababbababbbabab then $; ababbab then a; ababb then a; ababbababb then b.

Shading marks the longest common suffix of neighbouring rows, and each gives an equality: \(\ell = 6\) gives w[4..9] = w[10..15]; \(\ell = 3\) gives w[5..7] = w[13..15]; \(\ell = 1\) gives w[5] = w[7]; \(\ell = 5\) gives w[1..5] = w[6..10].*

Add one assignment for each distinct letter, and the system has at most \(2\chi - 1\) constraints; here it is the four and three of the first picture. It takes linear time to build, from the suffix array and LCP array of the reversed string.

Why it suffices: take two occurrences of any \(u\). If the same letter follows both, extend them. If not, \(u\) has two right extensions, each a suffix of a supermaximal one ending at a chosen position, and colex neighbours chain those positions together. Induct down from \(|u| = n\).

^ against macro schemes

A bidirectional macro scheme cuts \(w\) into phrases, each a letter or a copy of a substring elsewhere, provided following the copies never loops. Each phrase is a constraint, so \(s(w) \le b(w)\); Shibata and Bannai show \(b(w) \le 4s(w)\) as well.

First make the referencing graph a forest: a cycle can be shifted until one of its edges is the first of some equality, which can then lose that position. Composing the forest's edges as transpositions gives one permutation \(\pi\) whose cycles are the components.

Read \(\pi\) as the macro scheme: \(p\) copies from \(\pi(p)\), runs with \(\pi(p+1) = \pi(p) + 1\) are phrases, and one letter per cycle is stored outright. Each equality breaks the runs of \(\pi\) in at most four places, so there are at most \(4(|\mathrm{Eq}| + |\mathrm{Ch}|)\) phrases. Here, ten.

![A bidirectional macro scheme for ababbababbbabab$, read off the system. After the referencing graph is made a forest (w[4..9] = w[10..15] becomes w[5..9] = w[11..15], and w[5..7] = w[13..15] becomes w[6..7] = w[14..15]), the permutation π cuts the string into ten phrases.

Three are stored letters, w[6] = a, w[10] = b and w[16] = $, shown dark. Seven are copies, each with an arrow to its source: w[1] ← w[8], w[2] ← w[11], w[3..4] ← w[14..15], w[5] ← w[10], w[7..9] ← w[2..4], w[11..13] ← w[5..7] and w[14..15] ← w[12..13]. Following the arrows from any position reaches a stored letter without looping.](../../assets/substring-equation-systems/fig_04.png)
*A bidirectional macro scheme for ababbababbbabab$, read off the system. After the referencing graph is made a forest (w[4..9] = w[10..15] becomes w[5..9] = w[11..15], and w[5..7] = w[13..15] becomes w[6..7] = w[14..15]), the permutation \(\pi\) cuts the string into ten phrases.

Three are stored letters, w[6] = a, w[10] = b and w[16] = $, shown dark. Seven are copies, each with an arrow to its source: w[1] ← w[8], w[2] ← w[11], w[3..4] ← w[14..15], w[5] ← w[10], w[7..9] ← w[2..4], w[11..13] ← w[5..7] and w[14..15] ← w[12..13]. Following the arrows from any position reaches a stored letter without looping.*

^ what follows

So \(b(w) = O(\chi(w))\), which gives the first constant-size macro schemes for finite episturmian words such as the Tribonacci words, where \(\chi\) is bounded. Finding a smallest system is NP-hard, even within a factor \(2757/2756\), by reduction from vertex cover on 4-regular graphs.
