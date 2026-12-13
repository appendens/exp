^ cutting the cube
A subcube of the Boolean cube \(\{0,1\}^n\) fixes some coordinates and leaves the rest free, and is written as a string of 0, 1 and ∗, so 1∗0 stands for {100, 110}. A subcube partition cuts the whole cube into disjoint subcubes. Such partitions are the leaves of decision trees, the terms of disjoint DNFs, and the clauses of CNF formulas in which every assignment falsifies exactly one clause, so they turn up wherever Boolean functions are computed by trees or formulas are refuted clause by clause.

^ how far from a tree
Every decision tree with three or more leaves gives a reducible partition, since two sibling leaves merge into their parent, and reducibility, the existence of a proper group of two or more pieces whose union is a subcube, measures how close a partition comes to arising from a tree. An irreducible partition has no such group, and a tight one fixes every coordinate in some piece. The 3-cube has, up to symmetry, exactly one partition that is both: 000, ∗01, 1∗0, 01∗ and 111, where the least subcube around any two pieces meets a third. Filmus, Hirsch, Kurz, Ihringer, Riazanov, Smal and Vinyals show that irreducibility can be tested in polynomial time, and set out to find the extremes.

^ the extremes
They construct tight irreducible partitions with \(2n - 1\) pieces for every \(n \ge 3\) and conjecture that none is smaller, though the lower bound they prove is \(n + 3\), through the fact that an unsatisfiable formula in which every clause is needed has more clauses than variables. At the other end they conjecture a maximum of \(5 \cdot 2^{n-3}\) pieces for \(n \ge 5\), and they show that partitions whose pieces all fix the same number \(k\) of coordinates are {{rare}}, existing only when \(k + 1 \le n \le 2k - 3\).

^ in logic
Read as logic, an irreducible partition is an exact cover of all assignments by the sets that single clauses falsify, with no group of clauses that one clause could replace; a decision tree always has such a group. The 4-cube already shows how sparse they are: of its 89,512 subcube partitions, 824 are tight and irreducible, in five classes up to symmetry, with between seven and nine pieces.
