---
title: "Resolutions of Convex Geometries"
authors:
  - Domenico Cantone
  - Jean-Paul Doignon
  - Alfio Giarlotta
  - Stephen Watson
year: 2021
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p26
posted: 2026-12-12 19:45
tw:
bsky:
---

![Title and abstract of Resolutions of Convex Geometries, by Domenico Cantone, Jean-Paul Doignon, Alfio Giarlotta and Stephen Watson (2021).

Resolutions of Convex Geometries

Domenico Cantone
Department of Mathematics and Computer Science
University of Catania
Catania, Italy

Jean-Paul Doignon
Department of Mathematics
Université Libre de Bruxelles
Brussels, Belgium

Alfio Giarlotta
Department of Economics and Business
University of Catania
Catania, Italy

Stephen Watson
Department of Mathematics and Statistics
York University
Toronto, Canada

Submitted: Mar 23, 2021; Accepted: Sep 25, 2021; Published: Nov 19, 2021
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

Convex geometries (Edelman and Jamison, 1985) are finite combinatorial structures dual to union-closed antimatroids or learning spaces. We define an operation of resolution for convex geometries, which replaces each element of a base convex geometry by a fiber convex geometry. Contrary to what happens for similar constructions—compounds of hypergraphs, as in Chein, Habib and Maurer (1981), and compositions of set systems, as in Möhring and Radermacher (1984)—, resolutions of convex geometries always yield a convex geometry.

We investigate resolutions of special convex geometries: ordinal and affine. A resolution of ordinal convex geometries is again ordinal, but a resolution of affine convex geometries may fail to be affine. A notion of primitivity, which generalize the corresponding notion for posets, arises from resolutions: a convex geometry is primitive if it is not a resolution of smaller ones. We obtain a characterization of affine convex geometries that are primitive, and compute the number of primitive convex geometries on at most four elements. Several open problems are listed.
Mathematics Subject Classifications: 05B25, 06A07, 52A01](../../assets/resolutions-convex-geometries/abstract.png)
*Title and abstract of Resolutions of Convex Geometries, by Domenico Cantone, Jean-Paul Doignon, Alfio Giarlotta and Stephen Watson (2021).

Resolutions of Convex Geometries

Domenico Cantone
Department of Mathematics and Computer Science
University of Catania
Catania, Italy

Jean-Paul Doignon
Department of Mathematics
Université Libre de Bruxelles
Brussels, Belgium

Alfio Giarlotta
Department of Economics and Business
University of Catania
Catania, Italy

Stephen Watson
Department of Mathematics and Statistics
York University
Toronto, Canada

Submitted: Mar 23, 2021; Accepted: Sep 25, 2021; Published: Nov 19, 2021
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

Convex geometries (Edelman and Jamison, 1985) are finite combinatorial structures dual to union-closed antimatroids or learning spaces. We define an operation of resolution for convex geometries, which replaces each element of a base convex geometry by a fiber convex geometry. Contrary to what happens for similar constructions—compounds of hypergraphs, as in Chein, Habib and Maurer (1981), and compositions of set systems, as in Möhring and Radermacher (1984)—, resolutions of convex geometries always yield a convex geometry.

We investigate resolutions of special convex geometries: ordinal and affine. A resolution of ordinal convex geometries is again ordinal, but a resolution of affine convex geometries may fail to be affine. A notion of primitivity, which generalize the corresponding notion for posets, arises from resolutions: a convex geometry is primitive if it is not a resolution of smaller ones. We obtain a characterization of affine convex geometries that are primitive, and compute the number of primitive convex geometries on at most four elements. Several open problems are listed.
Mathematics Subject Classifications: 05B25, 06A07, 52A01*

📄 Cantone et al. (2021) Resolutions of Convex Geometries https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p26

^ convex geometries

A convex geometry is a family of convex subsets of a finite set: it contains ∅ and the whole set, is closed under intersection, and every convex set but the whole grows by some single point into another. Sources: point sets in space, and down-sets of posets.

On three points there are six up to relabelling. Five are the down-sets of a poset. The sixth is three points on a line: every subset is convex except the two ends without the middle. It will turn out to be the only one that cannot be built from smaller pieces.

![Six Hasse diagrams of the subsets of {x, y, z} with the convex sets filled, one per convex geometry up to relabelling. G1: ∅, x, xy, xyz, the ideals of the chain x < y < z. G2: adds y, the ideals of x < z, y < z. G3: ∅, x, xy, xz, xyz, the ideals of x < y, x < z. G4: ∅, x, y, xy, xz, xyz, the ideals of x < z with y apart. G5, in red and marked primitive: every subset except yz, three collinear points with x between. G6: all subsets, three points in general position.](../../assets/resolutions-convex-geometries/fig_01.png)
*Six Hasse diagrams of the subsets of {x, y, z} with the convex sets filled, one per convex geometry up to relabelling. G1: ∅, x, xy, xyz, the ideals of the chain x < y < z. G2: adds y, the ideals of x < z, y < z. G3: ∅, x, xy, xz, xyz, the ideals of x < y, x < z. G4: ∅, x, y, xy, xz, xyz, the ideals of x < z with y apart. G5, in red and marked primitive: every subset except yz, three collinear points with x between. G6: all subsets, three points in general position.*

^ resolutions

A resolution replaces each point x of a base geometry by a fiber geometry on its own set Yₓ, like substitution of posets. A subset A of the union is convex when (R1) its shadow π(A) is convex in the base and (R2) each piece A ∩ Yₓ is convex in its fiber, plus one more rule.

(R3): over each point of the shadow that is not extreme in it, A must take the whole fiber. Without (R3), as in older compositions of set systems, intersections can fall out of the family. With it, Theorem 21: every resolution of convex geometries is a convex geometry.

![Left, a base on {1, 2} with convex sets ∅, 1 and 12, where 2 is extreme in {1, 2} and 1 is not; fiber Y₁ = {a₁, b₁} with all subsets convex and fiber Y₂ = {a₂}. Middle, the composition using rules (R1) and (R2) only: ∅, a₁, b₁, a₁a₂, a₁b₁, a₂b₁, a₁a₂b₁, which is not closed under intersection, since {a₁a₂} ∩ {b₁a₂} = {a₂} is missing. Right, the resolution, adding (R3) so Y₁ is taken whole when 1 is not extreme in the shadow: ∅, a₁, b₁, a₁b₁, a₁a₂b₁, five sets forming a convex geometry, as Theorem 21 guarantees.](../../assets/resolutions-convex-geometries/fig_02.png)
*Left, a base on {1, 2} with convex sets ∅, 1 and 12, where 2 is extreme in {1, 2} and 1 is not; fiber Y₁ = {a₁, b₁} with all subsets convex and fiber Y₂ = {a₂}. Middle, the composition using rules (R1) and (R2) only: ∅, a₁, b₁, a₁a₂, a₁b₁, a₂b₁, a₁a₂b₁, which is not closed under intersection, since {a₁a₂} ∩ {b₁a₂} = {a₂} is missing. Right, the resolution, adding (R3) so Y₁ is taken whole when 1 is not extreme in the shadow: ∅, a₁, b₁, a₁b₁, a₁a₂b₁, five sets forming a convex geometry, as Theorem 21 guarantees.*

Geometrically: four plane points with c on segment bd. Shrink the segment to one point and the base is two free points, with the segment's own geometry as a fiber. Resolving gives back the plane convex sets exactly: all 16 subsets except bd and abd.

![Left, four points in the plane: a above, and b, c, d on a horizontal segment with c between b and d. Middle, the segment S = {b, c, d} shrunk to one point: the base has two points, 1 for a and 2 for S, with every subset convex, and the fiber over 2 is all subsets of {b, c, d} except {b, d}; no base point is non-extreme, so (R3) never applies. Right, the 14 convex sets, the same whether computed from planar hulls or from the resolution: every subset except bd and abd, whose hulls contain c.](../../assets/resolutions-convex-geometries/fig_03.png)
*Left, four points in the plane: a above, and b, c, d on a horizontal segment with c between b and d. Middle, the segment S = {b, c, d} shrunk to one point: the base has two points, 1 for a and 2 for S, with every subset convex, and the fiber over 2 is all subsets of {b, c, d} except {b, d}; no base point is non-extreme, so (R3) never applies. Right, the 14 convex sets, the same whether computed from planar hulls or from the resolution: every subset except bd and abd, whose hulls contain c.*

^ primitive geometries

A geometry is primitive if it is not a resolution of smaller ones. Theorem 26 decides whether a set S can be a fiber from the convex sets alone: (S1) removing S from a convex set not containing all of it leaves it convex; (S2) S-parts can be swapped between convex sets.

Precisely, (S2): if G meets S and G ∖ S is convex, then (G ∖ S) ∪ (H ∩ S) is convex for every convex H. Over all geometries on 3 and 4 points this test agreed, subset by subset, with directly rebuilding each geometry as a resolution, and gave 1 of 6 and 12 of 34 primitive.

![A table of brute-force counts of convex geometries. On 3 points: 22 labelled, 6 up to relabelling, 1 primitive, 5 ordinal, 0 both ordinal and primitive. On 4 points: 485 labelled, 34 up to relabelling, 12 primitive, 16 ordinal, 1 both ordinal and primitive, the N poset. A note says primitivity was tested twice, by Theorem 26 and by trying to rebuild each geometry as a resolution with each subset as fiber; the two agree everywhere and the counts match Proposition 56.](../../assets/resolutions-convex-geometries/fig_04.png)
*A table of brute-force counts of convex geometries. On 3 points: 22 labelled, 6 up to relabelling, 1 primitive, 5 ordinal, 0 both ordinal and primitive. On 4 points: 485 labelled, 34 up to relabelling, 12 primitive, 16 ordinal, 1 both ordinal and primitive, the N poset. A note says primitivity was tested twice, by Theorem 26 and by trying to rebuild each geometry as a resolution with each subset as fiber; the two agree everywhere and the counts match Proposition 56.*

^ ordinal and affine

Ordinal geometries are stable both ways: a resolution is ordinal exactly when its base and fibers are, and it then is the substitution of their posets. So an ordinal geometry is primitive exactly when its poset is; on 4 points only the N poset, a < c, a < d, b < d, is.

Affine geometries, from real point sets, are stable only one way. An affine resolution has affine base and fibers, and only extreme base points can carry fibers bigger than a point. But resolving affine pieces can produce a geometry no point set realises.

Take a line 1–2–3 and replace the middle point by two free points b, c, with a over 1 and d over 3. Then b and c both lie in the hull of {a, d}, yet neither lies in the hull of a and the other. On a real segment from a to d, whichever is nearer a sits between a and the other.

^ open questions

Open: a geometric description of which point sets give primitive affine geometries and which subsets are shrinkable, a faster primitivity test, and whether almost all convex geometries are primitive as the ground set grows. So far: 1 of 6, then 12 of 34.
