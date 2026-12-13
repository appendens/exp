---
title: "De Bruijn Sequences: from Games to Shift-Rules to a Proof of the Fredricksen-Kessler-Maiorana Theorem"
authors:
  - Gal Amram
  - Amir Rubin
  - Yotam Svoray
  - Gera Weiss
year: 2025
url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i3p11
posted: 2026-12-12 19:24
tw:
bsky:
---

![Title and abstract of De Bruijn Sequences: from Games to Shift-Rules to a Proof of the Fredricksen-Kessler-Maiorana Theorem, by Gal Amram, Amir Rubin, Yotam Svoray and Gera Weiss (2025).

De Bruijn Sequences: from Games to Shift-Rules to a
Proof of the Fredricksen-Kessler-Maiorana Theorem
Gal Amram
Amir Rubin
Yotam Svoray
Gera Weiss
Submitted: Nov 20, 2024; Accepted: Jun 19, 2025; Published: Jul 18, 2025
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

We present a combinatorial game and propose efficiently computable optimal strategies. We then show how these strategies can be translated to efficiently computable shift-rules for the well known prefer-max and prefer-min De Bruijn sequences, in both forward and backward directions. Using these shift-rules, we provide a new proof of the well known theorem by Fredricksen, Kessler, and Maiorana on De Bruijn sequences and Lyndon words.
Mathematics Subject Classifications: 68R15, 68R10, 91A68](../../assets/de-bruijn-games/abstract.png)
*Title and abstract of De Bruijn Sequences: from Games to Shift-Rules to a Proof of the Fredricksen-Kessler-Maiorana Theorem, by Gal Amram, Amir Rubin, Yotam Svoray and Gera Weiss (2025).

De Bruijn Sequences: from Games to Shift-Rules to a
Proof of the Fredricksen-Kessler-Maiorana Theorem
Gal Amram
Amir Rubin
Yotam Svoray
Gera Weiss
Submitted: Nov 20, 2024; Accepted: Jun 19, 2025; Published: Jul 18, 2025
© The authors. Released under the CC BY-ND license (International 4.0).

Abstract

We present a combinatorial game and propose efficiently computable optimal strategies. We then show how these strategies can be translated to efficiently computable shift-rules for the well known prefer-max and prefer-min De Bruijn sequences, in both forward and backward directions. Using these shift-rules, we provide a new proof of the well known theorem by Fredricksen, Kessler, and Maiorana on De Bruijn sequences and Lyndon words.
Mathematics Subject Classifications: 68R15, 68R10, 91A68*

📄 Amram et al. (2025) De Bruijn Sequences: from Games to Shift-Rules to a Proof of the Fredricksen-Kessler-Maiorana Theorem https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i3p11

^ greedy and shift-rules

A de Bruijn sequence of order n over k symbols is a cycle of length kⁿ containing every length-n word once. Prefer-max builds one greedily: start at 0ⁿ and append the largest symbol whose new window has not yet appeared. Prefer-min starts at (k−1)ⁿ and prefers the smallest.

![Left, the prefer-max de Bruijn cycle for k = 3 and n = 3 drawn as a ring of 27 coloured symbols, 000222122021121020120011101, in which every length-3 word appears once as a cyclic window. Right, the greedy rule: start from 000 and append the largest symbol whose new final window is unseen, giving 0002, 00022, 000222, then 2221 because 222 is already seen; prefer-min starts from 222 and appends the smallest. A note says the greedy construction needs a table of all windows seen, while a shift-rule needs only the current window, for instance 221 followed by 212, in O(n) time.](../../assets/de-bruijn-games/fig_01.png)
*Left, the prefer-max de Bruijn cycle for k = 3 and n = 3 drawn as a ring of 27 coloured symbols, 000222122021121020120011101, in which every length-3 word appears once as a cyclic window. Right, the greedy rule: start from 000 and append the largest symbol whose new final window is unseen, giving 0002, 00022, 000222, then 2221 because 222 is already seen; prefer-min starts from 222 and appends the smallest. A note says the greedy construction needs a table of all windows seen, while a shift-rule needs only the current window, for instance 221 followed by 212, in O(n) time.*

The greedy construction keeps a table of every window seen. A shift-rule needs only the current window: given it, return the next window in the cycle. Amram, Rubin, Svoray and Weiss give O(n)-time shift-rules for prefer-max and prefer-min, forwards and backwards.

^ the game

They get there through a game. A window starts at 0ⁿ and steps backwards once per turn: Bob may raise its last symbol by one, otherwise Alice decides whether the new front symbol is 0 or a copy of the last. Bob wins by forcing a repeat, Alice by returning to 0ⁿ early.

A tie means every one of the kⁿ windows was visited exactly once before the return: a de Bruijn cycle. The strategies that trace prefer-max backwards tie, and each is the only non-losing strategy for its player.

![Two plays of the game in which both players use optimal strategies, drawn as rows of windows joined by arrows labelled with the move. For k = 2, n = 3: 000, 100 (Bob +1), 010 (Alice copies), 101 (Bob +1), 110 (Alice copies), 111 (Bob +1), 011 (Alice 0), 001 (Alice 0), 000 (Alice 0), visiting all 8 windows. For k = 3, n = 2: 00, 10, 11, 01, 20, 12, 21, 22, 02, 00, visiting all 9. A note explains the moves and that the path is the prefer-max cycle run backwards.](../../assets/de-bruijn-games/fig_02.png)
*Two plays of the game in which both players use optimal strategies, drawn as rows of windows joined by arrows labelled with the move. For k = 2, n = 3: 000, 100 (Bob +1), 010 (Alice copies), 101 (Bob +1), 110 (Alice copies), 111 (Bob +1), 011 (Alice 0), 001 (Alice 0), 000 (Alice 0), visiting all 8 windows. For k = 3, n = 2: 00, 10, 11, 01, 20, 12, 21, 22, 02, 00, visiting all 9. A note explains the moves and that the path is the prefer-max cycle run backwards.*

^ reading off the rules

Alice's strategy is explicit. A†(s) = 1 when s = 0ˡwσ with σ ≠ 0 and moving the leading zeros to the end gives the largest rotation of s, which takes O(n) to check. Counting shows it marks exactly one word in each necklace other than 0ⁿ.

![Left, the ten words s of length 3 over {0, 1, 2} with A†(s) = 1, each beside the rotation obtained by moving its leading zeros to the end, which is its largest rotation: 001 to 100, 002 to 200, 011 to 110, 021 to 210, 022 to 220, 111, 201, 211, 221 and 222 unchanged. Right, a table showing that the number of marked words equals the number of necklaces minus one: 3 for k = 2, n = 3; 5 for n = 4; 13 for n = 6; 10 for k = 3, n = 3; 23 for k = 3, n = 4; 23 for k = 4, n = 3.](../../assets/de-bruijn-games/fig_03.png)
*Left, the ten words s of length 3 over {0, 1, 2} with A†(s) = 1, each beside the rotation obtained by moving its leading zeros to the end, which is its largest rotation: 001 to 100, 002 to 200, 011 to 110, 021 to 210, 022 to 220, 111, 201, 211, 221 and 222 unchanged. Right, a table showing that the number of marked words equals the number of necklaces minus one: 3 for k = 2, n = 3; 5 for n = 4; 13 for n = 6; 10 for k = 3, n = 3; 23 for k = 3, n = 4; 23 for k = 4, n = 3.*

The backward shift-rule reads off the play: the predecessor of xσ is (σ+1)x if σ < k−1 and A†(x(σ+1)) = 1, otherwise 0x if A†(xσ) = 1, otherwise σx. Inverting it gives the forward rule, and swapping each symbol c for k−1−c gives both rules for prefer-min.

^ Lyndon words

The Fredricksen–Kessler–Maiorana theorem: concatenating in lexicographic order the Lyndon words whose length divides n gives a de Bruijn sequence. Amram et al. had a shift-rule next for that concatenation; next turns out to be prefer-min's forward rule, so the two coincide.

For k = 2, n = 4 the Lyndon words 0, 0001, 0011, 01, 0111, 1 concatenate to 0000100110101111. Swapping 0 and 1 gives 1111011001010000, which is the prefer-max cycle 0000111101100101 read from its fifth symbol.

^ a check

Implementing both rules and testing them against every window of the greedy prefer-max cycle: correct in both directions for k = 2 up to n = 7, k = 3 up to n = 5 and k = 4 up to n = 4, with the Lyndon concatenation matching prefer-min each time.

![A verification table. For k = 2 with n from 1 to 7 (2 to 128 windows), k = 3 with n from 1 to 5 (3 to 243 windows) and k = 4 with n from 1 to 4 (4 to 256 windows), the forward and backward shift-rules return the true neighbour of every window of the greedy prefer-max cycle, and the concatenated Lyndon words equal the prefer-min cycle up to rotation for every n.](../../assets/de-bruijn-games/fig_04.png)
*A verification table. For k = 2 with n from 1 to 7 (2 to 128 windows), k = 3 with n from 1 to 5 (3 to 243 windows) and k = 4 with n from 1 to 4 (4 to 256 windows), the forward and backward shift-rules return the true neighbour of every window of the greedy prefer-max cycle, and the concatenated Lyndon words equal the prefer-min cycle up to rotation for every n.*
