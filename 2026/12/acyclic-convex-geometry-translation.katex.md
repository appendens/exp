![Title and abstract of Translating Between the Representations of an Acyclic Convex Geometry of Bounded Degree, by Oscar Defrain, Arthur Ohana and Simon Vilmin (2026).

Translating between the representations
of an acyclic convex geometry of bounded degree
Oscar Defrain
Arthur Ohana
Simon Vilmin
Submitted: Dec 3, 2025; Accepted: July 24, 2026; Published: Oct 23, 2026
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

We consider the problem of translating between irreducible closed sets and implicational bases in closure systems. To date, the complexity status of this problem is widely open, and it is further known to generalize the notorious hypergraph dualization problem, even in the case of acyclic convex geometries, i.e., closure systems admitting an acyclic implicational base. This paper studies this case with a focus on the degree, which corresponds to the maximal number of implications in which an element occurs. We show that the problem is tractable for bounded values of this parameter, even when relaxed to the notions of premise- and conclusion-degree. Our algorithms rely on structural properties of acyclic convex geometries and involve various techniques from algorithmic enumeration such as solution graph traversal, saturation techniques, and a sequential approach leveraging from acyclicity. They are shown to perform in incremental-polynomial time. Finally, we complete these results by showing that our running times cannot be improved to polynomial delay using the standard framework of flashlight search.
Mathematics Subject Classifications: 68W40, 06A15](../../assets/acyclic-convex-geometry-translation/abstract.png)
*Title and abstract of Translating Between the Representations of an Acyclic Convex Geometry of Bounded Degree, by Oscar Defrain, Arthur Ohana and Simon Vilmin (2026).

Translating between the representations
of an acyclic convex geometry of bounded degree
Oscar Defrain
Arthur Ohana
Simon Vilmin
Submitted: Dec 3, 2025; Accepted: July 24, 2026; Published: Oct 23, 2026
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

We consider the problem of translating between irreducible closed sets and implicational bases in closure systems. To date, the complexity status of this problem is widely open, and it is further known to generalize the notorious hypergraph dualization problem, even in the case of acyclic convex geometries, i.e., closure systems admitting an acyclic implicational base. This paper studies this case with a focus on the degree, which corresponds to the maximal number of implications in which an element occurs. We show that the problem is tractable for bounded values of this parameter, even when relaxed to the notions of premise- and conclusion-degree. Our algorithms rely on structural properties of acyclic convex geometries and involve various techniques from algorithmic enumeration such as solution graph traversal, saturation techniques, and a sequential approach leveraging from acyclicity. They are shown to perform in incremental-polynomial time. Finally, we complete these results by showing that our running times cannot be improved to polynomial delay using the standard framework of flashlight search.
Mathematics Subject Classifications: 68W40, 06A15*

📄 Defrain et al. (2026) Translating Between the Representations of an Acyclic Convex Geometry of Bounded Degree https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i4p22

^ two presentations

A closure system on a finite set \(X\) is a family of subsets, the closed sets, containing \(X\) and closed under intersection. Two standard ways to write one down: an implicational base, rules \(A \to B\) saying every closed set containing \(A\) contains \(B\); or its irreducible closed sets.

On \(X = \{1,\dots,5\}\) the rules \(4 \to 1\), \(25 \to 3\), \(12 \to 3\), \(15 \to 23\) leave 15 of the 32 subsets closed. Eight are irreducible: not an intersection of two other closed sets, so each has exactly one closed set directly above it. Every closed set is an intersection of irreducibles.

![The Hasse diagram of the 15 closed sets of the implicational base Σ = {4 → 1, 25 → 3, 12 → 3, 15 → 23} on X = {1, 2, 3, 4, 5}, by size: ∅; 1, 2, 3, 5; 13, 14, 23, 35; 123, 134, 235; 1234, 1235; 12345. The 8 irreducible closed sets are filled and coloured by the single element each is maximal without: irr(1) = {235}, irr(2) = {35, 134}, irr(3) = {2, 5, 14}, irr(4) = {1235}, irr(5) = {1234}.](../../assets/acyclic-convex-geometry-translation/fig_01.png)
*The Hasse diagram of the 15 closed sets of the implicational base Σ = {4 → 1, 25 → 3, 12 → 3, 15 → 23} on X = {1, 2, 3, 4, 5}, by size: ∅; 1, 2, 3, 5; 13, 14, 23, 35; 123, 134, 235; 1234, 1235; 12345. The 8 irreducible closed sets are filled and coloured by the single element each is maximal without: irr(1) = {235}, irr(2) = {35, 134}, irr(3) = {2, 5, 14}, irr(4) = {1235}, irr(5) = {1234}.*

The task: given one presentation, list the other. Neither is reliably smaller. The \(k\) rules \(a_ib_i \to x\) give \(2^k + 2k\) irreducibles; a different system, given by \(2^k\) rules \(c_1\cdots c_k \to x\) with each \(c_i \in \{a_i, b_i\}\), has only \(3k\). So cost is measured against input plus output.

![A log-scale chart for k = 1 to 10 of the sizes of two presentations on 2k + 1 elements. The base Σ₁ = {aᵢbᵢ → x} has k implications but 2ᵏ + 2k irreducible closed sets; the base Σ₂ of all 2ᵏ implications c₁⋯cₖ → x with each cᵢ in {aᵢ, bᵢ} has 2ᵏ implications but only 3k irreducible closed sets. The title says either representation can be exponentially larger than the other, with the counts checked by brute force for k ≤ 5.](../../assets/acyclic-convex-geometry-translation/fig_02.png)
*A log-scale chart for \(k = 1\) to 10 of the sizes of two presentations on \(2k + 1\) elements. The base \(\Sigma_1 = \{a_ib_i \to x\}\) has \(k\) implications but \(2^k + 2k\) irreducible closed sets; the base \(\Sigma_2\) of all \(2^k\) implications \(c_1\cdots c_k \to x\) with each \(c_i\) in \(\{a_i, b_i\}\) has \(2^k\) implications but only \(3k\) irreducible closed sets. The title says either representation can be exponentially larger than the other, with the counts checked by brute force for \(k \le 5\).*

^ a hard core

Incremental-polynomial time means the \(i\)-th answer arrives within time polynomial in the input size and \(i\); polynomial delay, stronger, bounds each gap by the input size alone. In general the complexity of translation is open.

Simple bases already hide a famous problem. Take a hypergraph \(H\), a new element \(z\), and one rule \(E \to z\) per edge. Its irreducible closed sets are the maximal independent sets of \(H\) plus the sets \(X \setminus \{v\}\): listing them dualises \(H\), for which only quasi-polynomial algorithms are known.

![Left, a hypergraph H on vertices 1 to 5 with edges 12, 234, 45 and 15. Right, the reduction: add an element z = 6 and one implication per edge, Σ = {12 → 6, 234 → 6, 45 → 6, 15 → 6}, which is acyclic. Brute force over its 47 closed sets finds the irreducible ones: the maximal independent sets of H, 134, 235 and 24, plus X ∖ {v} for v = 1 to 5. Their complements in {1, …, 5}, 25, 14 and 135, are the minimal transversals of H, computed separately, so listing irreducibles from implications dualises H.](../../assets/acyclic-convex-geometry-translation/fig_03.png)
*Left, a hypergraph H on vertices 1 to 5 with edges 12, 234, 45 and 15. Right, the reduction: add an element z = 6 and one implication per edge, Σ = {12 → 6, 234 → 6, 45 → 6, 15 → 6}, which is acyclic. Brute force over its 47 closed sets finds the irreducible ones: the maximal independent sets of H, 134, 235 and 24, plus X ∖ {v} for v = 1 to 5. Their complements in {1, …, 5}, 25, 14 and 135, are the minimal transversals of H, computed separately, so listing irreducibles from implications dualises H.*

^ acyclic bases

That base is acyclic: arcs from premise elements to conclusion elements form no directed cycle. Acyclic bases give convex geometries, where each irreducible set is maximal among closed sets avoiding exactly one element \(x\), sorting the irreducibles into families \(\mathrm{irr}(x)\).

Cycles break this: with rules \(1 \to 2\) and \(2 \to 1\) the only closed sets are \(\varnothing\) and \(\{1,2\}\), and \(\varnothing\) is maximal avoiding both. In 300 random acyclic bases on 7 elements every irreducible had exactly one such element, as the convex-geometry property guarantees.

^ bounded degree

An element's degree counts the rules it occurs in; premise- and conclusion-degree count each side. Theorem: from an acyclic base of bounded premise- or conclusion-degree, the irreducible closed sets can be listed in incremental-polynomial time. The reverse also works.

The algorithm is sequential. Visit elements in topological order of the implication graph and build \(\mathrm{irr}(x)\) from the families already found for \(x\)'s ancestors. With conclusion-degree bounded, each new set comes from polynomially many combinations of earlier ones.

![The implication graph of Σ = {4 → 1, 25 → 3, 12 → 3, 15 → 23}, with arcs 4 → 1, 1 → 2, 1 → 3, 5 → 2, 5 → 3 and 2 → 3, which has no directed cycle. Beneath, a topological order with the family found at each step: x = 4, irr(4) = {1235}; x = 1, irr(1) = {235}; x = 5, irr(5) = {1234}; x = 2, irr(2) = {35, 134}; x = 3, irr(3) = {2, 5, 14}. A note says elements are visited in topological order and irr(x) is built from the families already found for the ancestors of x.](../../assets/acyclic-convex-geometry-translation/fig_04.png)
*The implication graph of Σ = {4 → 1, 25 → 3, 12 → 3, 15 → 23}, with arcs 4 → 1, 1 → 2, 1 → 3, 5 → 2, 5 → 3 and 2 → 3, which has no directed cycle. Beneath, a topological order with the family found at each step: x = 4, irr(4) = {1235}; x = 1, irr(1) = {235}; x = 5, irr(5) = {1234}; x = 2, irr(2) = {35, 134}; x = 3, irr(3) = {2, 5, 14}. A note says elements are visited in topological order and irr(x) is built from the families already found for the ancestors of x.*

With premise-degree bounded, a neighbour rule connects all of \(\mathrm{irr}(x)\), so walking this solution graph finds every member. Going back, saturation tests a partial base: an irreducible set of the system it defines that should not be there exposes a missing rule.

^ the limit

The limit: flashlight search, the usual route to polynomial delay, must decide if some irreducible set contains \(K\) and avoids \(F\). The authors show that is NP-complete even with degree \(\le 4\) and conclusion-degree \(\le 2\). Polynomial delay stays open.
