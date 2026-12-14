![Title and abstract of On Filler Automata, by Zhao Shen and Chenghe Xu (2026).

On Filler Automata
Zhao Shen, Chenghe Xu

Abstract
An automaton is prime if, whenever its state can be recovered from the
states of two machines reading the same input, one of the machines already
determines its state. Now prescribe two automata 𝒜, ℬ whose states do not
determine one another. We call 𝒞 a filler automaton for 𝒜 given ℬ if the states
of ℬ and 𝒞 together determine the state of 𝒜, while 𝒞 alone leaves at least two
states of 𝒜 indistinguishable. We characterize existence by determining when
a filler can identify two words distinguished by 𝒜. For finite 𝒜, ℬ, existence
implies a polynomial upper bound on the number of states needed. We give
sharp lower bounds when only the two state counts are prescribed and exact
minima for one-letter automata and for counters driven by separate letters.
For example, counters of coprime moduli n, m ≥ 2 require exactly nm + 1
states in a filler that works in both directions. For a finite prescribed pair we
also characterize when the two directions admit fillers for which one reading
determines the other. For two counters with noncoprime moduli, we also
determine exactly what state information their individually smallest fillers
share.
Keywords: filler automata, prime automata, divisibility, synchronous
products, state recovery, state complexity](../../assets/filler-automata/abstract.png)
*Title and abstract of On Filler Automata, by Zhao Shen and Chenghe Xu (2026).

On Filler Automata
Zhao Shen, Chenghe Xu

Abstract
An automaton is prime if, whenever its state can be recovered from the
states of two machines reading the same input, one of the machines already
determines its state. Now prescribe two automata 𝒜, ℬ whose states do not
determine one another. We call 𝒞 a filler automaton for 𝒜 given ℬ if the states
of ℬ and 𝒞 together determine the state of 𝒜, while 𝒞 alone leaves at least two
states of 𝒜 indistinguishable. We characterize existence by determining when
a filler can identify two words distinguished by 𝒜. For finite 𝒜, ℬ, existence
implies a polynomial upper bound on the number of states needed. We give
sharp lower bounds when only the two state counts are prescribed and exact
minima for one-letter automata and for counters driven by separate letters.
For example, counters of coprime moduli n, m ≥ 2 require exactly nm + 1
states in a filler that works in both directions. For a finite prescribed pair we
also characterize when the two directions admit fillers for which one reading
determines the other. For two counters with noncoprime moduli, we also
determine exactly what state information their individually smallest fillers
share.
Keywords: filler automata, prime automata, divisibility, synchronous
products, state recovery, state complexity*

📄 Shen & Xu (2026) On Filler Automata https://arxiv.org/abs/2612.04154

^ what is still missing

Run several deterministic machines on the same input. \(A\) divides \(D\) when \(D\)'s current state always determines \(A\)'s. Yao called \(A\) prime if \(A \mid B \times C\) forces \(A \mid B\) or \(A \mid C\): whatever two machines recover together, one already recovers.

Shen and Xu fix \(A\) and \(B\), neither dividing the other, and ask for a filler \(C\): \(B\) and \(C\) together determine \(A\), yet \(C\) alone does not. If \(A\) counts length mod 12 and \(B\) mod 18, \(B\) already gives length mod 6, and a mod 4 counter fills in the rest.

![Two grids over the 36 input lengths 0 to 35, one period of everything. Above: rows are the states of a counter C of length mod 4, columns the states of B, length mod 18, and each cell that occurs holds the state of A, length mod 12. No cell holds two values, so B and C together determine A; but row 0 holds 0, 4 and 8, so C alone does not, and C is a filler for A given B.

Below: the reverse direction, rows a counter C′ of length mod 9, columns A's state mod 12, cells B's state mod 18; again one value per cell, while row 0 holds 0 and 9. Beside it: a filler for both directions at once would need a period divisible by 4 and by 9, hence by 36, and a 36-counter determines both machines on its own, so no common filler exists though each direction has one, of 4 and of 9 states.](../../assets/filler-automata/fig_01.png)
*Two grids over the 36 input lengths 0 to 35, one period of everything. Above: rows are the states of a counter C of length mod 4, columns the states of B, length mod 18, and each cell that occurs holds the state of A, length mod 12. No cell holds two values, so B and C together determine A; but row 0 holds 0, 4 and 8, so C alone does not, and C is a filler for A given B.

Below: the reverse direction, rows a counter C′ of length mod 9, columns A's state mod 12, cells B's state mod 18; again one value per cell, while row 0 holds 0 and 9. Beside it: a filler for both directions at once would need a period divisible by 4 and by 9, hence by 36, and a 36-counter determines both machines on its own, so no common filler exists though each direction has one, of 4 and of 9 states.*

In reverse, \(A\) gives the parity and a mod 9 counter completes \(B\). No one machine serves both ways: it would need a period divisible by 4 and 9, hence by 36, and a 36-counter recovers each machine alone.

^ identifications that must last

A filler has to merge two inputs that \(A\) tells apart, or it would determine \(A\) itself. Merged inputs stay merged under every continuation, so \(B\) must settle \(A\)'s state after every common extension too, not just now.

![Left: the reachable product of two small machines on the letters x and y, five states a,b drawn as circles with x-edges blue and y-edges orange. A flips a on y and resets it to 0 on x; B goes 0 to 1 to 2 to 1 on y, while x takes 1 and 2 to 0 and 1 and fixes 0.

Right, in green: merging the inputs ε and y, product states 0,0 and 1,1, and following the pair under every continuation: y gives 1,1 and 0,2, yx gives 0,0 and 0,1, yxy gives 1,1 and 1,2, yxyy gives 0,1 and 0,2, and in every set equal b means equal a. In red: merging ε and yyxy, product states 0,0 and 1,2: after y the pair is 0,1 and 1,1, and after yy it is 0,2 and 1,2, with b equal and a different. Below, the explanation: a filler may merge two inputs only if B settles A after every common continuation, so it can merge ε with y, and the smallest fillers here have 3 states, exactly two of them; it cannot merge ε with yyxy, because determinism would also merge y with yyxyy, which B cannot separate.](../../assets/filler-automata/fig_02.png)
*Left: the reachable product of two small machines on the letters x and y, five states a,b drawn as circles with x-edges blue and y-edges orange. A flips a on y and resets it to 0 on x; B goes 0 to 1 to 2 to 1 on y, while x takes 1 and 2 to 0 and 1 and fixes 0.

Right, in green: merging the inputs ε and y, product states 0,0 and 1,1, and following the pair under every continuation: y gives 1,1 and 0,2, yx gives 0,0 and 0,1, yxy gives 1,1 and 1,2, yxyy gives 0,1 and 0,2, and in every set equal b means equal a. In red: merging ε and yyxy, product states 0,0 and 1,2: after y the pair is 0,1 and 1,1, and after yy it is 0,2 and 1,2, with b equal and a different. Below, the explanation: a filler may merge two inputs only if B settles A after every common continuation, so it can merge ε with y, and the smallest fillers here have 3 states, exactly two of them; it cannot merge ε with yyxy, because determinism would also merge y with yyxyy, which B cannot separate.*

Theorem 2.1: a filler exists exactly when some pair of words that \(A\) separates, neither a prefix of the other, survives every continuation in this sense; or else some \(u\) and the words \(ut, utt, \dots\) do. Over a finite alphabet it is decidable.

^ how many states

With \(r\) reachable pairs of states of \(A\) and \(B\), and \(n\) states of \(A\), a filler needs at most \(r(2 + \max(r, \binom n2))\) states, so existence implies a polynomial-size filler. Lower bounds come from how many \(A\)-states share one \(B\)-state.

On one letter the answer is exact. A machine there is a tail and a cycle, and the smallest filler keeps \(A\)'s tail if it is longer than \(B\)'s, and the prime powers of \(A\)'s cycle that \(B\)'s cycle lacks: 4 = 12/3 above, since 3 divides 18 but 4 does not.

With two letters, \(A\) counting \(x\) mod \(n\) and \(B\) counting \(y\) mod \(m\), sharing a factor helps. If \(\gcd(n, m) > 1\) the minima are \(n\) for \(A\) given \(B\), \(m\) for \(B\) given \(A\) and \(\operatorname{lcm}(n, m)\) for both, each met by a weighted sum of the two counts.

Coprime moduli cost more: \(n\,p(m) + 1\), \(p(m)\) the least prime factor of \(m\), and \(nm + 1\) for both. The extra state remembers that nothing has been read yet. For \(n = 2\), \(m = 3\), no automaton with 6 or fewer states works.

![Left: the 7-state filler for A, counting x mod 2, given B, counting y mod 3. A separate initial state ε goes to state 0,0 on either letter; the six states i,j then count x mod 2 (blue edges) and y mod 3 (orange edges) in what follows. Since B knows the full y-count, it recovers the first letter, and so the full x-count; x and y both lead to 0,0, which A distinguishes.

Right: an exhaustive search over every accessible automaton on {x, y} up to isomorphism, 1, 12, 216, 5,248, 160,675 and 5,931,540 of them with 1 to 6 states, finds no filler; among the 256,182,290 with 7 states it finds 2, both common fillers. With a common factor the answer drops: for n = 2, m = 4 the minima are 2, 4 and 4, and the search finds a single 4-state common filler, the reading 2a + b mod 4.](../../assets/filler-automata/fig_03.png)
*Left: the 7-state filler for A, counting x mod 2, given B, counting y mod 3. A separate initial state ε goes to state 0,0 on either letter; the six states i,j then count x mod 2 (blue edges) and y mod 3 (orange edges) in what follows. Since B knows the full y-count, it recovers the first letter, and so the full x-count; x and y both lead to 0,0, which A distinguishes.

Right: an exhaustive search over every accessible automaton on {x, y} up to isomorphism, 1, 12, 216, 5,248, 160,675 and 5,931,540 of them with 1 to 6 states, finds no filler; among the 256,182,290 with 7 states it finds 2, both common fillers. With a common factor the answer drops: for n = 2, m = 4 the minima are 2, 4 and 4, and the search finds a single 4-state common filler, the reading \(2a + b\) mod 4.*

![Two tables of smallest filler sizes for A counting x mod n and B counting y mod m, n and m from 2 to 12. Left: the smallest filler for A given B, n when gcd(n, m) > 1 and n·p(m) + 1 when they are coprime, p(m) the least prime factor of m: 7 for (2, 3), 13 for (4, 3), 133 for (12, 11). Right: the smallest common filler, lcm(n, m) or nm + 1: 12 for (4, 6), 7 for (2, 3), 133 for (11, 12). Coprime entries are in red, and darker cells are larger.](../../assets/filler-automata/fig_04.png)
*Two tables of smallest filler sizes for A counting x mod n and B counting y mod m, n and m from 2 to 12. Left: the smallest filler for \(A\) given \(B\), \(n\) when \(\gcd(n, m) > 1\) and \(n\,p(m) + 1\) when they are coprime, \(p(m)\) the least prime factor of \(m\): 7 for (2, 3), 13 for (4, 3), 133 for (12, 11). Right: the smallest common filler, \(\operatorname{lcm}(n, m)\) or \(nm + 1\): 12 for (4, 6), 7 for (2, 3), 133 for (11, 12). Coprime entries are in red, and darker cells are larger.*

^ two fillers side by side

Without a common filler, fillers for the two directions are always incomparable; with one, every relation occurs. For \(n = m = 6\) the readings \(a + 2b\) and \(2a + b\) mod 6 are smallest fillers that reveal \(a + 2b\) mod 3 to each other, and together they leave 3 pairs per reading.
