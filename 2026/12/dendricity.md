---
title: "Algebraic Characterization of Dendricity"
authors:
  - France Gheeraert
  - Herman Goulet-Ouellet
  - Julien Leroy
  - Pierre Stas
year: 2025
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i1p51
posted: 2026-12-12 18:15
tw:
bsky:
---

![Title and abstract of Algebraic Characterization of Dendricity, by France Gheeraert, Herman Goulet-Ouellet, Julien Leroy and Pierre Stas (2025).

Algebraic Characterization of Dendricity
France Gheeraert
Herman Goulet-Ouellet
Julien Leroy
Pierre Stas
Submitted: Aug 23, 2024; Accepted: Mar 7, 2025; Published: Mar 28, 2025
© The authors. Released under the CC BY license (International 4.0).

Abstract

Dendric shift spaces simultaneously generalize codings of regular interval exchanges and episturmian shift spaces, themselves both generalizations of Sturmian words. One of the key properties enforced by dendricity is the Return Theorem. In this paper, we prove its converse, providing the following natural algebraic perspective on dendricity: A minimal shift space is dendric if and only if every set of return words is a basis of the free group over the alphabet.
Mathematics Subject Classifications: 37B10, 68R15](../../assets/dendricity/abstract.png)
*Title and abstract of Algebraic Characterization of Dendricity, by France Gheeraert, Herman Goulet-Ouellet, Julien Leroy and Pierre Stas (2025).

Algebraic Characterization of Dendricity
France Gheeraert
Herman Goulet-Ouellet
Julien Leroy
Pierre Stas
Submitted: Aug 23, 2024; Accepted: Mar 7, 2025; Published: Mar 28, 2025
© The authors. Released under the CC BY license (International 4.0).

Abstract

Dendric shift spaces simultaneously generalize codings of regular interval exchanges and episturmian shift spaces, themselves both generalizations of Sturmian words. One of the key properties enforced by dendricity is the Return Theorem. In this paper, we prove its converse, providing the following natural algebraic perspective on dendricity: A minimal shift space is dendric if and only if every set of return words is a basis of the free group over the alphabet.
Mathematics Subject Classifications: 37B10, 68R15*

📄 Gheeraert et al. (2025) Algebraic Characterization of Dendricity https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i1p51

^ dendric shifts

Sturmian words are the binary sequences with n + 1 factors of each length n: codings of irrational rotations. Dendric shifts carry their behaviour to more letters, covering episturmian words and codings of regular interval exchanges. Here they get an algebraic characterisation.

For a factor w, list the letters that can come just before it and those that can come just after, and join x to y when xwy is itself a factor. The shift is dendric when every such extension graph is a tree. In Tribonacci, fixed by a ↦ ab, b ↦ ac, c ↦ a, all of them are.

![Four bipartite extension graphs from the Tribonacci shift, for the bispecial factors ε, a, aba and abacaba. Each has the letters a, b, c on the left and on the right, joined when the left letter, the factor and the right letter form a factor. For ε the edges are a–a, a–b, a–c, b–a, c–a; for a they are a–b, b–a, b–b, b–c, c–b; for aba they are a–c, b–c, c–a, c–b, c–c; for abacaba they repeat those of ε. Every graph has six vertices and five edges and is a tree.](../../assets/dendricity/fig_01.png)
*Four bipartite extension graphs from the Tribonacci shift, for the bispecial factors ε, a, aba and abacaba. Each has the letters a, b, c on the left and on the right, joined when the left letter, the factor and the right letter form a factor. For ε the edges are a–a, a–b, a–c, b–a, c–a; for a they are a–b, b–a, b–b, b–c, c–b; for aba they are a–c, b–c, c–a, c–b, c–c; for abacaba they repeat those of ε. Every graph has six vertices and five edges and is a tree.*

^ return words

A return word to w runs from one occurrence of w up to the next. In Tribonacci the occurrences of aba are spaced by ab, aba and abac. The Return Theorem of Berthé and coauthors (2015) says that in a minimal dendric shift each such set is a basis of the free group on the alphabet.

Check it on aba: a = (ab)⁻¹·aba, b = (aba)⁻¹·(ab)² and c = (aba)⁻¹·abac. Three return words recover all three letters, and three generators of a free group of rank three are automatically free, so they form a basis.

^ the converse

Theorem 1 is the converse. A minimal shift is dendric exactly when every return set is a basis of the free group, and each basis is then tame: reachable from the alphabet by permuting letters and by elementary moves a ↦ ab, a ↦ ba.

On two letters counting suffices: Vuillon showed a binary word is Sturmian exactly when every factor has two return words. On more letters the count alone does not force dendricity (Balková, Pelantová and Steiner), so the condition must be on the group generated.

^ a non-example

The fixed point of a ↦ ab, b ↦ abc, c ↦ abcc has 2n + 1 factors of each length, like Tribonacci, yet is not dendric. The empty word's graph is a four-cycle plus a stray edge. Higher up, abc's graph falls apart (m = −1) while cab's closes a cycle (m = +1), and the two cancel.

![Four extension graphs from the shift generated by a → ab, b → abc, c → abcc, which also has 2n + 1 factors of each length n. For ε the edges a–b, b–a, b–c, c–a, c–c form a four-cycle through b, c on each side plus a separate edge from a to b, with multiplicity 0. For ab the left extensions are b, c and the right a, c, joined by b–c, c–a, c–c: a tree. For abc only b–a and c–c remain, two separate pieces with multiplicity −1. For cab the edges b–a, b–c, c–a, c–c form a cycle, with multiplicity +1.](../../assets/dendricity/fig_02.png)
*Four extension graphs from the shift generated by a → ab, b → abc, c → abcc, which also has 2n + 1 factors of each length n. For ε the edges a–b, b–a, b–c, c–a, c–c form a four-cycle through b, c on each side plus a separate edge from a to b, with multiplicity 0. For ab the left extensions are b, c and the right a, c, joined by b–c, c–a, c–c: a tree. For abc only b–a and c–c remain, two separate pieces with multiplicity −1. For cab the edges b–a, b–c, c–a, c–c form a cycle, with multiplicity +1.*

The return words register the defect. Between consecutive a's sit ab, abc and abcc; folding them leaves two vertices, so they generate only ⟨ab, c⟩, of rank 2, and satisfy abcc = abc·(ab)⁻¹·abc. In Tribonacci the same folding collapses to a single vertex.

![Stallings folding of two sets of return words. On the left, the Tribonacci return words to aba, namely ab, aba and abac, drawn as three labelled loops at a base vertex; folding identifies equal-labelled edges until a single vertex remains with one loop each for a, b and c, so they generate the whole free group and, being three, form a basis. On the right, the return words to a in the shift of a → ab, b → abc, c → abcc, namely ab, abc and abcc; folding leaves two vertices, an a edge out and a b edge back plus a c loop at the base, so they generate only the rank-2 subgroup ⟨ab, c⟩, and abcc = abc · (ab)⁻¹ · abc.](../../assets/dendricity/fig_03.png)
*Stallings folding of two sets of return words. On the left, the Tribonacci return words to aba, namely ab, aba and abac, drawn as three labelled loops at a base vertex; folding identifies equal-labelled edges until a single vertex remains with one loop each for a, b and c, so they generate the whole free group and, being three, form a basis. On the right, the return words to a in the shift of a → ab, b → abc, c → abcc, namely ab, abc and abcc; folding leaves two vertices, an a edge out and a b edge back plus a c loop at the base, so they generate only the rank-2 subgroup ⟨ab, c⟩, and abcc = abc · (ab)⁻¹ · abc.*

^ the proof

The proof recodes the shift by its return words to w. Lemma 4 makes the extension graph of w an image of the extension graph of the empty word in this derived shift, and Rauzy graphs show that return words generating the whole free group force that graph to be connected.

Connected graphs have m ≥ 0, so no factor is weak. With #A return words everywhere the complexity is (#A − 1)n + 1, so the multiplicities at each length sum to zero; with none negative, all vanish, and a connected graph with m = 0 is a tree.

Injectivity is where 'basis' rather than 'generating set' earns its place: it lets the return words of the derived shift be pulled back without collapse. The authors expect the algebraic form to help settle closure properties of the dendric family.
