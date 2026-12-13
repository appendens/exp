^ the compressor's best case
The [Burrows–Wheeler transform](https://en.wikipedia.org/wiki/Burrows%E2%80%93Wheeler_transform) sorts the rotations of a word and reads off their last letters, and because similar contexts sort together, the column it produces groups equal letters into runs that a compressor can store cheaply. The best case is a column with one block per letter. On two letters it was already known which words achieve it: the rotations of standard words, the finite building blocks of [Sturmian words](https://en.wikipedia.org/wiki/Sturmian_word), whose transform has the form \(b^i a^j\) with \(i\) and \(j\) coprime, together with their powers.

^ three letters
Simpson and Puglisi reprove the two-letter case with two morphisms that keep words of equal length in order, so that each step adds one letter count to the other and the construction runs Euclid's algorithm backwards. They then take on three letters, for transforms of the form \(c^i b^j a^k\), and find that these words grow from two-letter standard words under three maps, and that the letter counts possible are exactly those with \(\gcd(i, j, k) = \gcd(i+j, j+k)\). Every such word is a product of two palindromes, which holds on any alphabet when the transform runs through the letters in {{reverse}} order.

^ what came after
The other orders on three letters, and larger alphabets, were left open here. Words whose transform has one block per letter in reverse order were later named perfectly clustering, and the exposition of [Lapointe and Reutenauer's characterisations](https://arc.spin.systems/exp/2026/12/perfectly-clustering/) follows them through palindromic factorisations and interval exchanges to any alphabet.

^ why compressors care
The number of runs \(r\) in the transform is the measure of repetitiveness by which compressed text indexes are sized, so these words mark its floor, a run count equal to the size of the alphabet. The same run-length transform is the structure that [maintains suffixient sets online](https://arc.spin.systems/exp/2026/12/online-suffixient-rlbwt/) and from which [minimal unique substrings](https://arc.spin.systems/exp/2026/12/mus-staircase/) can be enumerated.
