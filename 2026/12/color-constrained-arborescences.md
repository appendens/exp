---
title: "Color-Constrained Arborescences in Edge-Colored Digraphs"
authors:
  - P. S. Ardra
  - Jasine Babu
  - R. Krithika
  - Deepak Rajendraprasad
year: 2026
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i1p34
posted: 2026-12-12 20:36
tw:
bsky:
---

![Title and abstract of Color-Constrained Arborescences in Edge-Colored Digraphs, by P. S. Ardra, Jasine Babu, R. Krithika and Deepak Rajendraprasad (2026).

Color-Constrained Arborescences in
Edge-Colored Digraphs
P. S. Ardra
Jasine Babu
R. Krithika
Deepak Rajendraprasad
Submitted: Aug 4, 2025; Accepted: Feb 5, 2026; Published: Feb 27, 2026
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

Consider a multigraph G whose edges are colored from [q] (q-colored graph) and α = (α₁, …, α_q) ∈ ℕ^q (color-constraint). A subgraph H of G is called α-colored if H has exactly αᵢ edges of color i for each i ∈ [q]. In this paper, we focus on α-colored arborescences (spanning out-trees) in q-colored multidigraphs. We study the decision, counting and search versions of this problem. It is known that the decision and search problems are polynomial-time solvable when q = 2 [Barahona and Pulleyblank, Discret. Appl. Math. 1987] and that the decision problem is NP-complete when q is arbitrary [Ardra et al., arXiv 2024]. However the complexity status of the problem for fixed q was open for q > 2.

We solve this problem using an algebraic approach. Given a q-colored digraph G and a vertex s in G, we construct a symbolic matrix in q − 1 indeterminates such that the number of α-colored arborescences in G rooted at s for all color-constraints α ∈ ℕ^q can be read from its determinant polynomial. This result extends Tutte's matrix-tree theorem and gives a polynomial-time algorithm for the counting and decision problems for fixed q. We use it to design an algorithm that finds an α-colored arborescence when one exists. We also study the weighted variant of the problem and give a polynomial-time algorithm (when q is fixed and weights are polynomially bounded) which finds a minimum weight solution.
Mathematics Subject Classifications: 05C88, 05C89](../../assets/color-constrained-arborescences/abstract.png)
*Title and abstract of Color-Constrained Arborescences in Edge-Colored Digraphs, by P. S. Ardra, Jasine Babu, R. Krithika and Deepak Rajendraprasad (2026).

Color-Constrained Arborescences in
Edge-Colored Digraphs
P. S. Ardra
Jasine Babu
R. Krithika
Deepak Rajendraprasad
Submitted: Aug 4, 2025; Accepted: Feb 5, 2026; Published: Feb 27, 2026
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

Consider a multigraph G whose edges are colored from [q] (q-colored graph) and α = (α₁, …, α_q) ∈ ℕ^q (color-constraint). A subgraph H of G is called α-colored if H has exactly αᵢ edges of color i for each i ∈ [q]. In this paper, we focus on α-colored arborescences (spanning out-trees) in q-colored multidigraphs. We study the decision, counting and search versions of this problem. It is known that the decision and search problems are polynomial-time solvable when q = 2 [Barahona and Pulleyblank, Discret. Appl. Math. 1987] and that the decision problem is NP-complete when q is arbitrary [Ardra et al., arXiv 2024]. However the complexity status of the problem for fixed q was open for q > 2.

We solve this problem using an algebraic approach. Given a q-colored digraph G and a vertex s in G, we construct a symbolic matrix in q − 1 indeterminates such that the number of α-colored arborescences in G rooted at s for all color-constraints α ∈ ℕ^q can be read from its determinant polynomial. This result extends Tutte's matrix-tree theorem and gives a polynomial-time algorithm for the counting and decision problems for fixed q. We use it to design an algorithm that finds an α-colored arborescence when one exists. We also study the weighted variant of the problem and give a polynomial-time algorithm (when q is fixed and weights are polynomially bounded) which finds a minimum weight solution.
Mathematics Subject Classifications: 05C88, 05C89*

📄 Ardra et al. (2026) Color-Constrained Arborescences in Edge-Colored Digraphs https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i1p34

^ the problem

Colour the edges of a directed graph with q colours and fix a root s. A spanning out-tree from s gives every other vertex one incoming edge, with everything reachable from s. Prescribe its count of each colour: does such a tree exist, how many are there, and can we find one?

For two colours this was solved in 1987 by Barahona and Pulleyblank. With unboundedly many colours, the decision problem is NP-complete (Ardra et al., 2024), via directed Hamiltonian paths. Fixed q ≥ 3 stayed open. This paper settles it: polynomial time.

To see why many colours hurt, colour each edge by its tail vertex. Ask for exactly one edge of each colour except that of a chosen vertex t. Every vertex but t then sends out exactly one tree edge, and t none: the tree is a Hamiltonian path from s to t.

^ counting by determinant

The tool is Tutte's matrix-tree theorem. Put the number of edges into v on the diagonal, minus the number of edges u → v at (v, u), and delete the root's row and column. The determinant counts out-trees: each term picks an in-edge per vertex, and choices closing a cycle cancel.

Count each edge as a variable for its colour, x₁ to x_(q−1), with the last colour worth 1. The determinant becomes a polynomial, and the coefficient of x₁^α₁ ⋯ x_(q−1)^α_(q−1) counts trees with those colour counts. The last colour is redundant: every tree has n − 1 edges.

![Left, a digraph on vertices 0 to 3 with root 0 and nine coloured edges: red 0→1, 2→3, 3→2; blue 1→2, 2→1, 0→2, 3→0; black 2→0, 1→3. Right, its Laplacian by in-edges with the root's row and column deleted, rows and columns 1, 2, 3: (x + y, −y, 0; −y, x + 2y, −x; −1, −x, x + 1), where the diagonal holds the colour variables of the edges into each vertex and entry (v, u) is minus the edges u → v. Its determinant is y² + 2xy + xy² + x² + 2x²y, and the coefficient of xᵃyᵇ is the number of spanning out-trees from 0 with a red and b blue edges. Black needs no variable, because every tree has 3 edges and so 3 − a − b black ones. A note in green says the 7 trees found by brute force give (0,2): 1, (1,1): 2, (1,2): 1, (2,0): 1, (2,1): 2, exactly the coefficients.](../../assets/color-constrained-arborescences/fig_01.png)
*Left, a digraph on vertices 0 to 3 with root 0 and nine coloured edges: red 0→1, 2→3, 3→2; blue 1→2, 2→1, 0→2, 3→0; black 2→0, 1→3. Right, its Laplacian by in-edges with the root's row and column deleted, rows and columns 1, 2, 3: (x + y, −y, 0; −y, x + 2y, −x; −1, −x, x + 1), where the diagonal holds the colour variables of the edges into each vertex and entry (v, u) is minus the edges u → v. Its determinant is y² + 2xy + xy² + x² + 2x²y, and the coefficient of xᵃyᵇ is the number of spanning out-trees from 0 with a red and b blue edges. Black needs no variable, because every tree has 3 edges and so 3 − a − b black ones. A note in green says the 7 trees found by brute force give (0,2): 1, (1,1): 2, (1,2): 1, (2,0): 1, (2,1): 2, exactly the coefficients.*

A small case: 4 vertices, 9 edges in red (x), blue (y) and black (1). The determinant is y² + 2xy + xy² + x² + 2x²y. Listing all 7 out-trees from 0 by brute force matches it, monomial by monomial: two trees with one edge of each colour, two with two reds and a blue, and so on.

![Seven small copies of the digraph, each with one spanning out-tree from vertex 0 drawn bold and the other edges faint, grouped by monomial. y²: 0→2 blue, 2→1 blue, 1→3 black. xy, twice: 0→1 red, 1→2 blue, 1→3 black; and 0→1 red, 0→2 blue, 1→3 black. xy²: 0→2 blue, 2→1 blue, 2→3 red. x²: 0→1 red, 1→3 black, 3→2 red. x²y, twice: 0→1 red, 1→2 blue, 2→3 red; and 0→1 red, 0→2 blue, 2→3 red.](../../assets/color-constrained-arborescences/fig_02.png)
*Seven small copies of the digraph, each with one spanning out-tree from vertex 0 drawn bold and the other edges faint, grouped by monomial. y²: 0→2 blue, 2→1 blue, 1→3 black. xy, twice: 0→1 red, 1→2 blue, 1→3 black; and 0→1 red, 0→2 blue, 1→3 black. xy²: 0→2 blue, 2→1 blue, 2→3 red. x²: 0→1 red, 1→3 black, 3→2 red. x²y, twice: 0→1 red, 1→2 blue, 2→3 red; and 0→1 red, 0→2 blue, 2→3 red.*

^ counting, finding, weighing

Counting is interpolation: each variable has degree below n, so at most n^(q−1) coefficients, recovered from that many numerical determinants. Cost: Õ(2^q · n^(q+3)), polynomial for each fixed q and exponential in q, as hardness demands. Whether q can leave the exponent is open.

Finding a tree uses the counter as an oracle. Go through the edges once, deleting e whenever the graph without e still has a tree with the right colours. Whatever survives is such a tree, and nothing more: any extra edge would have been deletable when its turn came.

![Ten panels tracing the search by deletion for one red and one blue edge. Edges are tested in the order 0→1, 1→2, 2→0, 0→2, 2→3, 3→0, 1→3, 3→2, 2→1; each panel shows the current graph with the tested edge thick, dashed when it is removed. Removing 0→1, 0→2 or 1→3 would leave the coefficient of xy at 0, so those three are kept; for each of the other six the coefficient stays at 1 and the edge is deleted. The last panel shows what is left: 0→1 red, 0→2 blue and 1→3 black, an out-tree with one edge of each colour.](../../assets/color-constrained-arborescences/fig_03.png)
*Ten panels tracing the search by deletion for one red and one blue edge. Edges are tested in the order 0→1, 1→2, 2→0, 0→2, 2→3, 3→0, 1→3, 3→2, 2→1; each panel shows the current graph with the tested edge thick, dashed when it is removed. Removing 0→1, 0→2 or 1→3 would leave the coefficient of xy at 0, so those three are kept; for each of the other six the coefficient stays at 1 and the edge is deleted. The last panel shows what is left: 0→1 red, 0→2 blue and 1→3 black, an out-tree with one edge of each colour.*

Weights enter as exponents. Give an edge of weight w the value rʷ, r a prime above the edge count, so the coefficient becomes Σ_T r^w(T). The least weight is the highest power of r dividing it, unless the number of cheapest trees is a multiple of r; a few primes cover that.

In the example, weigh 0→1 at 3, 0→2 at 2, and 1→2 and 1→3 at 1, and take r = 11. The coefficient of xy is then 1,932,612 = 11⁵ + 11⁶: its two trees weigh 5 and 6, and 11⁵ is the largest power of 11 that divides it.

^ Eulerian circuits

Reverse every edge and the same determinant counts trees pointing into the root. In an Eulerian digraph those are last-exit trees: by the BEST theorem, each is the last-exit tree of ∏(outdeg v − 1)! Eulerian circuits. So the polynomial also sorts circuits by last-exit colours.

![Left, the digraph with the steps of one Eulerian circuit numbered: 0→1, 1→2, 2→0, 0→2, 2→3, 3→2, 2→1, 1→3, 3→0. The last exit from each of 1, 2 and 3 is drawn bold: 1→3 (step 8, black), 2→1 (step 7, blue) and 3→0 (step 9, blue), a tree pointing into 0. Right, the BEST theorem: each in-tree is the last-exit tree of ∏(outdeg(v) − 1)! = 1!·1!·2!·1! = 2 circuits, with 14 circuits in all when the first edge 0→1 is fixed, found by brute force. A table by monomial of the reversed-graph determinant x + y + 2xy + 2y² + xy² lists in-trees and circuits sorted by last-exit colours: y: 1 and 2; y²: 2 and 4; x: 1 and 2; xy: 2 and 4; xy²: 1 and 2; total 7 and 14, each row exactly double.](../../assets/color-constrained-arborescences/fig_04.png)
*Left, the digraph with the steps of one Eulerian circuit numbered: 0→1, 1→2, 2→0, 0→2, 2→3, 3→2, 2→1, 1→3, 3→0. The last exit from each of 1, 2 and 3 is drawn bold: 1→3 (step 8, black), 2→1 (step 7, blue) and 3→0 (step 9, blue), a tree pointing into 0. Right, the BEST theorem: each in-tree is the last-exit tree of ∏(outdeg(v) − 1)! = 1!·1!·2!·1! = 2 circuits, with 14 circuits in all when the first edge 0→1 is fixed, found by brute force. A table by monomial of the reversed-graph determinant x + y + 2xy + 2y² + xy² lists in-trees and circuits sorted by last-exit colours: y: 1 and 2; y²: 2 and 4; x: 1 and 2; xy: 2 and 4; xy²: 1 and 2; total 7 and 14, each row exactly double.*

The example graph is Eulerian. With the first step fixed, it has 14 circuits, 2 per in-tree, and sorting them by last-exit colours doubles every coefficient of x + y + 2xy + 2y² + xy². Only the last exits are constrained; the colours of the rest of a circuit are untouched.

^ loose ends

The undirected version, from Kirchhoff's theorem, works the same way. One puzzle: exact perfect matching in bipartite graphs also reduces to intersecting three matroids, yet has only a randomised polynomial algorithm, while coloured arborescences now have a deterministic one.
