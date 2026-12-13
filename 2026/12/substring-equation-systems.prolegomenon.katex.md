^ copies or constraints
Most compressors for repetitive text, from [Lempel–Ziv](https://en.wikipedia.org/wiki/LZ77_and_LZ78) parsing onwards, describe a string as a programme: write these letters, then copy that earlier stretch, then copy another. The programme has a direction, each copied piece has one source, and the pieces tile the string. A substring equation system keeps only what the programme relies on, the facts that one stretch of the string equals another and that certain positions hold certain letters, and asks that these facts leave exactly one string possible.

^ an open bound
The value of such a description is measured against the measures of repetitiveness that are defined without any encoding at all. For the smallest [string attractor](https://arxiv.org/abs/1710.10964) it is still unknown whether every string can be stored in space proportional to it, and the same question was open for \(\chi\), the size of a [smallest suffixient set](https://arc.spin.systems/exp/2026/12/suffixient-set-maintenance/), which is never smaller and which, unlike the attractor, can be found in linear time. Navarro, Romana and Urbina had conjectured the answer was no.

^ positions that pin a string
Shibata and Bannai answer it with a construction that uses nothing but the suffixient positions. Sorted by the text that precedes them, neighbouring positions share a context, and stating that each such pair of contexts is equal, with one letter given for each character, already {{forces}} the whole string. The proof shows why: any two occurrences of a substring are tied together either by the letter after them or, where the letters differ, by the representatives that a suffixient set must contain.

❧ **[Macro schemes](https://doi.org/10.1145/322344.322346)** go back to James Storer and Thomas Szymanski, who proposed the macro model of compression in 1978 and in 1982 compared four basic forms of it. The bidirectional macro scheme, in which a phrase may copy from either side of itself so long as no chain of copies loops, is the one they called OPM, and it is known to be stronger than many other copy-based schemes.

^ how it is used
A reader who builds compressed indexes, or decoders for them, meets the question in practical form: what is the least information that determines a text, and in what shape is it cheapest to hold? The constraints here are undirected and need not tile the string, yet they translate back into a bidirectional macro scheme with at most four times as many phrases, so nothing is lost by thinking in equalities and much may be gained in flexibility.
