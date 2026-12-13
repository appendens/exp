![Title and abstract of What Convex Geometries Tell About Shattering-Extremal Systems, by Bogdan Chornomaz (2022).

What Convex Geometries Tell About
Shattering-Extremal Systems
Bogdan Chornomaz
Department of Mathematics
Vanderbilt University
U.S.A.

Submitted: Sep 24, 2021; Accepted: Jun 26, 2022; Published: Aug 12, 2022
© The author. Released under the CC BY license (International 4.0).

Abstract

We give a characterization of shattering-extremal set systems in terms of forbidden projections, in the spirit of Dietrich's characterization of antimatroids. Apart from that, we prove several metric and topological properties of such systems, which, however, do not amount to a characterization. The ideas for all these results come from the similar characterizations of antimatroids and convex geometries and due to the fact that both of them are special cases of shattering-extremal systems.
Mathematics Subject Classifications: 05D05, 05B35](../../assets/shattering-extremal-systems/abstract.png)
*Title and abstract of What Convex Geometries Tell About Shattering-Extremal Systems, by Bogdan Chornomaz (2022).

What Convex Geometries Tell About
Shattering-Extremal Systems
Bogdan Chornomaz
Department of Mathematics
Vanderbilt University
U.S.A.

Submitted: Sep 24, 2021; Accepted: Jun 26, 2022; Published: Aug 12, 2022
© The author. Released under the CC BY license (International 4.0).

Abstract

We give a characterization of shattering-extremal set systems in terms of forbidden projections, in the spirit of Dietrich's characterization of antimatroids. Apart from that, we prove several metric and topological properties of such systems, which, however, do not amount to a characterization. The ideas for all these results come from the similar characterizations of antimatroids and convex geometries and due to the fact that both of them are special cases of shattering-extremal systems.
Mathematics Subject Classifications: 05D05, 05B35*

📄 Chornomaz (2022) What Convex Geometries Tell About Shattering-Extremal Systems https://www.combinatorics.org/ojs/index.php/eljc/article/view/v29i3p40

^ shattering

A family \(\mathcal F\) of subsets of \(U\) shatters a set \(X\) if the traces \(F \cap X\), for members \(F\), realise all subsets of \(X\). The intervals of 1 < 2 < 3 < 4 shatter {1,3}: their traces there are \(\varnothing\), 1, 3 and 13. They never shatter {1,2,3}: no interval contains 1 and 3 but not 2.

![Left, the 11 intervals of 1 < 2 < 3 < 4, from ∅ to 1234, and the traces they leave on X = {1,3}: ∅ from ∅, 2, 4 and others, 1 from 1 and 12, 3 from 3, 34 and 234, 13 from 123 and 1234, so all four patterns occur and {1,3} is shattered. Right, all 16 subsets of {1,2,3,4} marked shattered or not: exactly the 11 of size at most 2 are, and {1,2,3} is not, since no interval has trace 13 on it. A note says |F| ≤ |Str(F)| always holds and here 11 = 11, so the family is shattering-extremal.](../../assets/shattering-extremal-systems/fig_01.png)
*Left, the 11 intervals of 1 < 2 < 3 < 4, from ∅ to 1234, and the traces they leave on X = {1,3}: ∅ from ∅, 2, 4 and others, 1 from 1 and 12, 3 from 3, 34 and 234, 13 from 123 and 1234, so all four patterns occur and {1,3} is shattered. Right, all 16 subsets of {1,2,3,4} marked shattered or not: exactly the 11 of size at most 2 are, and {1,2,3} is not, since no interval has trace 13 on it. A note says |F| ≤ |Str(F)| always holds and here 11 = 11, so the family is shattering-extremal.*

Every family shatters at least as many sets as it has members, \(|\mathcal F| \le |\mathrm{Str}(\mathcal F)|\): the Sauer–Shelah–Perles inequality. Families with equality are shattering-extremal (SE). The 11 intervals shatter exactly the 11 sets of size \(\le 2\), so they are SE; so is every down-closed family.

^ convex geometries and patterns

Convex geometries are exactly the SE closure systems. The 15 closed sets of \(4 \to 1\), \(25 \to 3\), \(12 \to 3\), \(15 \to 23\) from the Defrain–Ohana–Vilmin thread shatter exactly 15 sets. Chornomaz asks which descriptions of convex geometries carry over to SE systems in general.

Any family can be described by what it never shows. A projection is a 0/1 pattern on a support \(P\); \(\mathcal F\) satisfies it if no member leaves that trace on \(P\). The minimal satisfied projections are the forbidden projections, and the family is exactly the sets matching none of them.

For a closure system each forbidden projection is an implication: 1s on \(A\) and a single 0 at \(a\), read \(A \to a\). The intervals forbid just the patterns 1 0 1, \(ac \to b\) for \(a < b < c\). Downshifting them at 3 keeps them SE but brings in patterns that are not implications.

![Three panels of forbidden projections drawn as rows of 0/1 cells over the ground set, blank where an element is outside the support. The closure system of 4 → 1, 25 → 3, 12 → 3, 15 → 23 (15 sets, 15 shattered) has eight, all implications: 4 → 1, 12 → 3, 15 → 2, 15 → 3, 24 → 3, 25 → 3, 45 → 2, 45 → 3. The intervals of 1 < 2 < 3 < 4 (11 sets, 11 shattered) have four, all of the form 1 0 1: 13 → 2, 14 → 2, 14 → 3, 24 → 3. After a downshift at 3 (still 11 sets, 11 shattered) two remain implications, 13 → 2 and 14 → 2, and two are all-ones patterns on 134 and 234, which are not implications.](../../assets/shattering-extremal-systems/fig_02.png)
*Three panels of forbidden projections drawn as rows of 0/1 cells over the ground set, blank where an element is outside the support. The closure system of 4 → 1, 25 → 3, 12 → 3, 15 → 23 (15 sets, 15 shattered) has eight, all implications: 4 → 1, 12 → 3, 15 → 2, 15 → 3, 24 → 3, 25 → 3, 45 → 2, 45 → 3. The intervals of 1 < 2 < 3 < 4 (11 sets, 11 shattered) have four, all of the form 1 0 1: 13 → 2, 14 → 2, 14 → 3, 24 → 3. After a downshift at 3 (still 11 sets, 11 shattered) two remain implications, 13 → 2 and 14 → 2, and two are all-ones patterns on 134 and 234, which are not implications.*

Dietrich characterised convex geometries, dually antimatroids, by a resolution rule on implications: from \(A \to a\) and \(B \to b\) with \(a \in B\), some \(C \to b\) has \(C \subseteq (A \cup B) \setminus \{a\}\). In the example, \(4 \to 1\) and \(12 \to 3\) resolve on 1 to \(24 \to 3\), which is indeed forbidden.

^ the theorem

Main theorem: the rule extends to all families once implications become projections. \(\mathcal F\) is SE exactly when, whenever two forbidden projections disagree at \(x\), some forbidden projection supported inside theirs minus \(x\) agrees with each of them away from their disagreements.

Brute force over every nonempty family on 3 and 4 points: the resolution condition holds for exactly the SE ones, 127 of 255 and 5,529 of 65,535. Like resolution in SAT solving, it is a closure rule on forbidden patterns, not a property of any single member.

![A table of brute-force counts over every nonempty family of subsets of a 3- or 4-point set. 3 points: 255 families, 127 shattering-extremal, 127 satisfying the resolution condition on forbidden projections (exactly the SE ones), 131 preserving Hamming distances, of which 4 are not SE. 4 points: 65,535 families, 5,529 SE, 5,529 satisfying the resolution condition (exactly the SE ones), 6,649 preserving Hamming distances, of which 1,120 are not SE. A note says every SE family preserves Hamming distances and the converse fails.](../../assets/shattering-extremal-systems/fig_03.png)
*A table of brute-force counts over every nonempty family of subsets of a 3- or 4-point set. 3 points: 255 families, 127 shattering-extremal, 127 satisfying the resolution condition on forbidden projections (exactly the SE ones), 131 preserving Hamming distances, of which 4 are not SE. 4 points: 65,535 families, 5,529 SE, 5,529 satisfying the resolution condition (exactly the SE ones), 6,649 preserving Hamming distances, of which 1,120 are not SE. A note says every SE family preserves Hamming distances and the converse fails.*

The proof inducts along downshifts: remove \(x\) from each member where that creates no collision. Downshifts preserve SE and commute with forming forbidden projections, and repeating them ends at a down-closed family, where everything is SE.

^ geometry of the family

Then geometry. In an SE family any two members \(A, B\) are joined by a path inside the family that changes one element at a time and has length exactly \(|A \triangle B|\). Every loop in that graph can also be contracted across squares of the cube.

![Left, the 4-cube with the 11 intervals of 1 < 2 < 3 < 4 highlighted and the cube edges between them drawn thick; the caption says the family is SE and every two members are joined by a path in the family as short as their Hamming distance. Right, the 3-cube with all subsets of {1,2,3} except ∅ and 123 highlighted: 1, 12, 2, 23, 3, 13 form a hexagon that also preserves distances, yet the 6 sets shatter 7, so the family is not SE.](../../assets/shattering-extremal-systems/fig_04.png)
*Left, the 4-cube with the 11 intervals of 1 < 2 < 3 < 4 highlighted and the cube edges between them drawn thick; the caption says the family is SE and every two members are joined by a path in the family as short as their Hamming distance. Right, the 3-cube with all subsets of {1,2,3} except ∅ and 123 highlighted: 1, 12, 2, 23, 3, 13 form a hexagon that also preserves distances, yet the 6 sets shatter 7, so the family is not SE.*

Neither property characterises SE. All subsets of {1,2,3} but \(\varnothing\) and 123 form a hexagon with distances intact, yet 6 sets shatter 7; on 4 points 1,120 non-SE families keep distances. Open: a topological characterisation, and a fast test of SE from forbidden projections.
