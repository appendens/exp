![Title and abstract of At the Limits of Computability: Steps Towards Autonomous AI Discovery on the Busy Beaver Frontier, by Marco Dos Santos, Vivek Veeriah, Alex Havrilla, Andrew Bolt, Goran Zuzic, Satinder Singh and Tom Zahavy (2026).

At the Limits of Computability: Steps Towards
Autonomous AI Discovery on the Busy Beaver
Frontier

Marco Dos Santos¹˒², Vivek Veeriah¹, Alex Havrilla¹, Andrew Bolt¹, Goran Zuzic¹, Satinder Singh¹ and Tom
Zahavy¹. ¹ Google DeepMind, ² University of Cambridge. Work done at Google DeepMind.

Recent breakthroughs in AI for mathematics—ranging from Olympiad medal performances to resolving
long-standing open conjectures—have rapidly expanded what automated systems can achieve. Yet these
successes primarily concern predefined, human-formulated problems, leaving open how AI systems can
autonomously uncover mathematical structure and formulate new questions. To push beyond static
challenges, we explore the Busy Beaver (BB) domain, an uncomputable frontier that is fundamentally
open-ended. Because no algorithm can compute the Busy Beaver number BB(n) for every n, this domain
provides a natural setting for sustained exploration through mathematical conjecture and proof. In
this paper, we introduce a Gemini-based agentic pipeline that automatically discovers accelerations of
Turing machines, expressed as compact mathematical rules summarizing many execution steps. Our
system integrates pattern recognition, automated conjecturing, informal mathematical reasoning, and
formal theorem proving in Lean. With this framework, our system autonomously discovered and formally
verified novel Collatz-like accelerations for eleven machines in BB(6). Subject to community acceptance,
we provisionally classify these machines as Cryptids, namely machines whose blank-tape executions
admit exact, compact mathematical descriptions but whose halting behavior remains unresolved. These
results advance the analysis of BB(6) holdouts on the Busy Beaver frontier and demonstrate the potential
of autonomous AI systems for open-ended mathematical discovery in fundamental computer science.](../../assets/busy-beaver-cryptids/abstract.png)
*Title and abstract of At the Limits of Computability: Steps Towards Autonomous AI Discovery on the Busy Beaver Frontier, by Marco Dos Santos, Vivek Veeriah, Alex Havrilla, Andrew Bolt, Goran Zuzic, Satinder Singh and Tom Zahavy (2026).

At the Limits of Computability: Steps Towards
Autonomous AI Discovery on the Busy Beaver
Frontier

Marco Dos Santos¹˒², Vivek Veeriah¹, Alex Havrilla¹, Andrew Bolt¹, Goran Zuzic¹, Satinder Singh¹ and Tom
Zahavy¹. ¹ Google DeepMind, ² University of Cambridge. Work done at Google DeepMind.

Recent breakthroughs in AI for mathematics—ranging from Olympiad medal performances to resolving
long-standing open conjectures—have rapidly expanded what automated systems can achieve. Yet these
successes primarily concern predefined, human-formulated problems, leaving open how AI systems can
autonomously uncover mathematical structure and formulate new questions. To push beyond static
challenges, we explore the Busy Beaver (BB) domain, an uncomputable frontier that is fundamentally
open-ended. Because no algorithm can compute the Busy Beaver number BB(n) for every n, this domain
provides a natural setting for sustained exploration through mathematical conjecture and proof. In
this paper, we introduce a Gemini-based agentic pipeline that automatically discovers accelerations of
Turing machines, expressed as compact mathematical rules summarizing many execution steps. Our
system integrates pattern recognition, automated conjecturing, informal mathematical reasoning, and
formal theorem proving in Lean. With this framework, our system autonomously discovered and formally
verified novel Collatz-like accelerations for eleven machines in BB(6). Subject to community acceptance,
we provisionally classify these machines as Cryptids, namely machines whose blank-tape executions
admit exact, compact mathematical descriptions but whose halting behavior remains unresolved. These
results advance the analysis of BB(6) holdouts on the Busy Beaver frontier and demonstrate the potential
of autonomous AI systems for open-ended mathematical discovery in fundamental computer science.*

📄 Dos Santos et al. (2026) At the Limits of Computability: Steps Towards Autonomous AI Discovery on the Busy Beaver Frontier https://arxiv.org/abs/2610.22603

^ a frontier with no end

\(\mathrm{BB}(n)\) is the longest that any \(n\)-state, two-symbol Turing machine runs on a blank tape before halting. It is uncomputable: knowing \(\mathrm{BB}(n)\) would decide halting for every \(n\)-state machine. \(\mathrm{BB}(5) = 47{,}176{,}870\) was settled by an online collaboration.

Settling \(\mathrm{BB}(6)\) means deciding 1,094 holdouts, six-state machines whose fate from a blank tape is unknown. Some are Cryptids: their runs have an exact arithmetic description, but whether that arithmetic ever halts is an open problem, often of Collatz type.

^ Antihydra

Antihydra is the standard example. Write \(A(a, b)\) for the tape \(0^\infty\, 1^a\, 0\, 1^b\, E{>}\, 0^\infty\). From a blank tape it reaches \(A(0, 4)\) at step 11, then a new \(A\) at the end of each long sweep of the head: \(A(2, 8)\), \(A(4, 14)\), \(A(6, 23)\).

![A space-time diagram of Antihydra, 1RB1RA_0LC1LE_1LD1LC_1LA0LB_1LF1RE_---0RA, for its first 420 steps from a blank tape, time running left to right and tape cells up the side: cells holding 1 are dark, and dots coloured by state mark the head. The head sweeps back and forth across a growing block of 1s with a 0 inside it.

Dotted lines mark steps 11, 58, 169 and 419, where the head, in state E, has just passed the right end of the 1s and the tape reads 0^∞ 1^a 0 1^b E> 0^∞ with (a, b) = (0, 4), (2, 8), (4, 14) and (6, 23). They are labelled A(0, 4), A(2, 8), A(4, 14) and A(6, 23), each with its compressed form, such as 0^∞ 1² 0 1⁸ E> 0^∞.](../../assets/busy-beaver-cryptids/fig_01.png)
*A space-time diagram of Antihydra, 1RB1RA_0LC1LE_1LD1LC_1LA0LB_1LF1RE_---0RA, for its first 420 steps from a blank tape, time running left to right and tape cells up the side: cells holding 1 are dark, and dots coloured by state mark the head. The head sweeps back and forth across a growing block of 1s with a 0 inside it.

Dotted lines mark steps 11, 58, 169 and 419, where the head, in state E, has just passed the right end of the 1s and the tape reads \(0^\infty\, 1^a\, 0\, 1^b\, E{>}\, 0^\infty\) with \((a, b) = (0, 4), (2, 8), (4, 14)\) and \((6, 23)\). They are labelled A(0, 4), A(2, 8), A(4, 14) and A(6, 23), each with its compressed form, such as \(0^\infty\, 1^2\, 0\, 1^8\, E{>}\, 0^\infty\).*

Each sweep is one rule on \((a, b)\). For \(b = 2k\), \(A(a, b) \to A(a+2, 3k+2)\) in \(2a + 3k^2 + 12k + 11\) steps. For \(b = 2k+1\), \(A(a, b) \to A(a-1, 3k+3)\), or halts if \(a = 0\). The predicted step counts match the raw machine exactly.

Both rules send \(b\) to \(\lfloor 3b/2 \rfloor + 2\), so Antihydra halts iff the odd values of \(b\) ever outnumber twice the even ones. If parities behaved like coin flips, \(a\) would drift upward and halting would be vanishingly unlikely, but no one can prove it.

![Left, a table of Antihydra's first 13 macro-transitions from A(0, 4) at step 11, each row giving the parity of b, the configuration reached, the number of raw steps the rule predicts, and the step at which it is reached: A(2, 8) at 58, A(4, 14) at 169, A(6, 23) at 419, A(5, 36) at 919, A(7, 56) at 2,128, and so on to A(11, 1527) at 1,405,105. Every row matches a direct simulation of the machine.

Right, above: a over the first 200 macro-steps, rising by 2 when b is even and falling by 1 when b is odd, far above the halting line at 0. Below: a over 5,000 macro-steps, with 2,533 even values of b and 2,467 odd, ending at a = 2,599 just above the line n/2; the raw machine would by then have taken about 10¹⁷⁶² steps.](../../assets/busy-beaver-cryptids/fig_02.png)
*Left, a table of Antihydra's first 13 macro-transitions from A(0, 4) at step 11, each row giving the parity of b, the configuration reached, the number of raw steps the rule predicts, and the step at which it is reached: A(2, 8) at 58, A(4, 14) at 169, A(6, 23) at 419, A(5, 36) at 919, A(7, 56) at 2,128, and so on to A(11, 1527) at 1,405,105. Every row matches a direct simulation of the machine.

Right, above: a over the first 200 macro-steps, rising by 2 when b is even and falling by 1 when b is odd, far above the halting line at 0. Below: a over 5,000 macro-steps, with 2,533 even values of b and 2,467 odd, ending at a = 2,599 just above the line n/2; the raw machine would by then have taken about \(10^{1762}\) steps.*

^ from runs to rules to proofs

Dos Santos and coauthors automate the search for such rules with Gemini 3.1 Pro. Simulate 5 million steps, compress each tape into repeated blocks with exponents, strip the exponents to get patterns, and keep the 100 most frequent.

For each pattern the model writes code taking one occurrence's exponents to the next, and probes cases with a simulator: for Antihydra it finds the halting branch, which the blank-tape run never shows. Only code predicting every transition goes on.

Each rule then gets an informal proof, critiqued until both correctness and format score full marks, and a Lean 4 proof by a team of agents, who may repair the rules but not the machine. The rules must be closed: every output halts or matches some rule.

![The four stages of the pipeline, each shown on Antihydra. 1, pattern detection: simulate 5×10⁶ steps; compress each configuration, so 0^∞ 11011111111 E> 0^∞ becomes 0^∞ 1² 0 1⁸ E> 0^∞; strip the exponents to the pattern ((1,0,1,E), RIGHT); keep the 100 patterns with most configurations. 2, conjecturing: from observed transitions such as (2,1,8) → (4,1,14) and (4,1,14) → (6,1,23), the model writes a function, z even giving (x+2, 1, 3z/2+2) and z odd giving (x−1, 1, 3(z−1)/2+3), and by probing x = 0 with z odd it finds that the machine halts there, a branch never seen in the run.

3, informal proof: the code must predict 100% of transitions, real and probed; each rule gets a proof tracking the tape, scored by a critic for correctness and for format, each 0, ½ or 1, for up to 4 rounds, and is accepted only at 1 and 1. 4, Lean 4 proof: machine and start fixed, rules may be repaired; each rule proved from the transition table; closure: the start and every rule's output halt or match a rule; no sorry and no new axioms; the statements checked by hand. The outcome is a proved exact acceleration: the machine halts, runs forever, or, as for all eleven new machines, its halting becomes an open arithmetic question.](../../assets/busy-beaver-cryptids/fig_03.png)
*The four stages of the pipeline, each shown on Antihydra. 1, pattern detection: simulate 5×10⁶ steps; compress each configuration, so 0^∞ 11011111111 E> 0^∞ becomes 0^∞ 1² 0 1⁸ E> 0^∞; strip the exponents to the pattern ((1,0,1,E), RIGHT); keep the 100 patterns with most configurations. 2, conjecturing: from observed transitions such as (2,1,8) → (4,1,14) and (4,1,14) → (6,1,23), the model writes a function, z even giving (x+2, 1, 3z/2+2) and z odd giving (x−1, 1, 3(z−1)/2+3), and by probing x = 0 with z odd it finds that the machine halts there, a branch never seen in the run.

3, informal proof: the code must predict 100% of transitions, real and probed; each rule gets a proof tracking the tape, scored by a critic for correctness and for format, each 0, ½ or 1, for up to 4 rounds, and is accepted only at 1 and 1. 4, Lean 4 proof: machine and start fixed, rules may be repaired; each rule proved from the transition table; closure: the start and every rule's output halt or match a rule; no sorry and no new axioms; the statements checked by hand. The outcome is a proved exact acceleration: the machine halts, runs forever, or, as for all eleven new machines, its halting becomes an open arithmetic question.*

^ what it found

Across 1,094 holdouts in \(\mathrm{BB}(6)\), 65 in \(\mathrm{BB}(2,5)\) and 4 in \(\mathrm{BB}(3,3)\), 52 machines gave candidate rules. Eleven \(\mathrm{BB}(6)\) holdouts with no documented analysis got proved Collatz-like accelerations, provisionally new Cryptids; 15 known machines got proofs or new rules.

One of them, 1RB1RC_1LC1LC_1RE0LD_1LB1RF_---1RA_0RD1RD, reaches \(C(5, 2, 0)\) at step 100 and then follows seven rules on \(C(a, b, c)\). From those rules, it halts exactly when it lands in \(0 \le b - c \le 1\); in 200,000 macro-steps it never does.

![The new machine 1RB1RC_1LC1LC_1RE0LD_1LB1RF_---1RA_0RD1RD in its configurations C(a, b, c) = 0^∞ 1^(a+2) E> 1^(2b+2) 0 1^(2c+2) 0^∞, for the first 30 macro-steps from C(5, 2, 0), plotted by b and c with arrows coloured by rule. Blue arrows run b and c down together, C(a, b+1, c+1) → C(a+6, b, c); orange ones move b to c when c reaches 0, C(a, b+1, 0) → C(a+3, 0, b); green ones, when b reaches 0, set b to ⌊a/2⌋ + 3 and lower c by 2; purple ones handle c = 1 by the parity of a; C(a, 0, 0) halts. A red band marks 0 ≤ b − c ≤ 1, where the machine would go on to halt; the path crosses it but never lands in it.

The seven rules are listed beside the plot, with notes that every (a, b, c) falls under exactly one rule and every output is again a C, that the rules run 200,000 macro-steps without reaching the band, and that the first 863 macro-transitions match a direct simulation of 3,000,000 raw steps from step 100.](../../assets/busy-beaver-cryptids/fig_04.png)
*The new machine 1RB1RC_1LC1LC_1RE0LD_1LB1RF_---1RA_0RD1RD in its configurations \(C(a, b, c) = 0^\infty\, 1^{a+2}\, E{>}\, 1^{2b+2}\, 0\, 1^{2c+2}\, 0^\infty\), for the first 30 macro-steps from C(5, 2, 0), plotted by b and c with arrows coloured by rule. Blue arrows run b and c down together, \(C(a, b+1, c+1) \to C(a+6, b, c)\); orange ones move b to c when c reaches 0, \(C(a, b+1, 0) \to C(a+3, 0, b)\); green ones, when b reaches 0, set \(b\) to \(\lfloor a/2 \rfloor + 3\) and lower c by 2; purple ones handle c = 1 by the parity of a; \(C(a, 0, 0)\) halts. A red band marks \(0 \le b - c \le 1\), where the machine would go on to halt; the path crosses it but never lands in it.

The seven rules are listed beside the plot, with notes that every (a, b, c) falls under exactly one rule and every output is again a C, that the rules run 200,000 macro-steps without reaching the band, and that the first 863 macro-transitions match a direct simulation of 3,000,000 raw steps from step 100.*

^ the limits

Seven of the eleven came from a second stage, an auto-research agent on Gemini 3.8 Flash scored more for more compressed rules. The authors' Cryptid is broader than the community's, which demands a genuinely hard problem, so the label awaits acceptance.

The method finds only Collatz-like structure, which mathematicians already study; the authors want systems that find new kinds of open problem. Aaronson conjectures that ZF cannot settle \(\mathrm{BB}(20)\); whether any \(\mathrm{BB}(6)\) Cryptid comes near that edge is speculation.
