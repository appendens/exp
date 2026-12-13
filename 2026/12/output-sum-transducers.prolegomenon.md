^ an average that never settles
Count the 1s in the binary expansions of 0 to N − 1 and divide by N. The average is ½ log₂ N plus a correction that never settles down but repeats its jagged shape each time N doubles, and [Delange](https://portal.mardi4nfdi.de/wiki/Publication:1217827) showed in 1975 that this correction is a continuous, nowhere differentiable periodic function of log₂ N, whose Fourier coefficients are values of the Riemann zeta function on a vertical line.

^ one machine for many digit functions
Many functions of the digits of n behave the same way: the number of nonzero digits in the non-adjacent form, a signed binary expansion that sets the cost of exponentiation and of scalar multiplication on elliptic curves, the number of occurrences of a block of digits, and the abelian complexity of the paperfolding word. Heuberger, Kropf and Prodinger treat them all as output sums of transducers: a deterministic machine reads the base-q digits of n, least significant first, each transition emits a number, and T(n) is the total.

^ mean, variance, shape
For n uniform below N they prove that the mean of T(n) is a constant times log_q N plus a periodic, Hölder continuous fluctuation, compute the variance, and show that when the machine has a single final component and a nonzero variance constant the distribution is asymptotically normal. The fluctuation's Fourier coefficients come out as residues of a Dirichlet series, which recovers Delange's zeta values for the digit sum, and when the main constant is not an integer and the transducer has a reset sequence, a word that sends every state to one state as in [synchronizing automata](https://arc.spin.systems/exp/2026/12/k-set-synchronizing/), the fluctuation is nowhere {{differentiable}}.

^ where it appears
Anyone who averages a digit-by-digit cost over all inputs below N, the work of a binary algorithm, the weight of a recoding, the size of a counter's carries, and finds an error term that will not settle has met such a function. The theorem says when to expect the oscillation, how large its variance is, and how to compute its Fourier series from the machine alone.
