![Title and abstract of Output Sum of Transducers: Limiting Distribution and Periodic Fluctuation, by Clemens Heuberger, Sara Kropf and Helmut Prodinger (2015).

Output sum of transducers:
Limiting distribution and periodic fluctuation

Clemens Heuberger
Institut für Mathematik
Alpen-Adria-Universität Klagenfurt
Klagenfurt, Austria

Sara Kropf
Institut für Mathematik
Alpen-Adria-Universität Klagenfurt
Klagenfurt, Austria

Helmut Prodinger
Department of Mathematical Sciences,
Stellenbosch University
Stellenbosch, South Africa

Submitted: Feb 5, 2015; Accepted: Apr 22, 2015; Published: Apr 29, 2015
Mathematics Subject Classifications: 60F05, 68R15, 05A16, 68Q45, 11M41

Abstract

As a generalization of the sum of digits function and other digital sequences, sequences defined as the sum of the output of a transducer are asymptotically analyzed. The input of the transducer is a random integer in [0, N). Analogues in higher dimensions are also considered. Sequences defined by a certain class of recursions can be written in this framework.

Depending on properties of the transducer, the main term, the periodic fluctuation and an error term of the expected value and the variance of this sequence are established. The periodic fluctuation of the expected value is Hölder continuous and, in many cases, nowhere differentiable. A general formula for the Fourier coefficients of this periodic function is derived. Furthermore, it turns out that the sequence is asymptotically normally distributed for many transducers. As an example, the abelian complexity function of the paperfolding sequence is analyzed. This sequence has recently been studied by Madill and Rampersad.

Keywords: Central limit theorem, periodic fluctuation, Fourier coefficient, transducer, automatic sequence, non-differentiability.](../../assets/output-sum-transducers/abstract.png)
*Title and abstract of Output Sum of Transducers: Limiting Distribution and Periodic Fluctuation, by Clemens Heuberger, Sara Kropf and Helmut Prodinger (2015).

Output sum of transducers:
Limiting distribution and periodic fluctuation

Clemens Heuberger
Institut für Mathematik
Alpen-Adria-Universität Klagenfurt
Klagenfurt, Austria

Sara Kropf
Institut für Mathematik
Alpen-Adria-Universität Klagenfurt
Klagenfurt, Austria

Helmut Prodinger
Department of Mathematical Sciences,
Stellenbosch University
Stellenbosch, South Africa

Submitted: Feb 5, 2015; Accepted: Apr 22, 2015; Published: Apr 29, 2015
Mathematics Subject Classifications: 60F05, 68R15, 05A16, 68Q45, 11M41

Abstract

As a generalization of the sum of digits function and other digital sequences, sequences defined as the sum of the output of a transducer are asymptotically analyzed. The input of the transducer is a random integer in [0, N). Analogues in higher dimensions are also considered. Sequences defined by a certain class of recursions can be written in this framework.

Depending on properties of the transducer, the main term, the periodic fluctuation and an error term of the expected value and the variance of this sequence are established. The periodic fluctuation of the expected value is Hölder continuous and, in many cases, nowhere differentiable. A general formula for the Fourier coefficients of this periodic function is derived. Furthermore, it turns out that the sequence is asymptotically normally distributed for many transducers. As an example, the abelian complexity function of the paperfolding sequence is analyzed. This sequence has recently been studied by Madill and Rampersad.

Keywords: Central limit theorem, periodic fluctuation, Fourier coefficient, transducer, automatic sequence, non-differentiability.*

📄 Heuberger et al. (2015) Output Sum of Transducers: Limiting Distribution and Periodic Fluctuation https://www.combinatorics.org/ojs/index.php/eljc/article/view/v22i2p19

^ digit sums as machines

Count the 1s in the binary expansions of \(0, \dots, N - 1\) and divide by \(N\). The average is \(\tfrac12\log_2 N\) plus a correction that never settles: it repeats its jagged shape each time \(N\) doubles. Heuberger, Kropf and Prodinger explain such curves for a whole class of digit functions.

Feed the base-\(q\) digits of \(n\), least significant first, to a complete deterministic transducer. Each transition emits a number, each state a final number, and \(T(n)\) is their total. The digit sum is the one-state case; the weight of the non-adjacent form (NAF) needs three states.

![Two transducers that read n least significant bit first. Left, the binary sum of digits: one state with loops 0|0 and 1|1 and final output 0. Right, the Hamming weight of the non-adjacent form: start state 0 with loop 0|0 and edge 1|0 to state 1; state 1 with edges 0|1 back to 0 and 1|1 on to state 2; state 2 with loop 1|0 and edge 0|0 back to 1; final outputs 0, 1, 1. A note explains that with fair random bits the chain is uniform on the three states and only state 1 emits, so a third of NAF digits are nonzero, and that the transducer was checked against popcount((3n ⊕ n) ≫ 1) for every n below 2¹⁶.](../../assets/output-sum-transducers/fig_01.png)
*Two transducers that read n least significant bit first. Left, the binary sum of digits: one state with loops 0|0 and 1|1 and final output 0. Right, the Hamming weight of the non-adjacent form: start state 0 with loop 0|0 and edge 1|0 to state 1; state 1 with edges 0|1 back to 0 and 1|1 on to state 2; state 2 with loop 1|0 and edge 0|0 back to 1; final outputs 0, 1, 1. A note explains that with fair random bits the chain is uniform on the three states and only state 1 emits, so a third of NAF digits are nonzero, and that the transducer was checked against popcount((3n ⊕ n) ≫ 1) for every n below 2¹⁶.*

With random digits the states walk as a Markov chain, and the main term \(e_T\) is the average output per digit under its stationary law, combined over the final components. For the NAF transducer the chain is uniform on its three states and only state 1 emits, so \(e_T = \tfrac13\).

^ mean and variance

Theorem 1: for \(n\) uniform in \([0, N)\), \(\mathbb{E}\,T(n) = e_T\log_q N + \Psi_1(\log_q N) + O(N^{-\xi}\log N)\), \(\Psi_1\) periodic and Hölder continuous. The variance is \(v_T\log_q N\) plus bounded terms if final components agree, else of order \(\log^2 N\); with one final component and \(v_T \ne 0\) the law is normal.

^ the Fourier series

Theorem 2 gives \(\Psi_1\)'s Fourier coefficients as residues of a Dirichlet series at \(d + \chi_k\), \(\chi_k = 2\pi i k/(p\log q)\). For the binary digit sum this recovers Delange: \(c_0 = \frac{\log 2\pi - 1}{2\log 2} - \frac34 \approx -0.1456\) and \(c_k = -\frac{\zeta(\chi_k)}{\chi_k(1+\chi_k)\log 2}\).

Checking it directly: integrating the exact fluctuation over \(N\) from \(2^{17}\) to \(2^{18}\) reproduces \(c_0\) through \(c_8\), the largest relative error \(1.4\times10^{-5}\). The zeta function on the imaginary axis is sitting inside a count of binary digits.

![Left, the average binary digit sum over n < N minus ½ log₂ N, plotted against log₂ N from 0 to 12: a jagged curve that repeats its shape on every unit interval, with peaks at 0 at powers of two and troughs near −0.21, and a dashed line at its mean c₀ = −0.14560. Right, on a logarithmic scale, the moduli of the Fourier coefficients c₀ to c₈ of this periodic curve, measured from all n < 2¹⁸ (crosses), sitting inside circles for the closed form |ζ(χₖ)| / (|χₖ(1 + χₖ)| log 2), falling from about 0.146 to about 0.001.](../../assets/output-sum-transducers/fig_02.png)
*Left, the average binary digit sum over \(n < N\) minus \(\tfrac12\log_2 N\), plotted against \(\log_2 N\) from 0 to 12: a jagged curve that repeats its shape on every unit interval, with peaks at 0 at powers of two and troughs near −0.21, and a dashed line at its mean \(c_0 = -0.14560\). Right, on a logarithmic scale, the moduli of the Fourier coefficients \(c_0\) to \(c_8\) of this periodic curve, measured from all \(n < 2^{18}\) (crosses), sitting inside circles for the closed form \(|\zeta(\chi_k)|/(|\chi_k(1+\chi_k)|\log 2)\), falling from about 0.146 to about 0.001.*

^ nowhere differentiable

Theorem 3: in one dimension, if \(e_T\) is not an integer, the transducer has a reset sequence and the outputs are integers, then \(\Psi_1\) is nowhere differentiable. Both examples qualify: \(e_T = \tfrac12\) and \(\tfrac13\), and reading two 0s returns the NAF transducer to state 0 from anywhere.

The NAF weight shows the whole picture: its own fluctuation, offset upwards, and over all \(n < 2^{20}\) a distribution already close to normal, its variance growing by 0.07407 per added bit, in line with \(2/27\).

![Left, two fluctuation curves against log₂ N from 0 to 12: the average NAF weight minus ⅓ log₂ N, oscillating between about 0.37 and 0.52 with period 1, and the binary digit sum minus ½ log₂ N, oscillating between about −0.21 and 0. Right, a bar chart of the NAF weight of every n < 2²⁰, from 0 to 10 nonzero digits, peaking at 7 with about 30 per cent, overlaid with a normal curve of mean 7.111 and variance 1.654.](../../assets/output-sum-transducers/fig_03.png)
*Left, two fluctuation curves against \(\log_2 N\) from 0 to 12: the average NAF weight minus \(\tfrac13\log_2 N\), oscillating between about 0.37 and 0.52 with period 1, and the binary digit sum minus \(\tfrac12\log_2 N\), oscillating between about −0.21 and 0. Right, a bar chart of the NAF weight of every \(n < 2^{20}\), from 0 to 10 nonzero digits, peaking at 7 with about 30 per cent, overlaid with a normal curve of mean 7.111 and variance 1.654.*

^ paperfolding

The showcase is \(\rho(n)\), the abelian complexity of the paperfolding word: how many letter counts its length-\(n\) factors take. Madill and Rampersad gave recurrences; as a transducer sum: mean \(\tfrac{8}{13}\log_2 N\), variance \(\tfrac{432}{2197}\log_2 N\), a normal limit and a nowhere-differentiable \(\Psi_1\).

Computing \(\rho(n)\) for \(n \le 2048\) straight from a \(2^{19}\)-letter prefix: the average grows like \(\tfrac{8}{13}\log_2 N\), and the remainder averaged over a period climbs 1.5195, 1.5232, 1.5262 over successive doublings, towards the paper's \(c_0 \approx 1.5308\).

![Left, the abelian complexity ρ(n) of the paperfolding word for n from 1 to 2048 on a logarithmic axis: integer values from 2 up to 13, banded and slowly rising. Right, the average of ρ(n) over n < N minus (8/13) log₂ N, against log₂ N: after an initial climb it oscillates with period 1 between about 1.40 and 1.61, around a dashed line at the paper's c₀ ≈ 1.5308151288.](../../assets/output-sum-transducers/fig_04.png)
*Left, the abelian complexity \(\rho(n)\) of the paperfolding word for \(n\) from 1 to 2048 on a logarithmic axis: integer values from 2 up to 13, banded and slowly rising. Right, the average of \(\rho(n)\) over \(n < N\) minus \(\tfrac{8}{13}\log_2 N\), against \(\log_2 N\): after an initial climb it oscillates with period 1 between about 1.40 and 1.61, around a dashed line at the paper's \(c_0 \approx 1.5308151288\).*

Limits: general \(q\)-regular sequences behave more variously, a reset sequence is not guaranteed when final components are periodic, and some higher-dimensional recursions need infinitely many states. Heuberger, Krenn and Prodinger later treated \(q\)-regular summatory functions.
