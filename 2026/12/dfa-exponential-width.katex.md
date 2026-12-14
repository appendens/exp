![Title and abstract of DFAs with Exponential Width, by Daniel Alexander Spenner (2026).

DFAs with Exponential Width
Daniel Alexander Spenner
TU Dortmund University, Germany

Abstract
A DFA 𝒜 is composite if there exist DFAs 𝒜₁, …, 𝒜ₜ with ℒ(𝒜) = ⋂ᵗᵢ₌₁ ℒ(𝒜ᵢ) such that each 𝒜ᵢ
has strictly fewer states than the minimal DFA deciding ℒ(𝒜). Else, it is prime. The width of a
composite DFA is the minimum number of DFAs necessary to decompose it. Prime-DFA is the
problem of deciding primality for a given DFA.

The notion of DFA compositionality was introduced by Kupferman and Mosheiff in 2015, who
proved that Prime-DFA is in ExpSpace. A long-standing conjecture is that the width of composite
DFAs can be bounded polynomially, which would imply a PSpace-algorithm for Prime-DFA.

This paper proves the existence of a family of composite DFAs with exponential width, thereby
refuting the conjecture. Before, only DFAs with sublinear width were known.

Further, the paper establishes an 𝒪(|𝒜|² log(|𝒜|)) upper bound for the width of composite DFAs
𝒜 deciding finite languages, thereby proving that such DFAs can be decomposed into polynomially
many DFAs. So far, the decompositions known for such DFAs used exponentially many DFAs.

Lastly, the paper establishes a linear lower bound for the width of DFAs deciding finite languages
by presenting a family of such DFAs with linear width.

2012 ACM Subject Classification Theory of computation → Regular languages

Keywords and phrases Deterministic finite automaton (DFA), Regular languages, Finite languages,
Decomposition, Compositionality, Primality, Width](../../assets/dfa-exponential-width/abstract.png)
*Title and abstract of DFAs with Exponential Width, by Daniel Alexander Spenner (2026).

DFAs with Exponential Width
Daniel Alexander Spenner
TU Dortmund University, Germany

Abstract
A DFA 𝒜 is composite if there exist DFAs 𝒜₁, …, 𝒜ₜ with ℒ(𝒜) = ⋂ᵗᵢ₌₁ ℒ(𝒜ᵢ) such that each 𝒜ᵢ
has strictly fewer states than the minimal DFA deciding ℒ(𝒜). Else, it is prime. The width of a
composite DFA is the minimum number of DFAs necessary to decompose it. Prime-DFA is the
problem of deciding primality for a given DFA.

The notion of DFA compositionality was introduced by Kupferman and Mosheiff in 2015, who
proved that Prime-DFA is in ExpSpace. A long-standing conjecture is that the width of composite
DFAs can be bounded polynomially, which would imply a PSpace-algorithm for Prime-DFA.

This paper proves the existence of a family of composite DFAs with exponential width, thereby
refuting the conjecture. Before, only DFAs with sublinear width were known.

Further, the paper establishes an 𝒪(|𝒜|² log(|𝒜|)) upper bound for the width of composite DFAs
𝒜 deciding finite languages, thereby proving that such DFAs can be decomposed into polynomially
many DFAs. So far, the decompositions known for such DFAs used exponentially many DFAs.

Lastly, the paper establishes a linear lower bound for the width of DFAs deciding finite languages
by presenting a family of such DFAs with linear width.

2012 ACM Subject Classification Theory of computation → Regular languages

Keywords and phrases Deterministic finite automaton (DFA), Regular languages, Finite languages,
Decomposition, Compositionality, Primality, Width*

📄 Spenner (2026) DFAs with Exponential Width https://arxiv.org/abs/2612.05989

^ decomposing by intersection

A DFA is composite if its language is the intersection of languages of DFAs that each have fewer states than its minimal DFA, and prime otherwise. Its width is the fewest DFAs a decomposition needs. Kupferman and Mosheiff introduced both in 2015.

They placed deciding primality in EXPSPACE and conjectured that width is polynomial, which would bring it down to PSPACE. Spenner refutes it with a family \(\mathcal A_r\) over four letters, \(5r + 6\) states each, whose decompositions all contain \(2^r\) DFAs with just one state fewer than \(\mathcal A_r\).

^ where the difficulty lives

Each DFA in a decomposition accepts all of \(L(\mathcal A)\), and each word \(\mathcal A\) rejects must be rejected by one of them. In the class used here, acyclic apart from an accepting and a rejecting sink, a word whose run skips a state \(q\) is easy: delete \(q\), send its arrivals to the accepting sink.

What remains are the max-visiting words, whose runs visit every other state before the rejecting sink. For linear DFAs of this class Spenner showed earlier that \(\mathcal A\) is composite iff each such word \(w = xyz\) can be pumped: \(xy^lz \notin L(\mathcal A)\) for every \(l\).

^ a family that needs 2ʳ

\(\mathcal A_r\) has a selection row that reads a string \(u\) of \(r\) letters a and b, then two parity rows. A word \(u\,u_1\,u_2\,u'\) of four such strings is accepted exactly when \(u_1\) has an odd number of b and \(u_2\) an even number; the letters c and d let a run walk through every state.

![The DFA A₂ drawn in three rows: 16 states over the letters a, b, c and d. The selection row runs p₀ to p₁ to p₂ on a or b, and p₂ to p⁰_c on d. Parity row 1 has p¹₁ and p¹₂ above p̌¹₁ and p̌¹₂, then p¹_c: a moves along a line, b crosses between the two lines, c goes down from p¹ᵢ to p̌¹ᵢ and up from p̌¹₁ to p¹₂, and c takes p̌¹₂ to p¹_c. Row 1 is entered at p¹₁ from p₂ on a and from p⁰_c on a or c, and at p̌¹₁ on b from either; row 2 repeats row 1, is entered the same way from p̌¹₂ and p¹_c, and ends in p²_c. The sinks p₊ and p₋ stand apart, their transitions not drawn.

In red, the run on ab·d·c¹¹, a word of K′₂, numbered 0 to 13: p₀, p₁, p₂, p⁰_c, p¹₁, p̌¹₁, p¹₂, p̌¹₂, p¹_c, p²₁, p̌²₁, p²₂, p̌²₂, p²_c, every non-sink state once, and its last c enters p₋.

Beside it: c from p₀, p₁, p₂ and d from p₁ go to p₊; d from p₀ and from every state after p₂, and c from p²_c, go to p₋; a or b goes to p₋ from p¹₂ and p̌²₂ and to p₊ from p²₂ and p²_c. A selection string read from p₂ ends in p¹₂ if it has an even number of b and in p̌¹₂ if odd; only from p̌¹₂ does the next string pass into row 2, which ends in p²₂ (even), whose next a or b is accepted, or in p̌²₂ (odd).

Below: Aᵣ has 5r + 6 states, a selection row, two parity rows of r pairs and a state p_c each, and two sinks. Checked for r = 1 to 4: minimal, a safety language with p₋ its only rejecting state, non-sinks linearly ordered, len(Aᵣ) = 5r + 3, and exactly 2³ʳ⁺¹ max-visiting words.](../../assets/dfa-exponential-width/fig_01.png)
*The DFA A₂ drawn in three rows: 16 states over the letters a, b, c and d. The selection row runs p₀ to p₁ to p₂ on a or b, and p₂ to p⁰_c on d. Parity row 1 has p¹₁ and p¹₂ above p̌¹₁ and p̌¹₂, then p¹_c: a moves along a line, b crosses between the two lines, c goes down from p¹ᵢ to p̌¹ᵢ and up from p̌¹₁ to p¹₂, and c takes p̌¹₂ to p¹_c. Row 1 is entered at p¹₁ from p₂ on a and from p⁰_c on a or c, and at p̌¹₁ on b from either; row 2 repeats row 1, is entered the same way from p̌¹₂ and p¹_c, and ends in p²_c. The sinks p₊ and p₋ stand apart, their transitions not drawn.

In red, the run on ab·d·c¹¹, a word of K′₂, numbered 0 to 13: p₀, p₁, p₂, p⁰_c, p¹₁, p̌¹₁, p¹₂, p̌¹₂, p¹_c, p²₁, p̌²₁, p²₂, p̌²₂, p²_c, every non-sink state once, and its last c enters p₋.

Beside it: c from p₀, p₁, p₂ and d from p₁ go to p₊; d from p₀ and from every state after p₂, and c from p²_c, go to p₋; a or b goes to p₋ from p¹₂ and p̌²₂ and to p₊ from p²₂ and p²_c. A selection string read from p₂ ends in p¹₂ if it has an even number of b and in p̌¹₂ if odd; only from p̌¹₂ does the next string pass into row 2, which ends in p²₂ (even), whose next a or b is accepted, or in p̌²₂ (odd).

Below: \(\mathcal A_r\) has \(5r + 6\) states, a selection row, two parity rows of r pairs and a state p_c each, and two sinks. Checked for r = 1 to 4: minimal, a safety language with p₋ its only rejecting state, non-sinks linearly ordered, \(\mathrm{len}(\mathcal A_r) = 5r + 3\), and exactly \(2^{3r+1}\) max-visiting words.*

Every max-visiting word of \(\mathcal A_r\) begins with a selection string \(u\) and stays rejected when \(u\) is repeated or dropped, so \(\mathcal A_r\) is composite. Among them are \(2^r\) words \(u\,d\,c^{4r+3}\), each rejected by a DFA whose start is merged with its state after \(u\).

![Above: the DFA B_w for w = ab·d·c¹¹, drawn as a path. A start state s goes to state 1 on a, and state 1 returns to s on b, so the state after ab is merged into the start; s goes to state 3 on d, and c leads along states 3 to 13 and then into the rejecting sink. Every other transition goes to an accepting sink. It has 15 states, |A₂| − 1, rejects exactly the words (ab)ˡ·d·c¹¹·v, and accepts all of L(A₂), since A₂ rejects every (ab)ˡ d c¹¹ and is a safety language.

Below left: a table of r, |Aᵣ|, the number of max-visiting words |K(Aᵣ)| and |K′ᵣ| for r = 1 to 6: 11, 16 and 2; 16, 128 and 4; 21, 1024 and 8; 26, 8192 and 16; 31, 65536 and 32; 36, 524288 and 64.

Below right: K′ᵣ = (a + b)ʳ·d·c^μ with μ = 4r + 3, one max-visiting word for each selection string. Each B_w with w in K′ᵣ rejects exactly one of them (checked for r = 1, 2, 3), and Spenner proves that no DFA in a decomposition can reject two, so width(Aᵣ) ≥ 2ʳ. Decomposing Aᵣ outright: Aᵣ with one non-initial non-sink state deleted rejects every word whose run skips that state, and B_w handles each of the 2³ʳ⁺¹ max-visiting words; for r = 1 and 2 these 24 and 141 DFAs of at most |Aᵣ| − 1 states intersect exactly to L(Aᵣ).](../../assets/dfa-exponential-width/fig_02.png)
*Above: the DFA B_w for w = ab·d·c¹¹, drawn as a path. A start state s goes to state 1 on a, and state 1 returns to s on b, so the state after ab is merged into the start; s goes to state 3 on d, and c leads along states 3 to 13 and then into the rejecting sink. Every other transition goes to an accepting sink. It has 15 states, |A₂| − 1, rejects exactly the words (ab)ˡ·d·c¹¹·v, and accepts all of L(A₂), since A₂ rejects every (ab)ˡ d c¹¹ and is a safety language.

Below left: a table of r, |Aᵣ|, the number of max-visiting words |K(Aᵣ)| and |K′ᵣ| for r = 1 to 6: 11, 16 and 2; 16, 128 and 4; 21, 1024 and 8; 26, 8192 and 16; 31, 65536 and 32; 36, 524288 and 64.

Below right: K′ᵣ = (a + b)ʳ·d·c^μ with μ = 4r + 3, one max-visiting word for each selection string. Each B_w with w in K′ᵣ rejects exactly one of them (checked for r = 1, 2, 3), and Spenner proves that no DFA in a decomposition can reject two, so \(\mathrm{width}(\mathcal A_r) \ge 2^r\). Decomposing Aᵣ outright: Aᵣ with one non-initial non-sink state deleted rejects every word whose run skips that state, and B_w handles each of the 2³ʳ⁺¹ max-visiting words; for r = 1 and 2 these 24 and 141 DFAs of at most |Aᵣ| − 1 states intersect exactly to L(Aᵣ).*

^ why no DFA does double duty

If one smaller \(B\) rejected two of these words, \(w\) and \(w'\), its runs on them would agree state by state, returning to its start after \(u\), after \(u'\) and after a hybrid \(u''\) that mixes their letters. Then \(B\) also rejects \(\hat w = u\,u\,u''\,u\,d\,c^{4r+3}\).

![The hybrid word ŵ = baa baa bba baa followed by d c¹⁵, in blocks u, u, u″, u with 1, 1, 2 and 1 letters b, u″ shaded. Below each block, A₃'s state after it: the selection row reads u and ends in p₃; parity row 1 reads u, odd, and ends in p̌¹₃; parity row 2 reads u″, even, and ends in p²₃; the first letter b of the last block takes it to the accepting sink p₊, so A₃ accepts ŵ. Below that, a hypothetical smaller DFA B goes from s₀ back to s₀ over every block, and then rejects ŵ as it rejects w.

Text: suppose one B in a decomposition of A₃ rejected both w = baa·d·c¹⁵ and w′ = bba·d·c¹⁵. Its runs on the two are state-identical (Lemma 3.16), so B is back at its start s₀ after u, after u′, and after u″ = bba, which agrees with u or u′ at every position. Reading ŵ = u u u″ u d c¹⁵, B returns to s₀ after each block and then rejects as on w; A₃ accepts ŵ, so L(A₃) is not contained in L(B). Each B rejects at most one of the 2ʳ words.

Footer: built this way for every ordered pair of distinct words of K′ᵣ, with u″ taking the other word's letter where they first differ, the hybrid ŵ is accepted by Aᵣ: checked for all 12, 56 and 240 pairs at r = 2, 3, 4. When u has an even number of b the hybrid is u u″ u u d c^μ, so that row 1 still reads the odd string.](../../assets/dfa-exponential-width/fig_03.png)
*The hybrid word ŵ = baa baa bba baa followed by d c¹⁵, in blocks u, u, u″, u with 1, 1, 2 and 1 letters b, u″ shaded. Below each block, A₃'s state after it: the selection row reads u and ends in p₃; parity row 1 reads u, odd, and ends in p̌¹₃; parity row 2 reads u″, even, and ends in p²₃; the first letter b of the last block takes it to the accepting sink p₊, so A₃ accepts ŵ. Below that, a hypothetical smaller DFA B goes from s₀ back to s₀ over every block, and then rejects ŵ as it rejects w.

Text: suppose one B in a decomposition of A₃ rejected both w = baa·d·c¹⁵ and w′ = bba·d·c¹⁵. Its runs on the two are state-identical (Lemma 3.16), so B is back at its start s₀ after u, after u′, and after u″ = bba, which agrees with u or u′ at every position. Reading ŵ = u u u″ u d c¹⁵, B returns to s₀ after each block and then rejects as on w; A₃ accepts ŵ, so L(A₃) is not contained in L(B). Each B rejects at most one of the 2ʳ words.

Footer: built this way for every ordered pair of distinct words of K′ᵣ, with u″ taking the other word's letter where they first differ, the hybrid ŵ is accepted by Aᵣ: checked for all 12, 56 and 240 pairs at r = 2, 3, 4. When u has an even number of b the hybrid is u u″ u u d c^μ, so that row 1 still reads the odd string.*

But \(u''\) has the opposite parity to \(u\), so \(\mathcal A_r\)'s parity rows accept \(\hat w\), and \(B\) was not in the decomposition after all. Each of the \(2^r\) words needs its own DFA, and a DFA rejecting one of them has \(|\mathcal A_r| - 1\) states, the most allowed.

^ finite languages

For acyclic DFAs, and so finite languages, the width is at most \(O(n^2 \log n)\) for \(n\) states; known decompositions used exponentially many. A family of \(4m + 7\) states over {a, b} needs \(m + 1\), so the bound cannot be sublinear. One accepting sink makes the jump to exponential.

![Above left: the acyclic DFA Ǎ₂ over a and b, 15 states, every state accepting but the sink q₃,₀. From q₀, b leads to q₁ and a to q₀,₀; from q₁, a leads to q₀,₀ and b to q₀,₁. Each row i = 0, 1, 2 runs q_i,0 to q_i,1 on a, to q_i,2 and q_i,3 on a or b, and on to the next row's first state on a or b; q_i,0 also jumps straight to the next row on b, and the last row ends in the sink.

Above right: the m + 1 = 3 rejected words w̌₂,ᵢ = b a a⁴ⁱ b a⁴⁽ᵐ⁻ⁱ⁾: babaaaaaaaa, baaaaabaaaa, baaaaaaaaab. Each run enters the sink on its last letter. Pumping the first letter up, or any factor down, gives an accepted word, so a smaller DFA rejecting one of them repeats no state on it, and no smaller DFA rejects two: the width of Ǎₘ is at least m + 1, with 4m + 7 states. Checked for m = 0 to 5: size, minimality, longest accepted word 4m + 5, and Lemma D.31.

Below: a table of width bounds by class, n the number of states. Unary DFAs: sublogarithmic upper bound, tight (Jecker, Kupferman, Mazzocchi 2020). Commutative permutation DFAs: linear upper, sublinear lower (Jecker, Mazzocchi, Wolf 2021). DFAs recognising ideals: upper bound linear in the alphabet size (Berry, Héam, Jecker, Totzke 2026). Acyclic DFAs, that is finite languages: O(n² log n) upper, previously exponential, and (n − 3)/4 lower (this paper). Acyclic DFAs with an accepting sink: 2^((n − 6)/5) lower (this paper). All DFAs: polynomial upper bound conjectured in 2015, exponential lower bound refuting it (this paper).](../../assets/dfa-exponential-width/fig_04.png)
*Above left: the acyclic DFA Ǎ₂ over a and b, 15 states, every state accepting but the sink q₃,₀. From q₀, b leads to q₁ and a to q₀,₀; from q₁, a leads to q₀,₀ and b to q₀,₁. Each row i = 0, 1, 2 runs q_i,0 to q_i,1 on a, to q_i,2 and q_i,3 on a or b, and on to the next row's first state on a or b; q_i,0 also jumps straight to the next row on b, and the last row ends in the sink.

Above right: the m + 1 = 3 rejected words w̌₂,ᵢ = b a a⁴ⁱ b a⁴⁽ᵐ⁻ⁱ⁾: babaaaaaaaa, baaaaabaaaa, baaaaaaaaab. Each run enters the sink on its last letter. Pumping the first letter up, or any factor down, gives an accepted word, so a smaller DFA rejecting one of them repeats no state on it, and no smaller DFA rejects two: the width of Ǎₘ is at least m + 1, with 4m + 7 states. Checked for m = 0 to 5: size, minimality, longest accepted word 4m + 5, and Lemma D.31.

Below: a table of width bounds by class, n the number of states. Unary DFAs: sublogarithmic upper bound, tight (Jecker, Kupferman, Mazzocchi 2020). Commutative permutation DFAs: linear upper, sublinear lower (Jecker, Mazzocchi, Wolf 2021). DFAs recognising ideals: upper bound linear in the alphabet size (Berry, Héam, Jecker, Totzke 2026). Acyclic DFAs, that is finite languages: \(O(n^2 \log n)\) upper, previously exponential, and \((n-3)/4\) lower (this paper). Acyclic DFAs with an accepting sink: \(2^{(n-6)/5}\) lower (this paper). All DFAs: polynomial upper bound conjectured in 2015, exponential lower bound refuting it (this paper).*

Exponential width does not settle the complexity. For the class of \(\mathcal A_r\), deciding primality is NP-complete, though every decomposition is exponentially large; in general, Prime-DFA stays between NP-hard and EXPSPACE.
