![Title and abstract of Synchronizing Times for k-sets in Automata, by Natalie Behague and Robert Johnson (2022).

Synchronizing Times for k-sets in Automata

Natalie Behague
Department of Mathematics and Statistics
University of Victoria
Victoria BC, Canada

Robert Johnson
School of Mathematical Sciences
Queen Mary University of London
London, UK

Submitted: Aug 27, 2020; Accepted: Aug 5, 2022; Published: Aug 26, 2022
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

An automaton is synchronizing if there is a word whose action maps all states onto the same state. Černý's conjecture on the length of the shortest such words is one of the most famous open problems in automata theory. We consider the closely related question of determining the minimum length of a word that maps some k states onto a single state.

For synchronizing automata, we find a simple argument for general k almost halving the upper bound on the minimum length of a word sending k states to a single state. We further improve the upper bound on the minimum length of a word sending 4 states to a singleton from 0.5n² to ≈ 0.459n², and the minimum length sending 5 states to a singleton from n² to ≈ 0.798n². In contrast to previous work on triples, our methods are combinatorial. Indeed, we exhibit a fundamental obstacle which suggests that the previously used linear algebraic approach cannot extend to sets of more than 3 states.

In the case of non-synchronizing automata, we give an example to show that the minimum length of a word that sends some k states to a single state can be as large as Θ(nᵏ⁻¹).
Mathematics Subject Classifications: 68Q45, 68R05, 68R10, 05D40](../../assets/k-set-synchronizing/abstract.png)
*Title and abstract of Synchronizing Times for k-sets in Automata, by Natalie Behague and Robert Johnson (2022).

Synchronizing Times for k-sets in Automata

Natalie Behague
Department of Mathematics and Statistics
University of Victoria
Victoria BC, Canada

Robert Johnson
School of Mathematical Sciences
Queen Mary University of London
London, UK

Submitted: Aug 27, 2020; Accepted: Aug 5, 2022; Published: Aug 26, 2022
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

An automaton is synchronizing if there is a word whose action maps all states onto the same state. Černý's conjecture on the length of the shortest such words is one of the most famous open problems in automata theory. We consider the closely related question of determining the minimum length of a word that maps some k states onto a single state.

For synchronizing automata, we find a simple argument for general k almost halving the upper bound on the minimum length of a word sending k states to a single state. We further improve the upper bound on the minimum length of a word sending 4 states to a singleton from 0.5n² to ≈ 0.459n², and the minimum length sending 5 states to a singleton from n² to ≈ 0.798n². In contrast to previous work on triples, our methods are combinatorial. Indeed, we exhibit a fundamental obstacle which suggests that the previously used linear algebraic approach cannot extend to sets of more than 3 states.

In the case of non-synchronizing automata, we give an example to show that the minimum length of a word that sends some k states to a single state can be as large as Θ(nᵏ⁻¹).
Mathematics Subject Classifications: 68Q45, 68R05, 68R10, 05D40*

📄 Behague & Johnson (2022) Synchronizing Times for k-sets in Automata https://www.combinatorics.org/ojs/index.php/eljc/article/view/v29i3p41

^ reset words and k-sets

A reset word drives every state of an automaton to one state. Černý's conjecture says that \(n\) states never need more than \((n - 1)^2\) letters, and his own automaton needs exactly that many. The best bound the paper can cite is still cubic: Shitov's \(0.1654n^3\).

![Left, the Černý automaton on six states: f sends each state i to i + 1 modulo 6, and g sends 1 to 2 and fixes the others. Right, a step plot of the size of the image of all six states along its shortest reset word, g f f f f f repeated four times and then g, 25 letters in all. The size drops by one at each g, from 6 to 1, and stays flat through each run of five f letters.](../../assets/k-set-synchronizing/fig_01.png)
*Left, the Černý automaton on six states: f sends each state i to i + 1 modulo 6, and g sends 1 to 2 and fixes the others. Right, a step plot of the size of the image of all six states along its shortest reset word, g f f f f f repeated four times and then g, 25 letters in all. The size drops by one at each g, from 6 to 1, and stays flat through each run of five f letters.*

Behague and Johnson ask a graded version: how long until some \(k\) of the states are merged? Call the worst case \(\mathrm{rdv}(k, n)\). Two states merge after one letter in any synchronizing automaton, and \(k = n\) is Černý's question; the cases in between are largely open.

^ halving

The basic tool is Frankl and Pin's: any \(k\)-set can lose a state within \(\binom{n-k+2}{2}\) letters. Shrinking a \(k\)-set step by step costs about \((k - 2)n^2/2\), and the same chaining from all \(n\) states gives the classical cubic \((n^3 - n)/6\).

Their halving trick uses that bound where it is cheap. Big sets shrink fast, so first squeeze all \(n\) states down by \(\lfloor k/2\rfloor\) for a cost independent of \(n\). Some \(\lceil k/2\rceil\) states of the image now carry \(k\) preimages, and merging those few merges \(k\) originals.

The leading term falls to \(\lfloor (k - 1)/2\rfloor n^2/2\), exactly half for even \(k\). Sharper lemmas then give about \(0.459n^2\) for 4-sets and \(0.798n^2\) for 5-sets, and about \(0.191n^2\) for triples, short of Gonze and Jungers' \(0.1545n^2\) but reached without linear algebra.

![Left, computed values for the ten-state Černý automaton: for each k from 2 to 10, the fastest k-set takes (k − 2)·10 + 1 letters to merge, rising linearly from 1 to 81, while the slowest k-set takes 45, 60, 67, 72, 74, 76, 78, 80, 81, matching Cardoso's formula at every k. Right, a bar chart of the coefficient c in upper bounds of the form c·n² for k = 3, 4, 5: repeated Frankl–Pin gives 0.5, 1, 1.5; the halving argument gives 0.5, 0.5, 1; the refined Theorems 4, 6 and 7 give 0.191, 0.4589, 0.7975; Gonze and Jungers give 0.1545 for triples.](../../assets/k-set-synchronizing/fig_02.png)
*Left, computed values for the ten-state Černý automaton: for each \(k\) from 2 to 10, the fastest \(k\)-set takes \((k - 2)\cdot 10 + 1\) letters to merge, rising linearly from 1 to 81, while the slowest \(k\)-set takes 45, 60, 67, 72, 74, 76, 78, 80, 81, matching Cardoso's formula at every \(k\). Right, a bar chart of the coefficient \(c\) in upper bounds of the form \(c\,n^2\) for \(k = 3, 4, 5\): repeated Frankl–Pin gives 0.5, 1, 1.5; the halving argument gives 0.5, 0.5, 1; the refined Theorems 4, 6 and 7 give 0.191, 0.4589, 0.7975; Gonze and Jungers give 0.1545 for triples.*

^ the golden constant

The triple constant \((3 - \sqrt5)/4\) comes from a balance. With minimum rank \(r\), one route costs about \(r^2/2\) and another about \((n - r)n/2\); the worst \(r\) solves \(r^2 = (n - r)n\), so \(r/n\) is the golden ratio conjugate \((\sqrt5 - 1)/2\).

Why not linear algebra beyond triples? Gonze and Jungers' method leans on fractional vertex covers of graphs being half-integral. Allow 3-edges and that fails: the optimal values can be \(i/2^j\) for any \(i\) and \(j\), so there is no short list of cases to check.

^ small cases

Small cases can be settled exactly. Searching every two-letter automaton on up to five states gives \(\mathrm{rdv}(3, 4) = 5\), \(\mathrm{rdv}(3, 5) = 7\), \(\mathrm{rdv}(4, 5) = 11\). The 7 beats the Černý automaton's \(n + 1 = 6\), so already at five states it is not the worst for triples.

![Left, a table of exact worst cases over all two-letter automata with 3, 4 and 5 states: rdv(3, 3) = 4; rdv(3, 4) = 5 and rdv(4, 4) = 9; rdv(3, 5) = 7, rdv(4, 5) = 11 and rdv(5, 5) = 16, against the Černý lower bound (k − 2)n + 1, which is 4; 5, 9; 6, 11, 16. Right, a five-state automaton attaining rdv(3, 5) = 7: f sends 1 to 5, 4 to 2 and 5 to 1 and fixes 2 and 3; g cycles 2, 5, 4, 3 and fixes 1. Its fastest triple, {2, 4, 5}, is merged by fgggfgf, and its shortest reset word has 13 letters.](../../assets/k-set-synchronizing/fig_03.png)
*Left, a table of exact worst cases over all two-letter automata with 3, 4 and 5 states: rdv(3, 3) = 4; rdv(3, 4) = 5 and rdv(4, 4) = 9; rdv(3, 5) = 7, rdv(4, 5) = 11 and rdv(5, 5) = 16, against the Černý lower bound \((k - 2)n + 1\), which is 4; 5, 9; 6, 11, 16. Right, a five-state automaton attaining rdv(3, 5) = 7: f sends 1 to 5, 4 to 2 and 5 to 1 and fixes 2 and 3; g cycles 2, 5, 4, 3 and fixes 1. Its fastest triple, {2, 4, 5}, is merged by fgggfgf, and its shortest reset word has 13 letters.*

^ without a reset word

Without a reset word, merging can be slow. In Theorem 13 both letters permute a block \(X\), so two \(X\)-states never meet, and no three \(A\)-states do; a mergeable triple is two in \(A\) and one in \(X\), and each step of the \(X\)-state needs a fresh rotation of \(A\). That takes over \(n^2/8\).

![Left, the non-synchronizing automaton of Theorem 13 for n = 12, with A = {a1, a2, a3} inside and X = {x1, …, x9} on an outer ring. f cycles X and sends a1 to x1, a2 to x2 and a3 to a1; g rotates A and cycles x1, x2, x3, fixing the other x states. Right, the computed length of the shortest word merging any triple, for n from 8 to 22: 10, 12, 14, 16, 20, 23, 26, 29, 34, 38, 42, 46, 52, 57, 62, exactly (n − 2⌊n/4⌋)⌊n/4⌋ + 2 and above n²/8, compared with the linear n + 1 of the Černý automaton.](../../assets/k-set-synchronizing/fig_04.png)
*Left, the non-synchronizing automaton of Theorem 13 for \(n = 12\), with A = {a1, a2, a3} inside and X = {x1, …, x9} on an outer ring. f cycles X and sends a1 to x1, a2 to x2 and a3 to a1; g rotates A and cycles x1, x2, x3, fixing the other x states. Right, the computed length of the shortest word merging any triple, for \(n\) from 8 to 22: 10, 12, 14, 16, 20, 23, 26, 29, 34, 38, 42, 46, 52, 57, 62, exactly \((n - 2\lfloor n/4\rfloor)\lfloor n/4\rfloor + 2\) and above \(n^2/8\), compared with the linear \(n + 1\) of the Černý automaton.*

Stacking \(k - 2\) such gadgets with coprime sizes forces the word to align them all at once, which costs on the order of the product of their sizes: \(\Theta(n^{k-1})\). A shortest path avoids every set holding an unmergeable pair, which caps it at \(O(n^{k-1})\).

So any \(k\)-set route to Černý's conjecture must use that every set can be synchronized. For triples the best lower bound is \(n + 3\), and the authors conjecture that \(\mathrm{rdv}(3, n)\) is in fact linear in \(n\).
