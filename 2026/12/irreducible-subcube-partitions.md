---
title: "Irreducible Subcube Partitions"
authors:
  - Yuval Filmus
  - Edward A. Hirsch
  - Sascha Kurz
  - Ferdinand Ihringer
  - Artur Riazanov
  - Alexander V. Smal
  - Marc Vinyals
year: 2023
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v30i3p29
posted: 2026-12-12 20:17
tw:
bsky:
---

![Title and abstract of Irreducible Subcube Partitions, by Yuval Filmus, Edward A. Hirsch, Sascha Kurz, Ferdinand Ihringer, Artur Riazanov, Alexander V. Smal and Marc Vinyals (2023).

Irreducible Subcube Partitions
Yuval Filmus
Edward A. Hirsch
Sascha Kurz
Ferdinand Ihringer
Artur Riazanov
Alexander V. Smal
Marc Vinyals
Submitted: Feb 9, 2023; Accepted: Aug 17, 2023; Published: Sep 8, 2023
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

A subcube partition is a partition of the Boolean cube {0, 1}ⁿ into subcubes. A subcube partition is irreducible if the only sub-partitions whose union is a subcube are singletons and the entire partition. A subcube partition is tight if it “mentions” all coordinates.

We study extremal properties of tight irreducible subcube partitions: minimal size, minimal weight, maximal number of points, maximal size, and maximal minimum dimension. We also consider the existence of homogeneous tight irreducible subcube partitions, in which all subcubes have the same dimensions. We additionally study subcube partitions of {0, …, q − 1}ⁿ, and partitions of 𝔽₂ⁿ into affine subspaces, in both cases focusing on the minimal size.

Our constructions and computer experiments lead to several conjectures on the extremal values of the aforementioned properties.](../../assets/irreducible-subcube-partitions/abstract.png)
*Title and abstract of Irreducible Subcube Partitions, by Yuval Filmus, Edward A. Hirsch, Sascha Kurz, Ferdinand Ihringer, Artur Riazanov, Alexander V. Smal and Marc Vinyals (2023).

Irreducible Subcube Partitions
Yuval Filmus
Edward A. Hirsch
Sascha Kurz
Ferdinand Ihringer
Artur Riazanov
Alexander V. Smal
Marc Vinyals
Submitted: Feb 9, 2023; Accepted: Aug 17, 2023; Published: Sep 8, 2023
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

A subcube partition is a partition of the Boolean cube {0, 1}ⁿ into subcubes. A subcube partition is irreducible if the only sub-partitions whose union is a subcube are singletons and the entire partition. A subcube partition is tight if it “mentions” all coordinates.

We study extremal properties of tight irreducible subcube partitions: minimal size, minimal weight, maximal number of points, maximal size, and maximal minimum dimension. We also consider the existence of homogeneous tight irreducible subcube partitions, in which all subcubes have the same dimensions. We additionally study subcube partitions of {0, …, q − 1}ⁿ, and partitions of 𝔽₂ⁿ into affine subspaces, in both cases focusing on the minimal size.

Our constructions and computer experiments lead to several conjectures on the extremal values of the aforementioned properties.*

📄 Filmus et al. (2023) Irreducible Subcube Partitions https://www.combinatorics.org/ojs/index.php/eljc/article/view/v30i3p29

^ subcube partitions

A subcube of {0,1}ⁿ is a string of 0, 1 and ∗: fixed coordinates and free ones, so 1∗0 = {100, 110}. A subcube partition cuts the cube into disjoint subcubes. These are the leaves of decision trees, disjoint DNFs, and CNFs in which each assignment falsifies exactly one clause.

It is irreducible if no subfamily of two or more pieces, short of the whole, has a subcube as its union, and tight if every coordinate is fixed by some piece. Decision trees with three or more leaves always reduce: two sibling leaves merge into their parent.

On the 3-cube: 000, ∗01, 1∗0, 01∗, 111. Each piece is stuck: the smallest subcube around any two of them meets a third. Running through all 154 subcube partitions of the 3-cube finds 8 tight irreducible ones, and they form a single orbit under the cube's symmetries.

![Two Karnaugh maps of the 3-cube, rows the first bit and columns the last two bits in Gray order, each cell coloured by the piece containing it. Left, the only tight irreducible partition of the 3-cube up to symmetry: 000, ∗01 (cells 001 and 101), 1∗0 (100 and 110), 01∗ (011 and 010), 111. Right, a reducible partition 000, 001, 01∗, 1∗∗, where 000 and 001 together form the subcube 00∗.](../../assets/irreducible-subcube-partitions/fig_01.png)
*Two Karnaugh maps of the 3-cube, rows the first bit and columns the last two bits in Gray order, each cell coloured by the piece containing it. Left, the only tight irreducible partition of the 3-cube up to symmetry: 000, ∗01 (cells 001 and 101), 1∗0 (100 and 110), 01∗ (011 and 010), 111. Right, a reducible partition 000, 001, 01∗, 1∗∗, where 000 and 001 together form the subcube 00∗.*

^ small cubes

Irreducibility is checkable in polynomial time. From each pair of pieces, take the smallest subcube containing them, absorb every piece it touches, and repeat. The partition is reducible exactly when some pair stops before swallowing everything.

![Three Karnaugh maps of the irreducibility test on 000, ∗01, 1∗0, 01∗, 111, starting from the pair 000, ∗01. Step 1: the family {000, ∗01} has smallest containing subcube ∗0∗, which also touches 1∗0. Step 2: {000, ∗01, 1∗0} has smallest containing subcube ∗∗∗. Step 3: all five pieces are absorbed. The caption says every other starting pair also swallows all five pieces, so no proper subfamily has a subcube as its union.](../../assets/irreducible-subcube-partitions/fig_02.png)
*Three Karnaugh maps of the irreducibility test on 000, ∗01, 1∗0, 01∗, 111, starting from the pair 000, ∗01. Step 1: the family {000, ∗01} has smallest containing subcube ∗0∗, which also touches 1∗0. Step 2: {000, ∗01, 1∗0} has smallest containing subcube ∗∗∗. Step 3: all five pieces are absorbed. The caption says every other starting pair also swallows all five pieces, so no proper subfamily has a subcube as its union.*

On the 4-cube, all 89,512 subcube partitions: 824 are tight and irreducible, falling into 5 classes up to symmetry, of sizes 7, 7, 8, 8 and 9. That fits the paper: least size 2n − 1 = 7, most 9, at most 2ⁿ⁻² = 4 single points, and a unique partition into edges.

![Five Karnaugh maps of the 4-cube, rows bits 1–2 and columns bits 3–4 in Gray order, showing all five tight irreducible partitions up to symmetry (824 labelled), found by enumerating all 89,512 subcube partitions. Size 7 (the minimum, 2n − 1): ∗1∗1, ∗100, 0∗10, 00∗1, 0000, 10∗∗, 1110. Size 7: ∗10∗, ∗111, 0∗10, 00∗1, 0000, 10∗∗, 1110. Size 8: ∗111, 0∗10, 00∗1, 0000, 010∗, 10∗∗, 11∗0, 1101. Size 8 with every piece an edge, the unique (4,3) homogeneous partition: ∗011, ∗100, 0∗10, 000∗, 01∗1, 1∗01, 10∗0, 111∗. Size 9, the maximum, with 4 single points (2ⁿ⁻²): ∗10∗, 0∗10, 00∗1, 0000, 0111, 1∗11, 10∗0, 1001, 1110.](../../assets/irreducible-subcube-partitions/fig_03.png)
*Five Karnaugh maps of the 4-cube, rows bits 1–2 and columns bits 3–4 in Gray order, showing all five tight irreducible partitions up to symmetry (824 labelled), found by enumerating all 89,512 subcube partitions. Size 7 (the minimum, 2n − 1): ∗1∗1, ∗100, 0∗10, 00∗1, 0000, 10∗∗, 1110. Size 7: ∗10∗, ∗111, 0∗10, 00∗1, 0000, 10∗∗, 1110. Size 8: ∗111, 0∗10, 00∗1, 0000, 010∗, 10∗∗, 11∗0, 1101. Size 8 with every piece an edge, the unique (4,3) homogeneous partition: ∗011, ∗100, 0∗10, 000∗, 01∗1, 1∗01, 10∗0, 111∗. Size 9, the maximum, with 4 single points (2ⁿ⁻²): ∗10∗, 0∗10, 00∗1, 0000, 0111, 1∗11, 10∗0, 1001, 1110.*

^ extremal sizes

Least size: the authors construct tight irreducible partitions with 2n − 1 pieces for every n ≥ 3, and computer searches find exactly 7, 9, 11, 13 for n = 4 to 7. They conjecture 2n − 1 is optimal; the proved lower bound is n + 3, via Tarsi's lemma on unsatisfiable CNFs.

Most pieces: conjecturally 5·2ⁿ⁻³ for n ≥ 5, constructed for every n except 4, against an upper bound near (16/3)·2ⁿ⁻³ from matchings in the cube. Most single points: conjecturally 2ⁿ⁻², which they attain. Largest minimum dimension: about n/2.

^ homogeneous and large

Homogeneous partitions, with every piece fixing k coordinates, are rare: none for k = 1 or 2, and only when k + 1 ≤ n ≤ 2k − 3. For k = 3 only n = 4 works, uniquely; for k = 4 only n = 6. A parity lemma drives this: pieces merging into a subcube pair off by parity.

Large families come from twisting and merging smaller ones: tight irreducible partitions of size Θ(n³) for odd n, and an older Lagarias–Shor family of Fibonacci size. Over {0, …, q − 1}ⁿ the conjectured least size is (n − 1)q(q − 1) + 1, proved for n = 3.

^ in logic

Read logically, an irreducible partition is an exact cover of all assignments by clause-falsifying sets with no shortcut: no group of clauses can be replaced by one. The paper leaves the extremal values open beyond small n.
