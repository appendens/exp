![Title and abstract of Characterizations of perfectly clustering words, by Mélodie Lapointe and Christophe Reutenauer (2025).

Characterizations of perfectly clustering words
Mélodie Lapointe
Christophe Reutenauer
Submitted: Mar 5, 2024; Accepted: May 6, 2025; Published: Jul 4, 2025
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

Perfectly clustering words are one of many possible generalizations of Christoffel words. In this article, we propose a factorization of a perfectly clustering word on a n letters alphabet into a product of n − 1 palindromes with a letter between each of them. This factorization allows us to generalize two combinatorial characterization of Christoffel words due to Pirillo (1999) and de Luca and Mignosi (1994).
Mathematics Subject Classifications: 68R15](../../assets/perfectly-clustering/abstract.png)
*Title and abstract of Characterizations of perfectly clustering words, by Mélodie Lapointe and Christophe Reutenauer (2025).

Characterizations of perfectly clustering words
Mélodie Lapointe
Christophe Reutenauer
Submitted: Mar 5, 2024; Accepted: May 6, 2025; Published: Jul 4, 2025
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

Perfectly clustering words are one of many possible generalizations of Christoffel words. In this article, we propose a factorization of a perfectly clustering word on a n letters alphabet into a product of n − 1 palindromes with a letter between each of them. This factorization allows us to generalize two combinatorial characterization of Christoffel words due to Pirillo (1999) and de Luca and Mignosi (1994).
Mathematics Subject Classifications: 68R15*

📄 Lapointe & Reutenauer (2025) Characterizations of Perfectly Clustering Words https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i3p8

^ clustering words

Sort a word's rotations and read the last column: the Burrows–Wheeler transform. A word is perfectly clustering when the column runs through the alphabet backwards, one block per letter, as acacacbbbc gives ccccbbbaaa. Lapointe and Reutenauer build them round palindromes.

On two letters these are the Christoffel words and their rotations, the discretised lines behind every simple two-letter transform. On more letters a theorem of Ferenczi and Zamboni says they are exactly the words that encode a symmetric discrete interval exchange.

Cut \(1,\dots,n\) into blocks \(I_1,\dots,I_k\), one per letter, and lay the same lengths out in reverse as \(J_1,\dots,J_k\). Send each \(I_h\) onto \(J_h\) in order. When the map is a single cycle, the letters met along it spell a perfectly clustering word: \((3,3,4)\) gives acacacbbbc.

![A symmetric discrete interval exchange on ten points for the composition (3, 3, 4). The top row is split into I₁ = {1, 2, 3} for a, I₂ = {4, 5, 6} for b and I₃ = {7, …, 10} for c. The bottom row lays the same lengths out in reverse, J₁ = {1, …, 4}, J₂ = {5, 6, 7}, J₃ = {8, 9, 10}, and arrows carry each I_h onto J_h in order. Following the map from 1 gives the cycle 1 → 8 → 2 → 9 → 3 → 10 → 4 → 5 → 6 → 7, whose letters spell acacacbbbc, with transform ccccbbbaaa.](../../assets/perfectly-clustering/fig_01.png)
*A symmetric discrete interval exchange on ten points for the composition \((3, 3, 4)\). The top row is split into \(I_1 = \{1, 2, 3\}\) for a, \(I_2 = \{4, 5, 6\}\) for b and \(I_3 = \{7, \dots, 10\}\) for c. The bottom row lays the same lengths out in reverse, \(J_1 = \{1, \dots, 4\}\), \(J_2 = \{5, 6, 7\}\), \(J_3 = \{8, 9, 10\}\), and arrows carry each \(I_h\) onto \(J_h\) in order. Following the map from 1 gives the cycle \(1 \to 8 \to 2 \to 9 \to 3 \to 10 \to 4 \to 5 \to 6 \to 7\), whose letters spell acacacbbbc, with transform ccccbbbaaa.*

^ the theorem

Order the alphabet \(a_1 < \cdots < a_k\). A special factorisation \(w = a_1\pi_1a_2\pi_2\cdots\pi_{k-1}a_k\) starts at the smallest letter, ends at the largest and passes each letter once in order, with any words \(\pi_i\) in the gaps. Reading the pieces backwards gives \(W = a_k\pi_{k-1}\cdots\pi_1a_1\).

Theorem 7: a primitive \(w\) is a perfectly clustering Lyndon word exactly when it is a product of two palindromes with a special factorisation whose gaps are all palindromes, and exactly when it has a special factorisation making \(w\) and \(W\) rotations of each other.

![The definition of special factorisation and the statement of Theorem 7, from page 7 of the paper. For a primitive word w on a totally ordered finite alphabet, these are equivalent: (i) w is a perfectly clustering Lyndon word; (ii) w is a product of two palindromes and has a palindromic special factorisation; (iii) w has a special factorisation a₁π₁a₂π₂⋯π_{k−1}a_k such that w is conjugate to W = a_kπ_{k−1}⋯π₂a₂π₁a₁.](../../assets/perfectly-clustering/fig_02.png)
*The definition of special factorisation and the statement of Theorem 7, from page 7 of the paper. For a primitive word \(w\) on a totally ordered finite alphabet, these are equivalent: (i) \(w\) is a perfectly clustering Lyndon word; (ii) \(w\) is a product of two palindromes and has a palindromic special factorisation; (iii) \(w\) has a special factorisation \(a_1\pi_1a_2\pi_2\cdots\pi_{k-1}a_k\) such that \(w\) is conjugate to \(W = a_k\pi_{k-1}\cdots\pi_2a_2\pi_1a_1\).*

With two letters the factorisation is \(w = amb\), and the conditions become two classical tests for Christoffel words: de Luca and Mignosi's (\(amb\) is a product of two palindromes and \(m\) is one) and Pirillo's (\(amb\) and \(bma\) are conjugate). Theorem 7 carries both to any alphabet.

^ examples and counts

Both halves of the second condition matter. acbcbcc factorises as a·c·b·cbc·c with palindromic gaps, yet is no product of two palindromes; abcb = a·bcb is one, yet no gaps fit. Neither clusters: their transforms are ccccabb and bcab.

![A table of seven Lyndon words with their special factorisations, splits into two palindromes and transforms. Five are perfectly clustering: aaabaab = a·aabaa·b = aaa·baab, transform bbaaaaa; acacacbbbc = a·cacac·b·bb·c = acaca·cbbbc, ccccbbbaaa; aacababac = a·aca·b·aba·c = aa·cababac, ccbbaaaaa; adadbccbccbd = a·dad·b·c·c·bccb·d = ada·dbccbccbd, dddccccbbbaa; acacbbbcacad = a·cac·b·bb·c·aca·d = acacbbbcaca·d, dccccbbbaaaa. Two are not: acbcbcc has the palindromic factorisation a·c·b·cbc·c but is not a product of two palindromes, and its transform is ccccabb; abcb = a·bcb is a product of two palindromes but has no palindromic special factorisation, and its transform is bcab.](../../assets/perfectly-clustering/fig_03.png)
*A table of seven Lyndon words with their special factorisations, splits into two palindromes and transforms. Five are perfectly clustering: aaabaab = a·aabaa·b = aaa·baab, transform bbaaaaa; acacacbbbc = a·cacac·b·bb·c = acaca·cbbbc, ccccbbbaaa; aacababac = a·aca·b·aba·c = aa·cababac, ccbbaaaaa; adadbccbccbd = a·dad·b·c·c·bccb·d = ada·dbccbccbd, dddccccbbbaa; acacbbbcacad = a·cac·b·bb·c·aca·d = acacbbbcaca·d, dccccbbbaaaa. Two are not: acbcbcc has the palindromic factorisation a·c·b·cbc·c but is not a product of two palindromes, and its transform is ccccabb; abcb = a·bcb is a product of two palindromes but has no palindromic special factorisation, and its transform is bcab.*

The factorisation is unique, and its empty gaps record balance: \(\pi_s\) is empty exactly when \(a_1,\dots,a_s\) occur in \(w\) as often as \(a_{s+1},\dots,a_k\) together. In abac two a's balance one b and one c, so abac = a·b·a·c with \(\pi_1\) empty and \(\pi_2 = a\).

Brute force agrees. Over all Lyndon words on a, b, c of lengths 2 to 12 using at least two letters, the three conditions select the same words every time, and the selection stays thin: 50 of the 44,220 words of length 12.

![A bar chart on a logarithmic scale, by length from 2 to 12, of the Lyndon words on a, b, c that use at least two letters, against those that are perfectly clustering. The totals grow from 3 to 44,220; the perfectly clustering counts are 3, 6, 8, 14, 14, 24, 26, 34, 36, 52 and 50. At every length the three conditions of Theorem 7 select exactly the same words.](../../assets/perfectly-clustering/fig_04.png)
*A bar chart on a logarithmic scale, by length from 2 to 12, of the Lyndon words on a, b, c that use at least two letters, against those that are perfectly clustering. The totals grow from 3 to 44,220; the perfectly clustering counts are 3, 6, 8, 14, 14, 24, 26, 34, 36, 52 and 50. At every length the three conditions of Theorem 7 select exactly the same words.*

^ the proof

The proof runs through automorphisms of the free group, introduced by Lapointe, which build perfectly clustering words from shorter ones. The authors ask for a direct proof from the definition, or from interval exchanges alone.
