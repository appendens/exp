# When do stateful traversals fuse?

[Source post](../../2026/12/stateful-traversal-fusion.md) · [Published archive](https://arc.spin.systems/exp/2026/12/stateful-traversal-fusion/)

| filename | first sentence of its alt text |
| --- | --- |
| abstract.png | Title and abstract of When do stateful traversals fuse?, by Lihui Dong and Zhuo Li (2026). |
| fig_01.png | The two schedules of a two-stage pipeline, parity then flipIfOdd, on the list [1, 1] from state 0, each drawn as a grid of four stage calls: stages in rows, list positions in columns, elements passed down in blue and the shared state passed between calls in orange, numbered in the order the calls see it. |
| fig_02.png | Left: the stage T on states 0 and 1, drawn as a machine with input/output labels: from 0, a goes to 1 and outputs b; from 1, a goes back to 0 and outputs a; b loops at both states and is copied. |
| fig_03.png | Left: the pipeline TT on aaa from state 0. |
| fig_04.png | Left: three idempotent maps on the states 0, 1, 2 and 3, drawn by the moves they make: C takes 3 to 2 and 0 to 2, A takes 2 to 0 and 1 to 0, B takes 0 to 1; every other state is fixed. |
