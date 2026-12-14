![Title and abstract of Substring Complexity in BWT-Runs Bounded Space, by Johannes Fischer, Florian Kurpicz and Lukas Nalbach (2026).

Substring Complexity in BWT-Runs Bounded Space

Abstract
Given a string T[1..n], its substring complexity is defined as δ = maxₖ dₖ/k, where dₖ
is the number of its distinct substrings of length k in T. We show how to compute it in
O(n + r log r) time, using only O(r) words of space, where r denotes the number of runs in
the Burrows-Wheeler transform. The same technique gives a data structure of O(r) words
that returns any dₖ in O(log log_w(n/r)) time, where w is the word size. Finally, we give
a simple algorithm that computes the frequencies of the h smallest longest common prefix
values in O(n + r log r) time and O(r + h) space.](../../assets/substring-complexity-rlbwt/abstract.png)
*Title and abstract of Substring Complexity in BWT-Runs Bounded Space, by Johannes Fischer, Florian Kurpicz and Lukas Nalbach (2026).

Substring Complexity in BWT-Runs Bounded Space

Abstract
Given a string T[1..n], its substring complexity is defined as δ = maxₖ dₖ/k, where dₖ
is the number of its distinct substrings of length k in T. We show how to compute it in
O(n + r log r) time, using only O(r) words of space, where r denotes the number of runs in
the Burrows-Wheeler transform. The same technique gives a data structure of O(r) words
that returns any dₖ in O(log log_w(n/r)) time, where w is the word size. Finally, we give
a simple algorithm that computes the frequencies of the h smallest longest common prefix
values in O(n + r log r) time and O(r + h) space.*

📄 Fischer, Kurpicz & Nalbach (2026) Substring Complexity in BWT-Runs Bounded Space https://arxiv.org/abs/2610.39482

^ a measure of repetition

Let \(d_k\) count the distinct substrings of length \(k\) in a text \(T[1..n]\). Its substring complexity is \(\delta = \max_k d_k/k\). A repetitive text has few distinct substrings of each length, so \(\delta\) is small; and \(\delta \le \gamma \le r\) keeps it below the smallest string attractor and the BWT's run count.

Kociumaka, Navarro and Prezza computed \(\delta\) in \(O(n)\) time from the LCP array, which takes \(n\) words. Fischer, Kurpicz and Nalbach need only \(O(r)\) words, \(r\) the runs of the Burrows–Wheeler transform: \(O(n)\) time from the run-length BWT, \(O(n + r\log r)\) from \(T\).

^ counting through LCP

Sort the suffixes, and let \(\mathrm{PLCP}[i]\) be the length of the prefix that suffix \(i\) shares with its sorted predecessor. A suffix with \(\mathrm{PLCP} < k\) begins a new length-\(k\) substring, so going from \(k\) to \(k + 1\) the slope of \(d_k\) is \(-1\) plus the number of positions with \(\mathrm{PLCP} = k\).

In text order PLCP can jump up only at the \(r\) positions sampled at BWT run starts; between them it falls by exactly one per step. In aabaaaaa$, four samples 2, 1, 4 and 0 fix all nine values.

![Left: the suffixes of T = aabaaaaa$ in sorted order, rows 1 to 9, with suffix-array entries 9, 8, 7, 6, 5, 4, 1, 2, 3, each suffix's shared prefix with the row above in gold, the BWT letter L and the LCP value: L reads aaaaab$aa and LCP reads 0, 0, 1, 2, 3, 4, 2, 1, 0. The four BWT runs start at rows 1, 6, 7 and 8, marked in red.

Right: PLCP in text order, positions 1 to 9 with the text's letters beneath: 2, 1, 0, 4, 3, 2, 1, 0, 0. Squares mark the four sampled positions 1, 2, 4 and 9, which start the intervals I1 = [1, 2), I2 = [2, 4), I3 = [4, 9) and I4 = [9, 10); within each interval the values fall by one per step, 1 to 0 in I2 and 4 to 0 in I3.](../../assets/substring-complexity-rlbwt/fig_01.png)
*Left: the suffixes of T = aabaaaaa$ in sorted order, rows 1 to 9, with suffix-array entries 9, 8, 7, 6, 5, 4, 1, 2, 3, each suffix's shared prefix with the row above in gold, the BWT letter L and the LCP value: L reads aaaaab$aa and LCP reads 0, 0, 1, 2, 3, 4, 2, 1, 0. The four BWT runs start at rows 1, 6, 7 and 8, marked in red.

Right: PLCP in text order, positions 1 to 9 with the text's letters beneath: 2, 1, 0, 4, 3, 2, 1, 0, 0. Squares mark the four sampled positions 1, 2, 4 and 9, which start the intervals I1 = [1, 2), I2 = [2, 4), I3 = [4, 9) and I4 = [9, 10); within each interval the values fall by one per step, 1 to 0 in I2 and 4 to 0 in I3.*

^ two events per run

A ladder falling from \(p\) to \(p - m + 1\) holds each value once, so it adds one to the slope for \(k\) from \(p - m + 1\) to \(p\): +1 at the bottom, −1 just above the top. Two events per run, at most \(2r\), half the \(4r\) of the paper's first version.

Sort the events, merge those that coincide, and \(d_k\) is piecewise linear with breaks only there. \(d_k/k\) peaks at the end of a rising piece, so one scan of the breaks finds \(\delta\). For aabaaaaa$ it is \(d_1/1 = 3\).

![Left: each interval as a bar over the values of k it holds, with a green +1 event at its bottom and a red −1 event just above its top. I1 holds 2 and gives +1 at 2, −1 at 3; I2 holds 1 to 0, +1 at 0, −1 at 2; I3 holds 4 to 0, +1 at 0, −1 at 5; I4 holds 0, +1 at 0, −1 at 1.

Middle: merging the events at equal positions gives E = [0, 1, 2, 3, 5] and S = [3, −1, 0, −1, −1]; the scan starts from d = 1 with slope −1 and steps between events: d = 3, 4, 5, 5 at k = 1, 2, 3, 5, with d/e = 3, 2, 5/3, 1, so δ = 3. Right: d_k for k = 0 to 9, namely 1, 3, 4, 5, 5, 5, 4, 3, 2, 1, checked by counting substrings, with d_k/k dashed and the events dotted; δ = d₁/1 = 3.](../../assets/substring-complexity-rlbwt/fig_02.png)
*Left: each interval as a bar over the values of k it holds, with a green +1 event at its bottom and a red −1 event just above its top. I1 holds 2 and gives +1 at 2, −1 at 3; I2 holds 1 to 0, +1 at 0, −1 at 2; I3 holds 4 to 0, +1 at 0, −1 at 5; I4 holds 0, +1 at 0, −1 at 1.

Middle: merging the events at equal positions gives \(E = [0, 1, 2, 3, 5]\) and \(S = [3, -1, 0, -1, -1]\); the scan starts from d = 1 with slope −1 and steps between events: d = 3, 4, 5, 5 at k = 1, 2, 3, 5, with d/e = 3, 2, 5/3, 1, so \(\delta = 3\). Right: \(d_k\) for \(k = 0\) to 9, namely 1, 3, 4, 5, 5, 5, 4, 3, 2, 1, checked by counting substrings, with \(d_k/k\) dashed and the events dotted; \(\delta = d_1/1 = 3\).*

On a repetitive DNA-like text of 601 letters with 71 runs, the 142 events merge into 28 breakpoints, and the scan finds \(\delta = d_5/5 = 15\), as counting every substring confirms.

![Above: PLCP in text order for a repetitive text of length 601 over a, c, g, t and $, built from copies of earlier stretches with occasional changes. Its 71 irreducible values, at the BWT run starts, are red dots; every other value lies on a grey ladder falling by one per position from the dot before it, with peaks above 100.

Below: d_k for k up to 80, counted directly, with the 28 merged event positions in red, at most 2r = 142, between which d_k is linear; and d_k/k, dashed on a second axis, peaking at k = 5 with δ = d₅/5 = 75/5 = 15.](../../assets/substring-complexity-rlbwt/fig_03.png)
*Above: PLCP in text order for a repetitive text of length 601 over a, c, g, t and $, built from copies of earlier stretches with occasional changes. Its 71 irreducible values, at the BWT run starts, are red dots; every other value lies on a grey ladder falling by one per position from the dot before it, with peaks above 100.

Below: \(d_k\) for \(k\) up to 80, counted directly, with the 28 merged event positions in red, at most 2r = 142, between which \(d_k\) is linear; and \(d_k/k\), dashed on a second axis, peaking at \(k = 5\) with \(\delta = d_5/5 = 75/5 = 15\).*

^ more from the same events

Keep the breakpoints, the running slope and \(d\) at each, and any \(d_k\) follows from one predecessor search and a straight line: an \(O(r)\)-word structure answering in \(O(\log\log_w(n/r))\) time, \(w\) the machine word.

The same events give the frequencies of the \(h + 1\) smallest LCP values in \(O(n)\) time and \(O(r + h)\) space: +1 and −1 per run into a difference array, then prefix sums.

![Left: d_k for k up to 40 for the same text, with the 28 stored points (E[j], D[j]) in black. A query for k = 20 finds the predecessor E[11] = 16 and computes d = 165 + (9 − 1)(20 − 16) = 197 along a red line; the stored points reproduce d_k for every k up to 601.

Right: the bounded LCP histogram for h = 30, the number of rows with each LCP value from 0 to 30, as blue bars computed from a +1 and a −1 per run and then prefix sums: 5, 12, 23, 20, 19, 11, then 9 for values 6 to 24 and 8 for 25 to 30. Red dots, counted directly from the LCP array, match every bar.](../../assets/substring-complexity-rlbwt/fig_04.png)
*Left: \(d_k\) for \(k\) up to 40 for the same text, with the 28 stored points (E[j], D[j]) in black. A query for k = 20 finds the predecessor E[11] = 16 and computes \(d = 165 + (9 - 1)(20 - 16) = 197\) along a red line; the stored points reproduce \(d_k\) for every \(k\) up to 601.

Right: the bounded LCP histogram for h = 30, the number of rows with each LCP value from 0 to 30, as blue bars computed from a +1 and a −1 per run and then prefix sums: 5, 12, 23, 20, 19, 11, then 9 for values 6 to 24 and 8 for 25 to 30. Red dots, counted directly from the LCP array, match every bar.*

^ what it rests on

The \(r\) irreducible values still have to be computed, which from the run-length BWT takes \(O(n)\) time and \(O(r)\) space by an earlier result. The paper also assumes that the text ends in a unique smallest symbol $.
