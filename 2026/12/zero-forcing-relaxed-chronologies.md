---
title: "New Structures and their Applications to Variants of Zero Forcing and Propagation Time"
authors:
  - Leslie Hogben
  - Mark Hunnell
  - Kevin Liu
  - Houston Schuerger
  - Ben Small
  - Yaqi Zhang
year: 2025
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i2p19
posted: 2026-12-12 19:49
tw:
bsky:
---

![Title and abstract of New Structures and their Applications to Variants of Zero Forcing and Propagation Time, by Leslie Hogben, Mark Hunnell, Kevin Liu, Houston Schuerger, Ben Small and Yaqi Zhang (2025).

New structures and their applications to
variants of zero forcing and propagation time
Leslie Hogben
Mark Hunnell
Kevin Liu
Houston Schuerger
Ben Small
Yaqi Zhang
Submitted: Jul 20, 2023; Accepted: Mar 7, 2025; Published: May 13, 2025
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

We introduce a generalization of the concept of a chronological list of forces, called a relaxed chronology. This concept is used to introduce a new way of formulating the zero forcing process, which we refer to as parallel increasing path covers. The combinatorial properties of parallel increasing path covers are utilized to identify bounds comparing standard zero forcing propagation time to positive semidefinite (PSD) propagation time. A set of paths within a set of PSD forcing trees, called a path bundle, is used to identify the PSD forcing analog of the reverse of a standard zero forcing set, as well as to draw a connection between PSD forcing and rigid linkage forcing.
Mathematics Subject Classifications: 05C57, 05C69, 05C70, 68R10](../../assets/zero-forcing-relaxed-chronologies/abstract.png)
*Title and abstract of New Structures and their Applications to Variants of Zero Forcing and Propagation Time, by Leslie Hogben, Mark Hunnell, Kevin Liu, Houston Schuerger, Ben Small and Yaqi Zhang (2025).

New structures and their applications to
variants of zero forcing and propagation time
Leslie Hogben
Mark Hunnell
Kevin Liu
Houston Schuerger
Ben Small
Yaqi Zhang
Submitted: Jul 20, 2023; Accepted: Mar 7, 2025; Published: May 13, 2025
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

We introduce a generalization of the concept of a chronological list of forces, called a relaxed chronology. This concept is used to introduce a new way of formulating the zero forcing process, which we refer to as parallel increasing path covers. The combinatorial properties of parallel increasing path covers are utilized to identify bounds comparing standard zero forcing propagation time to positive semidefinite (PSD) propagation time. A set of paths within a set of PSD forcing trees, called a path bundle, is used to identify the PSD forcing analog of the reverse of a standard zero forcing set, as well as to draw a connection between PSD forcing and rigid linkage forcing.
Mathematics Subject Classifications: 05C57, 05C69, 05C70, 68R10*

📄 Hogben et al. (2025) New Structures and their Applications to Variants of Zero Forcing and Propagation Time https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i2p19

^ forcing and its variants

Colour some vertices of a graph blue. A blue vertex with exactly one white neighbour forces it blue. The zero forcing number Z(G) is the size of the smallest starting set that turns everything blue; it bounds the nullity of matrices with G's pattern of nonzeros.

Propagation time counts rounds when every available force fires at once: pt(G, m) is the fewest rounds achievable from m starting vertices. On this 10-vertex graph Z(G) = 3, and {0, 1, 3} finishes in 5 rounds, the best possible with three.

![Six snapshots of zero forcing on a 10-vertex graph with edges 0–8, 1–5, 1–7, 1–8, 2–5, 2–6, 2–8, 3–7, 4–9, 5–6, 5–8, 5–9, 6–7, 7–8, 8–9, blue vertices filled and each step's forces drawn as red arrows. Start: B = {0, 1, 3}. Step 1: 0→8, 3→7. Step 2: 1→5, 7→6. Step 3: 6→2. Step 4: 5→9. Step 5: 9→4, and every vertex is blue.](../../assets/zero-forcing-relaxed-chronologies/fig_01.png)
*Six snapshots of zero forcing on a 10-vertex graph with edges 0–8, 1–5, 1–7, 1–8, 2–5, 2–6, 2–8, 3–7, 4–9, 5–6, 5–8, 5–9, 6–7, 7–8, 8–9, blue vertices filled and each step's forces drawn as red arrows. Start: B = {0, 1, 3}. Step 1: 0→8, 3→7. Step 2: 1→5, 7→6. Step 3: 6→2. Step 4: 5→9. Step 5: 9→4, and every vertex is blue.*

Positive semidefinite (PSD) forcing is more generous: u may force v if v is u's only white neighbour within one connected piece of the white vertices. One blue vertex can then force into several pieces at once. It bounds nullity for positive semidefinite matrices.

^ relaxed chronologies

The paper relaxes the schedule: a relaxed chronology fires any valid subset of forces at each step, even none. Each vertex forces at most once, so the forces form chains, disjoint paths covering the graph, one starting at each initial blue vertex.

Give each vertex the time block when it is the active end of its chain. Theorem: a path cover with such blocks comes from a relaxed chronology exactly when every edge between different paths joins vertices whose blocks overlap. So Z(G) is the fewest paths in such a cover.

![Left, the same graph with its three forcing chains drawn as thick coloured paths: 0 → 8, 1 → 5 → 9 → 4 and 3 → 7 → 6 → 2. Right, a timeline over steps 0 to 5 with one row per chain, each vertex a block for the times it is the active end of its chain: 0 at 0 and 8 from 1 to 5; 1 at 0–1, 5 at 2–3, 9 at 4, 4 at 5; 3 at 0, 7 at 1, 6 at 2, 2 from 3 to 5. The caption notes that every edge between chains joins vertices whose blocks overlap, which was checked.](../../assets/zero-forcing-relaxed-chronologies/fig_02.png)
*Left, the same graph with its three forcing chains drawn as thick coloured paths: 0 → 8, 1 → 5 → 9 → 4 and 3 → 7 → 6 → 2. Right, a timeline over steps 0 to 5 with one row per chain, each vertex a block for the times it is the active end of its chain: 0 at 0 and 8 from 1 to 5; 1 at 0–1, 5 at 2–3, 9 at 4, 4 at 5; 3 at 0, 7 at 1, 6 at 2, 2 from 3 to 5. The caption notes that every edge between chains joins vertices whose blocks overlap, which was checked.*

^ reversal and halving

Time runs backwards too. The terminus, the vertices that never force, is itself a forcing set, and the reversed chronology finishes in the same time. Here the terminus {2, 4, 8} also finishes in 5 rounds.

Main bound: for m ≥ Z(G), pt₊(G, m) ≤ ⌈pt(G, m)/2⌉. Take the vertices active at mid-time. No edge joins a vertex finished before it to one started after, so they cut the graph, and PSD forcing works both sides at once: forwards on one, the reversed chronology on the other.

On the 3 × 7 grid, standard forcing from a side column takes 6 rounds, PSD forcing from the middle column 3. On the 10-vertex graph, {2, 5, 8} are active at time 3 and PSD-force everything in 3. The grids P_s □ P_t with t ≤ 3 attain the bound (checked here for s ≤ 8).

![Four panels, each vertex labelled with the step at which it turns blue. Top left, the 3 × 7 grid under standard forcing from its left column: columns turn blue at steps 0 to 6, done in 6 steps. Bottom left, PSD forcing from the middle column, the one active at time 3: steps 3, 2, 1, 0, 1, 2, 3 across the columns, done in 3 steps. Top right, the 10-vertex graph under standard forcing from {0, 1, 3}: 5 steps. Bottom right, PSD forcing from {2, 5, 8}, the vertices active at time 3: 3 steps. The title explains that the vertices active at the middle time cut the graph, so PSD forcing runs both halves at once.](../../assets/zero-forcing-relaxed-chronologies/fig_03.png)
*Four panels, each vertex labelled with the step at which it turns blue. Top left, the 3 × 7 grid under standard forcing from its left column: columns turn blue at steps 0 to 6, done in 6 steps. Bottom left, PSD forcing from the middle column, the one active at time 3: steps 3, 2, 1, 0, 1, 2, 3 across the columns, done in 3 steps. Top right, the 10-vertex graph under standard forcing from {0, 1, 3}: 5 steps. Bottom right, PSD forcing from {2, 5, 8}, the vertices active at time 3: 3 steps. The title explains that the vertices active at the middle time cut the graph, so PSD forcing runs both halves at once.*

A random test: 400 connected graphs on 6 to 9 vertices, every m from Z(G) to n, 2,258 pairs. None breaks the bound, and most sit on it. The same halving holds for power domination, which first colours the whole neighbourhood of the starting set.

![A bubble chart of best PSD propagation time against best standard propagation time for 2,258 pairs (graph, m) from 400 random connected graphs on 6 to 9 vertices with every m from Z(G) to n, with the step line ⌈pt/2⌉ drawn. No point lies above the line. Counts: (0,0) 400; (1,1) 1079; (2,1) 413; (3,2) 120 and (3,1) 88; (4,2) 90 and (4,1) 16; (5,3) 12, (5,2) 22, (5,1) 3; (6,3) 5 and (6,2) 8; (7,4) 1 and (7,2) 1. Points on the line are green.](../../assets/zero-forcing-relaxed-chronologies/fig_04.png)
*A bubble chart of best PSD propagation time against best standard propagation time for 2,258 pairs (graph, m) from 400 random connected graphs on 6 to 9 vertices with every m from Z(G) to n, with the step line ⌈pt/2⌉ drawn. No point lies above the line. Counts: (0,0) 400; (1,1) 1079; (2,1) 413; (3,2) 120 and (3,1) 88; (4,2) 90 and (4,1) 16; (5,3) 12, (5,2) 22, (5,1) 3; (6,3) 5 and (6,2) 8; (7,4) 1 and (7,2) 1. Points on the line are green.*

^ trees and bundles

For PSD forcing, chains become forcing trees; path bundles, sets of paths inside them, give the PSD version of reversal and link it to rigid linkage forcing. Left open: skew forcing, the minor monotone floor, and cutting at several times to divide by more than 2.
