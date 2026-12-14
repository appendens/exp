![Title and abstract of When do stateful traversals fuse?, by Lihui Dong and Zhuo Li (2026).

When do stateful traversals fuse?

Abstract
Gibbons and Oliveira proved that two monadic traversals fuse, mapM f >=> mapM g = mapM(f >=> g),
when the monad is commutative. The state monad is not commutative, so for stages that share a state
the equation has to be checked pipeline by pipeline. We ask how hard this check is. Each stage is a total
function given by a table over a finite state set and finite element types, and the two programs must return
the same list and the same final state. An unsafe pipeline of r stages over m states has a counterexample
of length at most 2mʳ − 1, a breadth-first search finds a shortest one, and for every fixed r ≥ 2 safety at
a given initial state is NL-complete. If every element type is a singleton, safety is coNP-complete, also
for pipelines described by straight-line grammars. For binary elements there is a fixed library of stages
over a fixed state set for which safety is PSPACE-complete, and EXPSPACE-complete for pipelines
described by grammars; the lower bounds come from the word problem of an automaton group. Two
stages over two states generate pipelines with 2t + 1 stages whose shortest counterexamples have length
exactly 2ᵗ. One of these stages commutes with itself but does not fuse with itself, a counterexample of
minimal size to the conjecture of Gibbons and Oliveira that commuting Kleisli arrows fuse; over two
states and two letters the conjecture fails for 156 of the 256 stages. Three idempotent stages over four
states fuse in pairs but not together, and no three stages over three states with singleton elements behave
this way. Bounded testing, commutation and pairwise checks therefore cannot validate the fusion of
stateful traversals, whereas an exact check is tractable for a fixed number of stages.](../../assets/stateful-traversal-fusion/abstract.png)
*Title and abstract of When do stateful traversals fuse?, by Lihui Dong and Zhuo Li (2026).

When do stateful traversals fuse?

Abstract
Gibbons and Oliveira proved that two monadic traversals fuse, mapM f >=> mapM g = mapM(f >=> g),
when the monad is commutative. The state monad is not commutative, so for stages that share a state
the equation has to be checked pipeline by pipeline. We ask how hard this check is. Each stage is a total
function given by a table over a finite state set and finite element types, and the two programs must return
the same list and the same final state. An unsafe pipeline of r stages over m states has a counterexample
of length at most 2mʳ − 1, a breadth-first search finds a shortest one, and for every fixed r ≥ 2 safety at
a given initial state is NL-complete. If every element type is a singleton, safety is coNP-complete, also
for pipelines described by straight-line grammars. For binary elements there is a fixed library of stages
over a fixed state set for which safety is PSPACE-complete, and EXPSPACE-complete for pipelines
described by grammars; the lower bounds come from the word problem of an automaton group. Two
stages over two states generate pipelines with 2t + 1 stages whose shortest counterexamples have length
exactly 2ᵗ. One of these stages commutes with itself but does not fuse with itself, a counterexample of
minimal size to the conjecture of Gibbons and Oliveira that commuting Kleisli arrows fuse; over two
states and two letters the conjecture fails for 156 of the 256 stages. Three idempotent stages over four
states fuse in pairs but not together, and no three stages over three states with singleton elements behave
this way. Bounded testing, commutation and pairwise checks therefore cannot validate the fusion of
stateful traversals, whereas an exact check is tractable for a fixed number of stages.*

📄 Dong & Li (2026) When do stateful traversals fuse? https://arxiv.org/abs/2612.02336

^ two ways to run a pipeline

For pure list functions \(\mathsf{map}\,g \circ \mathsf{map}\,f = \mathsf{map}\,(g \circ f)\), so two passes fuse into one. Gibbons and Oliveira proved the monadic law \(\mathsf{mapM}\,f \mathbin{>\!=\!>} \mathsf{mapM}\,g = \mathsf{mapM}\,(f \mathbin{>\!=\!>} g)\) when the monad is commutative. Dong and Li study the state monad, which is not.

Each stage is a table \(S \times A \to S \times B\) over a finite state set \(S\). The source schedule runs one stage over the whole list, then the next; the target runs every stage on one element before moving on. Fusion is safe if both return the same list and the same final state.

![The two schedules of a two-stage pipeline, parity then flipIfOdd, on the list [1, 1] from state 0, each drawn as a grid of four stage calls: stages in rows, list positions in columns, elements passed down in blue and the shared state passed between calls in orange, numbered in the order the calls see it.

Left, the source schedule mapM parity >=> mapM flipIfOdd: parity runs along the top row, taking the state 0 to 1 to 0 and returning both elements unchanged; flipIfOdd then runs along the bottom row from state 0 and returns 1 and 1. Result: [1, 1] with state 0.

Right, the target schedule mapM (parity >=> flipIfOdd): column by column, parity takes the state to 1, so flipIfOdd complements the first element to 0; parity then takes the state back to 0 and flipIfOdd returns the second element as 1. Result: [0, 1] with state 0. The final states agree and the lists differ.](../../assets/stateful-traversal-fusion/fig_01.png)
*The two schedules of a two-stage pipeline, parity then flipIfOdd, on the list [1, 1] from state 0, each drawn as a grid of four stage calls: stages in rows, list positions in columns, elements passed down in blue and the shared state passed between calls in orange, numbered in the order the calls see it.

Left, the source schedule mapM parity >=> mapM flipIfOdd: parity runs along the top row, taking the state 0 to 1 to 0 and returning both elements unchanged; flipIfOdd then runs along the bottom row from state 0 and returns 1 and 1. Result: [1, 1] with state 0.

Right, the target schedule mapM (parity >=> flipIfOdd): column by column, parity takes the state to 1, so flipIfOdd complements the first element to 0; parity then takes the state back to 0 and flipIfOdd returns the second element as 1. Result: [0, 1] with state 0. The final states agree and the lists differ.*

One bit of state already separates them. parity records the running parity and flipIfOdd complements an element when it is odd. On [1, 1] both schedules end in state 0, so a check of final states alone accepts a fusion that returns [0, 1] for [1, 1].

^ guessing the boundaries

The source schedule resists running in step because stage \(i\) starts where stage \(i - 1\) finished, after the whole list. Guess those \(r - 1\) boundary states first, run every stage side by side with the target, and check the guesses at the end of the input.

Exactly one guess is consistent, so a word is a counterexample iff some guess accepts it. One transducer per schedule, of at most \(m^r\) states each, bounds a shortest counterexample by \(2m^r - 1\), and breadth-first search over the registers finds one.

For a fixed number of stages the check is graph reachability: NL-complete at a given initial state for \(r \ge 2\), and over all initial states for \(r \ge 3\). The \(m^{r-1}\) guesses make the search exponential in the number of stages, and unless \(\mathsf{P} = \mathsf{PSPACE}\) nothing avoids that.

^ what the elements carry

If every element type has one element, the list carries only its length and each stage is a map \(F_i\) on \(S\). Safety asks \(F_r^n \circ \cdots \circ F_1^n = (F_r \circ \cdots \circ F_1)^n\) for all \(n\); both sides become periodic with period \(\operatorname{lcm}(1, \dots, m)\), and the problem is coNP-complete.

With two-letter elements, one fixed library of stages over a fixed state set makes safety PSPACE-complete, and EXPSPACE-complete when a grammar with sharing describes the pipeline. The stages encode an automaton group whose word problem Wächter and Weiß proved PSPACE-complete.

Each lifted generator copies leading zeros and the first 1, then acts on the rest, so it fixes one-letter words. Reset before every stage, the target only copies its input, while the source applies the whole group word, so fusion is safe exactly when that word is trivial.

^ exponentially long counterexamples

Two stages on two states already defeat testing. \(T\) turns every other a into b and \(R\) resets. In \(R(TR)^t\) the source keeps only the a's at positions divisible by \(2^t\) and the target none, so the shortest counterexample is a run of \(2^t\) letters a.

![Left: the stage T on states 0 and 1, drawn as a machine with input/output labels: from 0, a goes to 1 and outputs b; from 1, a goes back to 0 and outputs a; b loops at both states and is copied. From state 0, T turns every other a into b. R copies its input and resets the state to 0.

Middle: the source schedule of R(TR)³ on a⁸, row by row. After the first T the a's sit at positions 2, 4, 6 and 8; after the second at 4 and 8; after the third only at 8, so the source returns bbbbbbba. The target returns bbbbbbbb, its last letter highlighted in red: the a at position k survives t passes exactly when 2ᵗ divides k.

Right: the length of a shortest counterexample, found by breadth-first search over every initial state, for t = 1 to 5: 2, 4, 8, 16, 32, on a logarithmic axis.

Below: every list with fewer than 2ᵗ letters a passes. For t = 7, 20,000 random lists of length up to 100 all pass, as does a¹²⁷, while a¹²⁸ fails. With sharing, the grammar X₀ = TR, Xⱼ₊₁ = XⱼXⱼ, P = RXₙ of size O(n) has a shortest counterexample of length 2 to the power 2ⁿ.](../../assets/stateful-traversal-fusion/fig_02.png)
*Left: the stage T on states 0 and 1, drawn as a machine with input/output labels: from 0, a goes to 1 and outputs b; from 1, a goes back to 0 and outputs a; b loops at both states and is copied. From state 0, T turns every other a into b. R copies its input and resets the state to 0.

Middle: the source schedule of R(TR)³ on a⁸, row by row. After the first T the a's sit at positions 2, 4, 6 and 8; after the second at 4 and 8; after the third only at 8, so the source returns bbbbbbba. The target returns bbbbbbbb, its last letter highlighted in red: the a at position k survives t passes exactly when 2ᵗ divides k.

Right: the length of a shortest counterexample, found by breadth-first search over every initial state, for \(t = 1\) to 5: 2, 4, 8, 16, 32, on a logarithmic axis.

Below: every list with fewer than 2ᵗ letters a passes. For t = 7, 20,000 random lists of length up to 100 all pass, as does a¹²⁷, while a¹²⁸ fails. With sharing, the grammar X₀ = TR, Xⱼ₊₁ = XⱼXⱼ, P = RXₙ of size O(n) has a shortest counterexample of length \(2^{2^n}\).*

^ shortcuts that fail

Gibbons and Oliveira conjectured that commuting bodies fuse. \(T\) commutes with itself, yet \(TT\) is unsafe: on aaa from state 0 the source returns bab, the target bbb. Over two states and two letters, 156 of the 256 stages do not fuse with themselves.

![Left: the pipeline TT on aaa from state 0. Source, first pass: outputs b, a, b, states 0, 1, 0, 1. Source, second pass, reading bab: outputs b, a, b, states 1, 1, 0, 0. Target, T then T on each letter: outputs b, b, b, states 0, 1, 1, 1. The source returns (0, bab) and the target (1, bbb), so both the list and the final state differ; T∘T sends every (s, a) to (1, b).

Right: all 65,536 ordered pairs of stages over two states and the letters a and b, by whether they commute and whether the pipeline is uniformly safe. Commute and safe: 1,964 (3.0%); commute but not safe: 860 (1.3%); safe but do not commute: 9,612 (14.7%); neither: 53,100 (81.0%). Below: every stage commutes with itself, yet 156 of the 256 stages are not uniformly safe fused with themselves, 138 of them unsafe from state 0, and every unsafe pair has a counterexample of length two.](../../assets/stateful-traversal-fusion/fig_03.png)
*Left: the pipeline TT on aaa from state 0. Source, first pass: outputs b, a, b, states 0, 1, 0, 1. Source, second pass, reading bab: outputs b, a, b, states 1, 1, 0, 0. Target, T then T on each letter: outputs b, b, b, states 0, 1, 1, 1. The source returns (0, bab) and the target (1, bbb), so both the list and the final state differ; T∘T sends every (s, a) to (1, b).

Right: all 65,536 ordered pairs of stages over two states and the letters a and b, by whether they commute and whether the pipeline is uniformly safe. Commute and safe: 1,964 (3.0%); commute but not safe: 860 (1.3%); safe but do not commute: 9,612 (14.7%); neither: 53,100 (81.0%). Below: every stage commutes with itself, yet 156 of the 256 stages are not uniformly safe fused with themselves, 138 of them unsafe from state 0, and every unsafe pair has a counterexample of length two.*

Checking pairs fails too. Three idempotent maps on four states are safe in every ordered pair, but from state 3 their composite \(G = (1, 1, 1, 2)\) has \(G^2 \ne G\), so the triple is unsafe on a list of length two. With one-element types, three states never suffice for this.

![Left: three idempotent maps on the states 0, 1, 2 and 3, drawn by the moves they make: C takes 3 to 2 and 0 to 2, A takes 2 to 0 and 1 to 0, B takes 0 to 1; every other state is fixed. As tuples of images of 0, 1, 2, 3: A = (0, 0, 0, 3), B = (1, 1, 2, 3), C = (2, 1, 2, 2).

Right: the composite of every ordered pair, first stage applied first: AA (0, 0, 0, 3), BB (1, 1, 2, 3), CC (2, 1, 2, 2), AB (1, 1, 1, 3), BA (0, 0, 0, 3), AC (2, 2, 2, 2), CA (0, 0, 0, 0), BC (1, 1, 2, 2), CB (2, 1, 2, 2), all idempotent, so each pair is uniformly safe. The triple ABC has composite G = (1, 1, 1, 2), but G² = (1, 1, 1, 1). From state 3 on a list of length two the source runs A, A, B, B, C, C and ends at 2; the target runs A, B, C, A, B, C and ends at 1.

Below: from 3, A and B do nothing and C moves to 2, so only a second round lets A and B act; the source runs one round, the target two. With singleton elements an exhaustive count finds no such triple over 1, 2 or 3 states and 3,240 ordered triples over 4 states, and 1,820 over 2 states with elements a and b.](../../assets/stateful-traversal-fusion/fig_04.png)
*Left: three idempotent maps on the states 0, 1, 2 and 3, drawn by the moves they make: C takes 3 to 2 and 0 to 2, A takes 2 to 0 and 1 to 0, B takes 0 to 1; every other state is fixed. As tuples of images of 0, 1, 2, 3: A = (0, 0, 0, 3), B = (1, 1, 2, 3), C = (2, 1, 2, 2).

Right: the composite of every ordered pair, first stage applied first: AA (0, 0, 0, 3), BB (1, 1, 2, 3), CC (2, 1, 2, 2), AB (1, 1, 1, 3), BA (0, 0, 0, 3), AC (2, 2, 2, 2), CA (0, 0, 0, 0), BC (1, 1, 2, 2), CB (2, 1, 2, 2), all idempotent, so each pair is uniformly safe. The triple \(ABC\) has composite \(G = (1, 1, 1, 2)\), but \(G^2 = (1, 1, 1, 1)\). From state 3 on a list of length two the source runs A, A, B, B, C, C and ends at 2; the target runs A, B, C, A, B, C and ends at 1.

Below: from 3, A and B do nothing and C moves to 2, so only a second round lets A and B act; the source runs one round, the target two. With singleton elements an exhaustive count finds no such triple over 1, 2 or 3 states and 3,240 ordered triples over 4 states, and 1,820 over 2 states with elements a and b.*

Open: a lower bound for uniform safety of two stages; the complexity when the library is part of the input; and stages that emit zero or several elements per input, as filters and flat maps do, for which even decidability is unknown.
