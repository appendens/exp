---
title: "A Theory of Transformation Monoids: Combinatorics and Representation Theory"
authors:
  - Benjamin Steinberg
year: 2010
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v17i1r164
posted: 2026-12-12 19:10
tw:
bsky:
---

![Title and abstract of A Theory of Transformation Monoids: Combinatorics and Representation Theory, by Benjamin Steinberg (2010).

A Theory of Transformation Monoids:
Combinatorics and Representation Theory

Benjamin Steinberg
School of Mathematics and Statistics
Carleton University
Ottawa, Ontario, Canada

Submitted: May 1, 2010; Accepted: Nov 18, 2010; Published: Dec 3, 2010
Mathematics Subject Classification: 20M20, 20M30, 20M35

Abstract

The aim of this paper is to develop a theory of finite transformation monoids and in particular to study primitive transformation monoids. We introduce the notion of orbitals and orbital digraphs for transformation monoids and prove a monoid version of D. Higman's celebrated theorem characterizing primitivity in terms of connectedness of orbital digraphs.

A thorough study of the module (or representation) associated to a transformation monoid is initiated. In particular, we compute the projective cover of the transformation module over a field of characteristic zero in the case of a transitive transformation or partial transformation monoid. Applications of probability theory and Markov chains to transformation monoids are also considered and an ergodic theorem is proved in this context. In particular, we obtain a generalization of a lemma of P. Neumann, from the theory of synchronizing groups, concerning the partition associated to a transformation of minimal rank.](../../assets/transformation-monoids/abstract.png)
*Title and abstract of A Theory of Transformation Monoids: Combinatorics and Representation Theory, by Benjamin Steinberg (2010).

A Theory of Transformation Monoids:
Combinatorics and Representation Theory

Benjamin Steinberg
School of Mathematics and Statistics
Carleton University
Ottawa, Ontario, Canada

Submitted: May 1, 2010; Accepted: Nov 18, 2010; Published: Dec 3, 2010
Mathematics Subject Classification: 20M20, 20M30, 20M35

Abstract

The aim of this paper is to develop a theory of finite transformation monoids and in particular to study primitive transformation monoids. We introduce the notion of orbitals and orbital digraphs for transformation monoids and prove a monoid version of D. Higman's celebrated theorem characterizing primitivity in terms of connectedness of orbital digraphs.

A thorough study of the module (or representation) associated to a transformation monoid is initiated. In particular, we compute the projective cover of the transformation module over a field of characteristic zero in the case of a transitive transformation or partial transformation monoid. Applications of probability theory and Markov chains to transformation monoids are also considered and an ergodic theorem is proved in this context. In particular, we obtain a generalization of a lemma of P. Neumann, from the theory of synchronizing groups, concerning the partition associated to a transformation of minimal rank.*

📄 Steinberg (2010) A Theory of Transformation Monoids: Combinatorics and Representation Theory https://www.combinatorics.org/ojs/index.php/eljc/article/view/v17i1r164

^ rank and the minimal ideal

Run an automaton on all its states at once and the letters act as maps; the maps they generate form its transformation monoid. Steinberg sets out a structure theory for these monoids in the spirit of permutation group theory, with the Černý conjecture in the background.

Each element has a rank, the size of its image. The elements of least rank r form the minimal ideal, and an idempotent e of rank r carries a permutation group G_e on the r points of its image. Synchronizing automata are exactly the case r = 1.

^ primitivity and orbitals

Primitive: no nontrivial equivalence of states is kept. Higman showed a group is primitive iff its orbital graphs are connected; Steinberg defines monoid orbitals, minimal orbits on pairs, and shows a transitive monoid is primitive iff each nontrivial one is weakly connected.

Orbitals behave unlike the group case. The identity together with all constant maps on n points has n² − n + 1 of them, more than there are points, and when a transitive monoid is aperiodic every nontrivial orbital digraph is acyclic, as Trahtman observed.

^ the linear side

Linearise: the states span a module KΩ. In characteristic zero a transitive KΩ is semisimple only when M is a group. Theorem 9.7 computes its projective cover, induced from the image of a minimal idempotent, and the top's multiplicities mᵢ satisfy Σmᵢ² = rank of (Ωe, G_e).

^ random letters

Now drive the states with random letters drawn from μ. If they generate a transitive monoid the walk has a stationary law π, and Theorem 10.4 says every kernel class of every minimal-rank element carries π-mass exactly 1/r.

On the left automaton the stationary law is (10, 27, 5, 20, 8, 16)/86. The word aaa has minimal rank 2 and splits the states {1, 3, 4, 5} | {2, 6}: four against two, yet 43/86 of the mass on each side.

![Two six-state automata with letters a (blue arrows) and b (orange arrows), each state drawn as a disc whose area is its stationary probability under the random walk that applies a or b with probability ½. Left, a non-Eulerian automaton, a: 1→2, 2→4, 3→6, 4→2, 5→2, 6→5 and b: 1→3, 2→6, 3→4, 4→1, 5→4, 6→2, with in-degrees 1, 4, 1, 3, 1, 2 and stationary law (10, 27, 5, 20, 8, 16)/86; states 1, 3, 4, 5 are green and 2, 6 purple, the kernel of the minimal-rank word aaa, sizes 4 and 2 but masses 43/86 each. Right, an Eulerian automaton, a: 1→6, 2→5, 3→2, 4→5, 5→4, 6→1 and b: 1→6, 2→3, 3→4, 4→3, 5→1, 6→2, every state of in-degree 2, equal discs, coloured by the kernel of bbba: {1, 2, 4} and {3, 5, 6}.](../../assets/transformation-monoids/fig_01.png)
*Two six-state automata with letters a (blue arrows) and b (orange arrows), each state drawn as a disc whose area is its stationary probability under the random walk that applies a or b with probability ½. Left, a non-Eulerian automaton, a: 1→2, 2→4, 3→6, 4→2, 5→2, 6→5 and b: 1→3, 2→6, 3→4, 4→1, 5→4, 6→2, with in-degrees 1, 4, 1, 3, 1, 2 and stationary law (10, 27, 5, 20, 8, 16)/86; states 1, 3, 4, 5 are green and 2, 6 purple, the kernel of the minimal-rank word aaa, sizes 4 and 2 but masses 43/86 each. Right, an Eulerian automaton, a: 1→6, 2→5, 3→2, 4→5, 5→4, 6→1 and b: 1→6, 2→3, 3→4, 4→3, 5→1, 6→2, every state of in-degree 2, equal discs, coloured by the kernel of bbba: {1, 2, 4} and {3, 5, 6}.*

If every state has total in-degree |A| over the letters, the walk is doubly stochastic, π is uniform, and kernel classes have equal size: Theorem 10.7, extending P. Neumann's lemma for a transitive group of units. On the right, bbba splits the states 3 + 3.

A sample of 300 strongly connected two-letter automata on six states with minimal rank at least 2: all 300 Eulerian ones have uniform kernels, 3 + 3 or 2 + 2 + 2. Of 300 non-Eulerian ones, 100 do not, splitting as 4 + 2, 3 + 2 + 1 and so on.

![A bar chart over kernel shapes of minimal-rank elements, for 300 Eulerian and 300 non-Eulerian random strongly connected two-letter automata on 6 states with minimal rank at least 2. Eulerian: 3+3 in 180, 2+2+2 in 120, nothing else. Not Eulerian: 3+3 in 188, 4+2 in 50, 3+2+1 in 17, 2+2+1+1 in 17, 2+1+1+1+1 in 12, 2+2+2 in 12, 3+1+1+1 in 1, and both 3+3 and 4+2 within the same monoid in 3.](../../assets/transformation-monoids/fig_02.png)
*A bar chart over kernel shapes of minimal-rank elements, for 300 Eulerian and 300 non-Eulerian random strongly connected two-letter automata on 6 states with minimal rank at least 2. Eulerian: 3+3 in 180, 2+2+2 in 120, nothing else. Not Eulerian: 3+3 in 188, 4+2 in 50, 3+2+1 in 17, 2+2+1+1 in 17, 2+1+1+1+1 in 12, 2+2+2 in 12, 3+1+1+1 in 1, and both 3+3 and 4+2 within the same monoid in 3.*

^ consequences

Equal classes force r to divide n, so on a prime number of states an Eulerian automaton is a permutation group or synchronizes. Random Eulerian automata on 5 to 11 states agree: ranks 2 and 3 appear on 6 states, 2 and 4 on 8, 5 on 10, and nothing above 1 on 5, 7 or 11.

![A scatter of minimal rank against number of states n from 5 to 11, for 2000 random Eulerian two-letter automata at each n (excluding permutation groups). Every automaton on 5, 7 and 11 states has minimal rank 1. On 6 states: 1887 of rank 1, 67 of rank 2, 46 of rank 3; on 8: 1990, 7 of rank 2, 3 of rank 4; on 9: 1999 and 1 of rank 3; on 10: 1997, 2 of rank 2, 1 of rank 5. Every rank divides n.](../../assets/transformation-monoids/fig_03.png)
*A scatter of minimal rank against number of states n from 5 to 11, for 2000 random Eulerian two-letter automata at each n (excluding permutation groups). Every automaton on 5, 7 and 11 states has minimal rank 1. On 6 states: 1887 of rank 1, 67 of rank 2, 46 of rank 3; on 8: 1990, 7 of rank 2, 3 of rank 4; on 9: 1999 and 1 of rank 3; on 10: 1997, 2 of rank 2, 1 of rank 5. Every rank divides n.*

The same double counting gives a Burnside-type lemma: the μ-average of the π-mass of fixed points equals the π-average of the μ-mass of stabilisers. Over the full transformation monoid, uniformly, a map has on average exactly one fixed point.
