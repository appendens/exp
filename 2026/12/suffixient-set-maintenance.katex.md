![Title and abstract of Smallest suffixient set maintenance in near-real-time, by Dominik Köppl and Gregory Kucherov (2026).

Smallest suffixient set maintenance in
near-real-time

Dominik Köppl
University of Yamanashi, Kofu, Japan
Gregory Kucherov
LIGM, CNRS and Gustave Eiffel University, Marne-la-Vallée, France

Abstract
The size of the smallest suffixient set of positions of a string recently emerged as a new measure
of string repetitiveness – a measure reflecting how much of repetitive content the string contains.
We study how to maintain the smallest suffixient set online in near-real-time, that is with small (in
our case, polyloglog) worst-case time for processing each letter. Two frameworks are considered:
when the text is given letter-by-letter in either right-to-left or left-to-right order. Our central
algorithmic tool is Weiner’s suffix tree algorithm and associated algorithmic primitives for its efficient
implementation.](../../assets/suffixient-set-maintenance/abstract.png)
*Title and abstract of Smallest suffixient set maintenance in near-real-time, by Dominik Köppl and Gregory Kucherov (2026).

Smallest suffixient set maintenance in
near-real-time

Dominik Köppl
University of Yamanashi, Kofu, Japan
Gregory Kucherov
LIGM, CNRS and Gustave Eiffel University, Marne-la-Vallée, France

Abstract
The size of the smallest suffixient set of positions of a string recently emerged as a new measure
of string repetitiveness – a measure reflecting how much of repetitive content the string contains.
We study how to maintain the smallest suffixient set online in near-real-time, that is with small (in
our case, polyloglog) worst-case time for processing each letter. Two frameworks are considered:
when the text is given letter-by-letter in either right-to-left or left-to-right order. Our central
algorithmic tool is Weiner’s suffix tree algorithm and associated algorithmic primitives for its efficient
implementation.*

📄 Köppl & Kucherov (2026) Smallest suffixient set maintenance in near-real-time https://arxiv.org/abs/2604.27548

^ branching contexts

A string's suffix tree branches at its right-maximal substrings: \(u\) is right-maximal when \(ux\) and \(uy\) both occur for letters \(x \neq y\). Each such \(ux\) is a right extension \((u, x)\), and it is supermaximal (an SRE) when no longer \(zu\) is right-maximal and also followed by \(x\).

Right-maximal substrings form a tree under prepending a letter, each carrying the letters that can follow it. A letter is supermaximal where nothing below it in the tree carries it: aabaababa$ has three SREs, aabaabaab$ four.

![Two trees of right-maximal substrings, for w = aabaababa$ (χ = 3) and v = aabaabaab$ (χ = 4). Each node is a right-maximal substring u, followed by boxes for the letters x such that ux occurs; an arrow leads from u to z·u when that is right-maximal too. A letter is filled where it is supermaximal, that is, where no node further down the tree carries it.

For w the tree is one chain, ε, a, ba, aba, aaba. The first three carry a, b and $; aba carries a, b and $, with $ filled; aaba carries a and b, both filled. So w has three supermaximal right extensions: (aaba, a), (aaba, b) and (aba, $).

For v the root ε carries a, b and $ and has two children. The child a carries a and b, both filled. The child b begins a chain b, ab, aab, baab, abaab, aabaab, each carrying a and $, filled only at aabaab. So v has four: (a, a), (a, b), (aabaab, a) and (aabaab, $).](../../assets/suffixient-set-maintenance/fig_01.png)
*Two trees of right-maximal substrings, for w = aabaababa$ (\(\chi = 3\)) and v = aabaabaab$ (\(\chi = 4\)). Each node is a right-maximal substring u, followed by boxes for the letters x such that ux occurs; an arrow leads from u to z·u when that is right-maximal too. A letter is filled where it is supermaximal, that is, where no node further down the tree carries it.

For w the tree is one chain, ε, a, ba, aba, aaba. The first three carry a, b and $; aba carries a, b and $, with $ filled; aaba carries a and b, both filled. So w has three supermaximal right extensions: (aaba, a), (aaba, b) and (aba, $).

For v the root ε carries a, b and $ and has two children. The child a carries a and b, both filled. The child b begins a chain b, ab, aab, baab, abaab, aabaab, each carrying a and $, filled only at aabaab. So v has four: (a, a), (a, b), (aabaab, a) and (aabaab, $).*

^ representatives

Every right extension is a suffix of an SRE with the same letter. So choosing, for each SRE \((u, x)\), one position where an occurrence of \(ux\) ends gives positions where every right extension has an occurrence ending: a smallest suffixient set, of size \(\chi\).

The SREs are unique; the positions are not. In aabaabaab$, (a, a) and (a, b) each end in three places, so it has \(3 \times 3 = 9\) smallest suffixient sets, every one containing 7 and 10. Distinct SREs never share an end, so each choice has exactly \(\chi\) positions.

![The string aabaabaab$ with positions 1 to 10, and beneath it every occurrence of each of its four supermaximal right extensions (u, x), drawn as a hatched bar for u and a solid block for x. (a, a) occurs as aa ending at 2, 5 and 8; (a, b) as ab ending at 3, 6 and 9; (aabaab, $) only as the suffix ending at 10; (aabaab, a) only as the occurrence ending at 7.

Below, all nine smallest suffixient sets as rows of dots, one end chosen for each SRE: {2, 3, 7, 10}, {2, 6, 7, 10}, {2, 7, 9, 10}, {3, 5, 7, 10}, {3, 7, 8, 10}, {5, 6, 7, 10}, {5, 7, 9, 10}, {6, 7, 8, 10} and {7, 8, 9, 10}. Every one contains 7 and 10.](../../assets/suffixient-set-maintenance/fig_02.png)
*The string aabaabaab$ with positions 1 to 10, and beneath it every occurrence of each of its four supermaximal right extensions (u, x), drawn as a hatched bar for u and a solid block for x. (a, a) occurs as aa ending at 2, 5 and 8; (a, b) as ab ending at 3, 6 and 9; (aabaab, $) only as the suffix ending at 10; (aabaab, a) only as the occurrence ending at 7.

Below, all nine smallest suffixient sets as rows of dots, one end chosen for each SRE: {2, 3, 7, 10}, {2, 6, 7, 10}, {2, 7, 9, 10}, {3, 5, 7, 10}, {3, 7, 8, 10}, {5, 6, 7, 10}, {5, 7, 9, 10}, {6, 7, 8, 10} and {7, 8, 9, 10}. Every one contains 7 and 10.*

\(\chi\) lies between the smallest string attractor and twice the BWT run count: \(\gamma \le \chi \le 2r\). It is \(O(1)\) on Fibonacci words and \(\Theta(n)\) on de Bruijn sequences, where copy-paste measures stay \(O(n/\log n)\). Unlike \(\gamma\), it is computable in linear time.

^ one letter at a time

Köppl and Kucherov keep the SREs, and a smallest suffixient set, up to date in worst-case \(O(\log^2 \log n)\) time per letter, for text arriving in either direction. Their engine is Weiner's 1973 suffix tree algorithm, which reads right to left.

SREs are edges. \((u, x)\) is an SRE iff \(u\) spells a node \(\beta\) with an \(x\)-edge below it, and no node that a hard Weiner link of \(\beta\) leads to has an \(x\)-edge (Lemma 7). So the set lives on the suffix tree, and changes only where Weiner's algorithm changes the tree.

Prepend \(x\) to \(w\): \(\alpha\) is the lowest ancestor of \(w\)'s leaf with an \(x\)-link, \(\gamma = W_x(\alpha)\). If \(\gamma\) is created by splitting an edge, its two edges become SREs and \(\alpha\)'s may stop being. abaababa$ → aabaababa$ trades (aba, a), (aba, b) for (aaba, a), (aaba, b).

![Suffix trees of w = abaababa$ and aw = aabaababa$, with leaves numbered by where their suffix starts and the supermaximal right extensions drawn as thick edges, each the x-edge below the node that spells u.

In w the node α = aba has three edges, labelled $, ababa$ and ba$, and all three are SREs. The string aaba has no node of its own: its locus γ lies inside the edge from node a to leaf 3.

Prepending a splits that edge. γ = aaba becomes a node, reached from α by the Weiner link W_a, and its two edges, (aaba, a) and (aaba, b), are new SREs, in green. α's a-edge and b-edge stop being SREs, in red dashes, and (aba, $) stays, in blue.](../../assets/suffixient-set-maintenance/fig_03.png)
*Suffix trees of w = abaababa$ and aw = aabaababa$, with leaves numbered by where their suffix starts and the supermaximal right extensions drawn as thick edges, each the x-edge below the node that spells u.

In w the node α = aba has three edges, labelled $, ababa$ and ba$, and all three are SREs. The string aaba has no node of its own: its locus γ lies inside the edge from node a to leaf 3.

Prepending a splits that edge. γ = aaba becomes a node, reached from α by the Weiner link \(W_a\), and its two edges, (aaba, a) and (aaba, b), are new SREs, in green. α's a-edge and b-edge stop being SREs, in red dashes, and (aba, $) stays, in blue.*

If \(\gamma\) already exists, one SRE is added and at most one removed. So every prepended letter adds one or two SREs and removes at most two. Appended letters, read through the suffix tree of the reversed text, add none to two and remove at most two.

![Above, the suffix trees of w = ababa$ and aw = aababa$. Here α is the root and its a-link is hard: γ = a is already a node. One SRE is added, the a-edge below γ, which is (a, a), and the root's a-edge, (ε, a), stops being one. (aba, $) and (aba, b) stay.

Below, a bar chart of how one letter changes the set of SREs, over every binary word of length up to 9. Prepending a letter (2046 steps) adds one SRE in 9.6% of steps, adds one and removes one in 8.1%, adds two in 11.7%, adds two and removes one in 10.3%, and adds two and removes two in 60.3%; it never adds none. Appending a letter (2044 steps) changes nothing in 63.3%, adds two in 21.2%, and adds two and removes two in 15.5%. No step adds or removes more than two.](../../assets/suffixient-set-maintenance/fig_04.png)
*Above, the suffix trees of w = ababa$ and aw = aababa$. Here α is the root and its a-link is hard: γ = a is already a node. One SRE is added, the a-edge below γ, which is (a, a), and the root's a-edge, (ε, a), stops being one. (aba, $) and (aba, b) stay.

Below, a bar chart of how one letter changes the set of SREs, over every binary word of length up to 9. Prepending a letter (2046 steps) adds one SRE in 9.6% of steps, adds one and removes one in 8.1%, adds two in 11.7%, adds two and removes one in 10.3%, and adds two and removes two in 60.3%; it never adds none. Appending a letter (2044 steps) changes nothing in 63.3%, adds two in 21.2%, and adds two and removes two in 15.5%. No step adds or removes more than two.*

^ cost and space

The work per letter is a few lowest-marked-ancestor queries. Breslauer and Italiano made Weiner's algorithm near-real-time this way; here letters become colours on the tree's Euler tour, and coloured predecessor search answers them in \(O(\log^2 \log n)\).

Reading right to left, positions count back from the end, so each SRE's rightmost end is one bit in a vector that grows leftwards. The space is \(O(n)\) words, and the paper ends by asking for space measured in runs of the Burrows–Wheeler transform instead.
