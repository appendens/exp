![Title and abstract of Words with Simple Burrows-Wheeler Transforms, by Jamie Simpson and Simon J. Puglisi (2008).

Words with simple Burrows-Wheeler Transforms

Jamie Simpson
Department of Mathematics and Statistics
Curtin University of Technology, Perth, WA 6850, Australia

and

Simon J. Puglisi
School of Computer Science and Information Technology
RMIT University, Melbourne, Victoria 3001,Australia

Submitted: Mar 17, 2008; Accepted: Jun 9, 2008; Published: Jun 20, 2008
Mathematics Subject Classifications: 68R15, 68W05

Abstract

Mantaci et al have shown that if a word x on the alphabet {a, b} has a Burrows-Wheeler Transform of the form bⁱaʲ then x is a conjugate or a power of a conjugate of a standard word. We give an alternative proof of this result and describe words on the alphabet {a, b, c} whose transforms have the form cⁱbʲaᵏ. These words have some common properties with standard words. We also present some results about words on larger alphabets having similar properties.](../../assets/simple-bwt/abstract.png)
*Title and abstract of Words with Simple Burrows-Wheeler Transforms, by Jamie Simpson and Simon J. Puglisi (2008).

Words with simple Burrows-Wheeler Transforms

Jamie Simpson
Department of Mathematics and Statistics
Curtin University of Technology, Perth, WA 6850, Australia

and

Simon J. Puglisi
School of Computer Science and Information Technology
RMIT University, Melbourne, Victoria 3001,Australia

Submitted: Mar 17, 2008; Accepted: Jun 9, 2008; Published: Jun 20, 2008
Mathematics Subject Classifications: 68R15, 68W05

Abstract

Mantaci et al have shown that if a word x on the alphabet {a, b} has a Burrows-Wheeler Transform of the form bⁱaʲ then x is a conjugate or a power of a conjugate of a standard word. We give an alternative proof of this result and describe words on the alphabet {a, b, c} whose transforms have the form cⁱbʲaᵏ. These words have some common properties with standard words. We also present some results about words on larger alphabets having similar properties.*

📄 Simpson & Puglisi (2008) Words with Simple Burrows-Wheeler Transforms https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r83

^ two letters

The Burrows–Wheeler transform sorts a word's rotations and reads off their last letters. A compressor's best case is a transform with each letter in one block. Simpson and Puglisi ask exactly which words achieve this, taking a two-letter result of Mantaci et al. to three letters.

![The sorted rotations of three words, one row per rotation, with the last column coloured by letter. For bbabbba the last column reads bbbbbaa, which is b⁵a². For cacbca it reads cccbaa, c³ba². For cbcacca it reads ccccbaa, c⁴ba². In each case every letter of the transform sits in a single block, in reverse alphabetical order.](../../assets/simple-bwt/fig_01.png)
*The sorted rotations of three words, one row per rotation, with the last column coloured by letter. For bbabbba the last column reads bbbbbaa, which is \(b^5a^2\). For cacbca it reads cccbaa, \(c^3ba^2\). For cbcacca it reads ccccbaa, \(c^4ba^2\). In each case every letter of the transform sits in a single block, in reverse alphabetical order.*

On \(\{a, b\}\), a transform \(b^i a^j\) with \(i\) and \(j\) coprime comes exactly from rotations of standard words, the finite building blocks of Sturmian words. If \(\gcd(i, j) = d > 1\) the word is a \(d\)-th power, since a \(d\)-th power repeats each letter of its root's transform \(d\) times.

The new proof builds standard words from \(a\) and \(b\) with two morphisms, \(a \mapsto a,\ b \mapsto ab\) and \(a \mapsto ba,\ b \mapsto b\), which keep equal-length words in order. Each step keeps the transform in two blocks and adds one letter count to the other: Euclid's algorithm, run backwards.

^ three letters

Three letters are harder. Words with transform \(c^i b^j a^k\) (Type I) grow from two-letter standard words under three maps: swapping \(a\) and \(c\); \(a \mapsto a,\ b \mapsto ab,\ c \mapsto ac\); and \(\psi\), which inserts \(b\)'s into the factors \(aa\), \(cc\), \(ba\) and \(bc\). The Type I words are exactly their rotations and powers.

![Two theorem statements from page 11 of the paper. Theorem 3.11: the Type I words are precisely the conjugates of those in T and the powers of these conjugates. Theorem 3.12: the vector [i, j, k] is the Parikh vector of a Type I word if and only if gcd(i, j, k) = gcd(i + j, j + k).](../../assets/simple-bwt/fig_02.png)
*Two theorem statements from page 11 of the paper. Theorem 3.11: the Type I words are precisely the conjugates of those in \(T\) and the powers of these conjugates. Theorem 3.12: the vector \([i, j, k]\) is the Parikh vector of a Type I word if and only if \(\gcd(i, j, k) = \gcd(i + j, j + k)\).*

Which letter counts occur? A Type I word with \(i\) \(a\)'s, \(j\) \(b\)'s and \(k\) \(c\)'s exists if and only if \(\gcd(i, j, k) = \gcd(i + j, j + k)\). The converse is constructive: four cases strip letters away as in Euclid's algorithm. An exhaustive search over every word up to length 14 agrees.

![Two triangular grids of letter counts, for words of length 12 and length 14. Each point is a triple of counts of a, b and c, with the corners standing for words of a single letter. A point is filled when some word with those counts has a transform made of a block of c's, then b's, then a's. Length 12 has 84 of 91 triples filled and length 14 has 100 of 120. The empty points fall in scattered positions inside the triangle, never on its edges, and an exhaustive search over all 3ⁿ words agrees exactly with the condition gcd(i, j, k) = gcd(i + j, j + k).](../../assets/simple-bwt/fig_03.png)
*Two triangular grids of letter counts, for words of length 12 and length 14. Each point is a triple of counts of \(a\), \(b\) and \(c\), with the corners standing for words of a single letter. A point is filled when some word with those counts has a transform made of a block of \(c\)'s, then \(b\)'s, then \(a\)'s. Length 12 has 84 of 91 triples filled and length 14 has 100 of 120. The empty points fall in scattered positions inside the triangle, never on its edges, and an exhaustive search over all \(3^n\) words agrees exactly with the condition \(\gcd(i, j, k) = \gcd(i + j, j + k)\).*

^ palindromes and open cases

Every such word splits into two palindromes, \(uv\). That holds on any alphabet: when the transform is one block per letter in reverse order, the \(i\)-th sorted rotation is the reverse of the \((n+1-i)\)-th, and a word on \(k\) letters has at most \((k-1)n + 1\) distinct factors of length \(n\).

![A table of eleven words from the paper's generating set T, each with its transform and a split into two palindromes. baca has transform cbaa and splits as b · aca; cbbca, ccbba, cbbc · a; cbcacca, ccccbaa, cbc · acca; bbabbaca, cbbbbaaa, bbabb · aca; ccaccbcca, ccccccbaa, cc · accbcca; babacabaca, ccbbbaaaaa, bab · acabaca; acabacabaca, cccbbaaaaaa, the empty word · acabacabaca; ababaacaaca, ccbbaaaaaaa, ababa · acaaca; bbabbbabbaca, cbbbbbbbaaaa, bbabbbabb · aca; cbcacbcacbcbca, cccccccbbbbaaa, cbcacbc · acbcbca; and ccccaccccbcccca, ccccccccccccbaa, cccc · accccbcccca. Every transform is a block of c's, then b's, then a's.](../../assets/simple-bwt/fig_04.png)
*A table of eleven words from the paper's generating set T, each with its transform and a split into two palindromes. baca has transform cbaa and splits as b · aca; cbbca, ccbba, cbbc · a; cbcacca, ccccbaa, cbc · acca; bbabbaca, cbbbbaaa, bbabb · aca; ccaccbcca, ccccccbaa, cc · accbcca; babacabaca, ccbbbaaaaa, bab · acabaca; acabacabaca, cccbbaaaaaa, the empty word · acabacabaca; ababaacaaca, ccbbaaaaaaa, ababa · acaaca; bbabbbabbaca, cbbbbbbbaaaa, bbabbbabb · aca; cbcacbcacbcbca, cccccccbbbbaaa, cbcacbc · acbcbca; and ccccaccccbcccca, ccccccccccccbaa, cccc · accccbcccca. Every transform is a block of c's, then b's, then a's.*

The other orders stay open: transforms \(c^i a^j b^k\) and \(b^i c^j a^k\), from words like abcbc and bacbabba, mostly lack the palindrome split, and larger alphabets are uncharacterised. Words clustered this way were later named perfectly clustering, and tied to interval exchanges.
