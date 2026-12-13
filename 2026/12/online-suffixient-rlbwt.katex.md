![Title and abstract of Online Computation of the Longest Repeating Suffix and Smallest Suffixient Sets via Incremental Run-Length BWT-based Indexes, by Paola Bonizzoni, Younan Gao, Dominik Köppl and Gregory Kucherov (2026).

Online Computation of the Longest Repeating
Suffix and Smallest Suffixient Sets via Incremental
Run-Length BWT-based Indexes

Paola Bonizzoni
Department of Computer Science, University of Milano-Bicocca, Italy
Younan Gao
Department of Computer Science, University of Milano-Bicocca, Italy
Dominik Köppl
University of Yamanashi, Kofu, Japan
Gregory Kucherov
LIGM, CNRS and Gustave Eiffel University, Marne-la-Vallée, France

Abstract
We revisit the online construction of smallest suffixient sets and the online computation of the
longest repeating suffix (LRS). We give the first compressed-space online construction of smallest
suffixient sets, and present two space-time trade-offs for both problems:
▬ O(r log n + n) bits of working space and O(log² n/ log log n) worst-case time per character, and
▬ O(r log n + n log log n) bits of working space and O((log n/ log log n)²) worst-case time per
character.
Here, r is the number of runs in the Burrows-Wheeler transform of the reverse of T[1..n]. In
particular, for highly repetitive texts satisfying r = O(n/ log n), the first trade-off uses O(n) bits of
working space, while the second uses O(n log log n) bits.

We also prove that any deterministic online algorithm for computing LRS requires Ω(n) bits of
peak working space in the worst case, even over a constant-size alphabet. Through reductions from
online LRS computation, we extend this lower bound to deterministic online algorithms maintaining
either an arbitrary smallest suffixient set augmented with the length of the supermaximal right
extension represented by each selected position, or the position-only smallest suffixient set obtained
by selecting the rightmost occurrence of every such extension.

For constructing smallest suffixient sets, our algorithms are the first online solutions using com-
pressed working space, improving the O(n)-word space required by previous online constructions. For
compressed-space online LRS computation, compared with the algorithm of Prezza and Rosone [CiE
2020], our bounds improve their O(log² n) amortized time per character by factors of Θ(log log n)
and Θ((log log n)²), respectively, while also providing worst-case guarantees.](../../assets/online-suffixient-rlbwt/abstract.png)
*Title and abstract of Online Computation of the Longest Repeating Suffix and Smallest Suffixient Sets via Incremental Run-Length BWT-based Indexes, by Paola Bonizzoni, Younan Gao, Dominik Köppl and Gregory Kucherov (2026).

Online Computation of the Longest Repeating
Suffix and Smallest Suffixient Sets via Incremental
Run-Length BWT-based Indexes

Paola Bonizzoni
Department of Computer Science, University of Milano-Bicocca, Italy
Younan Gao
Department of Computer Science, University of Milano-Bicocca, Italy
Dominik Köppl
University of Yamanashi, Kofu, Japan
Gregory Kucherov
LIGM, CNRS and Gustave Eiffel University, Marne-la-Vallée, France

Abstract
We revisit the online construction of smallest suffixient sets and the online computation of the
longest repeating suffix (LRS). We give the first compressed-space online construction of smallest
suffixient sets, and present two space-time trade-offs for both problems:
▬ O(r log n + n) bits of working space and O(log² n/ log log n) worst-case time per character, and
▬ O(r log n + n log log n) bits of working space and O((log n/ log log n)²) worst-case time per
character.
Here, r is the number of runs in the Burrows-Wheeler transform of the reverse of T[1..n]. In
particular, for highly repetitive texts satisfying r = O(n/ log n), the first trade-off uses O(n) bits of
working space, while the second uses O(n log log n) bits.

We also prove that any deterministic online algorithm for computing LRS requires Ω(n) bits of
peak working space in the worst case, even over a constant-size alphabet. Through reductions from
online LRS computation, we extend this lower bound to deterministic online algorithms maintaining
either an arbitrary smallest suffixient set augmented with the length of the supermaximal right
extension represented by each selected position, or the position-only smallest suffixient set obtained
by selecting the rightmost occurrence of every such extension.

For constructing smallest suffixient sets, our algorithms are the first online solutions using com-
pressed working space, improving the O(n)-word space required by previous online constructions. For
compressed-space online LRS computation, compared with the algorithm of Prezza and Rosone [CiE
2020], our bounds improve their O(log² n) amortized time per character by factors of Θ(log log n)
and Θ((log log n)²), respectively, while also providing worst-case guarantees.*

📄 Bonizzoni et al. (2026) Online Computation of the Longest Repeating Suffix and Smallest Suffixient Sets via Incremental Run-Length BWT-based Indexes https://arxiv.org/abs/2607.05004

^ the problem

\(\mathrm{LRS}[i]\), the longest repeating suffix, is the longest suffix of \(T[1..i]\) that occurred earlier in \(T[1..i]\): how far back the newest letter's context repeats. A smallest suffixient set of the reversed prefix records where those repeats are witnessed.

Earlier online suffixient-set algorithms kept a suffix tree, \(O(n)\) words. Here a run-length BWT index with \(r\) runs does the work, in worst-case time: \(O(r\log n + n)\) bits and \(O(\log^2 n/\log\log n)\) time per letter, or \(O(r\log n + n\log\log n)\) bits and \(O((\log n/\log\log n)^2)\).

^ an index that grows

Sort the prefixes colexicographically, by their reversals; the letters that follow them are the BWT of the reversed text. Appending A turns the old $ into A and adds one row, whose longest common suffix with a neighbour is the new LRS: here 4, for AGCA.

![The prefixes of T[1..9] = $AGCACAGC and of T[1..10] = $AGCACAGCA, each sorted colexicographically, that is by their reversals, and right-aligned. Beside each prefix is the letter that follows it in the text, a column that read downwards is the BWT of the reversed text, then its prefix-array entry PA and its longest common suffix LCS with the row above.

Before: the column reads A G G C A A $ C C, with PA 1, 2, 7, 5, 6, 4, 9, 3, 8 and LCS 0, 0, 1, 2, 0, 1, 3, 0, 2. Appending A turns the $ at row 7 into A, and the new prefix $AGCACAGCA enters as row 5 with PA 10 and LCS 4. After: the column reads A G G C $ A A A C C, with PA 1, 2, 7, 5, 10, 6, 4, 9, 3, 8 and LCS 0, 0, 1, 2, 4, 0, 1, 3, 0, 2.

AGCA, four letters, is the longest suffix of the new prefix that occurred before, so LRS[10] = 4. Bars mark the run tops, at rows 1, 2, 4, 5, 6 and 9.](../../assets/online-suffixient-rlbwt/fig_01.png)
*The prefixes of T[1..9] = $AGCACAGC and of T[1..10] = $AGCACAGCA, each sorted colexicographically, that is by their reversals, and right-aligned. Beside each prefix is the letter that follows it in the text, a column that read downwards is the BWT of the reversed text, then its prefix-array entry PA and its longest common suffix LCS with the row above.

Before: the column reads A G G C A A $ C C, with PA 1, 2, 7, 5, 6, 4, 9, 3, 8 and LCS 0, 0, 1, 2, 0, 1, 3, 0, 2. Appending A turns the $ at row 7 into A, and the new prefix $AGCACAGCA enters as row 5 with PA 10 and LCS 4. After: the column reads A G G C $ A A A C C, with PA 1, 2, 7, 5, 10, 6, 4, 9, 3, 8 and LCS 0, 0, 1, 2, 4, 0, 1, 3, 0, 2.

AGCA, four letters, is the longest suffix of the new prefix that occurred before, so \(\mathrm{LRS}[10] = 4\). Bars mark the run tops, at rows 1, 2, 4, 5, 6 and 9.*

The index keeps samples only at the BWT's run tops. Between them, in text order, \(\varphi(p)\), the prefix just before \(p\) in colex order, and the common suffix it shares with \(p\) both step by one, so either can be read off the next sample by subtracting the distance to it.

![Two plots against text position p from 1 to 10, for T = $AGCACAGCA. Left, φ(p), the position whose prefix comes just before T[1..p] in colexicographic order; right, PLCS[p], the longest common suffix of those two prefixes. Filled points are the six irreducible positions 1, 2, 3, 5, 6 and 10, whose rows are run tops of the BWT and where the index keeps samples; hollow points are the rest.

Between samples both values rise by one per step: from p = 7 to the sample at 10, φ goes 2, 3, 4, 5 and PLCS goes 1, 2, 3, 4. Red arrows show φ(7) = φ(10) − 3 = 5 − 3 = 2 and PLCS[7] = PLCS[10] − 3 = 4 − 3 = 1. In the same way φ(4) = 6 and PLCS[4] = 1 follow from the sample at 5.](../../assets/online-suffixient-rlbwt/fig_02.png)
*Two plots against text position p from 1 to 10, for T = $AGCACAGCA. Left, \(\varphi(p)\), the position whose prefix comes just before T[1..p] in colexicographic order; right, PLCS[p], the longest common suffix of those two prefixes. Filled points are the six irreducible positions 1, 2, 3, 5, 6 and 10, whose rows are run tops of the BWT and where the index keeps samples; hollow points are the rest.

Between samples both values rise by one per step: from p = 7 to the sample at 10, \(\varphi\) goes 2, 3, 4, 5 and PLCS goes 1, 2, 3, 4. Red arrows show \(\varphi(7) = \varphi(10) - 3 = 5 - 3 = 2\) and \(\mathrm{PLCS}[7] = \mathrm{PLCS}[10] - 3 = 4 - 3 = 1\). In the same way \(\varphi(4) = 6\) and \(\mathrm{PLCS}[4] = 1\) follow from the sample at 5.*

So a block of \(L\) entries can be listed by \(\varphi\) steps back from its last one, each \(O(1 + \log_w r)\) in a dynamic fusion tree, and a B-tree over the blocks answers range minima of the LCS array. Setting \(L\) to \(\Theta(\log n)\) or \(\Theta(\log n/\log\log n)\) gives the two trade-offs.

^ suffixient sets online

The suffixient set is kept as records \(\langle p, \Delta\rangle\), leftmost occurrences \(T[p..p+\Delta-1]\) of the reversed SREs of the reversed prefix. Each letter adds a record ending at it, then removes one (Köppl and Kucherov's hard link) or adds one more and removes two (their soft link).

On $caabaa each round is a new letter, a right-maximal case (here one in, one out) or a unique extension (two in, two out). \(\mathrm{LRS}[i]\) is the longest record ending at \(i\), less one, and every query a round needs is answered by the same run-length index.

![The records kept for T = $caabaa, one row for each round i from 2 to 7, each record ⟨p, Δ⟩ drawn as a bar under T[p..p+Δ−1]: green if inserted in that round, red dashed if deleted, grey if kept.

Round 2, new letter c: ⟨1, 1⟩ and ⟨2, 1⟩, LRS[2] = 0. Round 3, new letter a: ⟨3, 1⟩ added, LRS[3] = 0. Round 4, unique extension: ⟨2, 1⟩ and ⟨3, 1⟩ give way to ⟨2, 2⟩ and ⟨3, 2⟩, LRS[4] = 1. Round 5, new letter b: ⟨5, 1⟩ added, LRS[5] = 0. Round 6, right-maximal: ⟨5, 1⟩ gives way to ⟨5, 2⟩, LRS[6] = 1. Round 7, unique extension: ⟨2, 2⟩ and ⟨5, 2⟩ give way to ⟨2, 3⟩ and ⟨5, 3⟩, and LRS[7] = 2 comes from ⟨5, 3⟩, the longest record ending at 7.](../../assets/online-suffixient-rlbwt/fig_03.png)
*The records kept for T = $caabaa, one row for each round i from 2 to 7, each record \(\langle p, \Delta\rangle\) drawn as a bar under \(T[p..p+\Delta-1]\): green if inserted in that round, red dashed if deleted, grey if kept.

Round 2, new letter c: \(\langle 1, 1\rangle\) and \(\langle 2, 1\rangle\), \(\mathrm{LRS}[2] = 0\). Round 3, new letter a: \(\langle 3, 1\rangle\) added, \(\mathrm{LRS}[3] = 0\). Round 4, unique extension: \(\langle 2, 1\rangle\) and \(\langle 3, 1\rangle\) give way to \(\langle 2, 2\rangle\) and \(\langle 3, 2\rangle\), \(\mathrm{LRS}[4] = 1\). Round 5, new letter b: \(\langle 5, 1\rangle\) added, \(\mathrm{LRS}[5] = 0\). Round 6, right-maximal: \(\langle 5, 1\rangle\) gives way to \(\langle 5, 2\rangle\), \(\mathrm{LRS}[6] = 1\). Round 7, unique extension: \(\langle 2, 2\rangle\) and \(\langle 5, 2\rangle\) give way to \(\langle 2, 3\rangle\) and \(\langle 5, 3\rangle\), and \(\mathrm{LRS}[7] = 2\) comes from \(\langle 5, 3\rangle\), the longest record ending at 7.*

^ what cannot be saved

Any deterministic online algorithm for LRS needs \(\Omega(n)\) bits of peak working space, even over four letters. After reading \(\$X\) it must remember \(X\): if \(\#X\) follows, the final LRS reaches \(|X|\) only when the first block was \(X\) itself.

![Two inputs of length 8 over $, #, 0 and 1, with m = 3: $X#X with X = 011, and $Y#X with Y = 010. They differ only in the first block, before a dotted line after round 4, and agree after it.

The LRS values of $011#011 are 0, 0, 0, 1, 0, 1, 2, 3: at round 8 the suffix 011 has occurred before, so LRS[8] = 3 ≥ m. Those of $010#011 are 0, 0, 0, 1, 0, 1, 2, 1, so LRS[8] = 1 < m. A deterministic algorithm that answers both correctly must be in different states after round 4, and the 2ᵐ choices of X need 2ᵐ states, at least m bits.](../../assets/online-suffixient-rlbwt/fig_04.png)
*Two inputs of length 8 over $, #, 0 and 1, with m = 3: $X#X with X = 011, and $Y#X with Y = 010. They differ only in the first block, before a dotted line after round 4, and agree after it.

The LRS values of $011#011 are 0, 0, 0, 1, 0, 1, 2, 3: at round 8 the suffix 011 has occurred before, so \(\mathrm{LRS}[8] = 3 \ge m\). Those of $010#011 are 0, 0, 0, 1, 0, 1, 2, 1, so \(\mathrm{LRS}[8] = 1 < m\). A deterministic algorithm that answers both correctly must be in different states after round 4, and the \(2^m\) choices of \(X\) need \(2^m\) states, at least \(m\) bits.*

LRS can be read off a length-annotated smallest suffixient set, or off the rightmost one alone, so keeping either online needs \(\Omega(n)\) bits too. When \(r = O(n/\log n)\) the first trade-off uses \(O(n)\) bits and meets the bound; whether the faster time fits in that space is open.

^ an open question

A question none of the three papers settles: can a run-length BWT itself yield a compact system of substring equalities that determines the text, without first rebuilding the text or walking the whole inverse BWT permutation?

Shibata and Bannai's construction needs suffixient positions in the colex order of the text before them, and their neighbours' common suffixes. This index keeps that order and those suffixes for \(T\)'s prefixes, but its suffixient set is of \(T\) reversed. Whether they can meet is open.
