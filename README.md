# ∫⠶arc⠶exp

Expositions of papers: the public source for threads posted to Twitter and Bluesky,
served as HTML at [arc.spin.systems/exp](https://arc.spin.systems/exp/).

## Posts

| date | post | paper |
| --- | --- | --- |
| 2026-12 | [mus-staircase](2026/12/mus-staircase.md) | Tomohiro I & Dominik Köppl (2026) Monotone Enumeration of Minimal Unique Substrings in Compressed Space |

## Layout

```
YYYY/MM/<slug>.md          post source  →  arc.spin.systems/exp/YYYY/MM/<slug>/
assets/<slug>/
├── README.md              asset index, linked back to the post
├── abstract.png           title and abstract
└── fig_NN.png             figures in thread order
```

## Conventions

- **Front matter:** `title`, `authors`, `year`, `url`, `tw`, `bsky`. URLs are stored without tracking parameters.
- **Body:** the abstract, the 📄 line, then the thread verbatim, one paragraph per post.
- **Figures:** each placed at its position in the thread, with the full Bluesky alt text as both `alt` and an italic caption beneath.
- **Numbering:** `fig_NN`, zero-padded to the digit count of the post's figure total, minimum 2 (`fig_01`, `fig_001`).
- **📄 line:** `📄 {authors} ({year}) {title} {url}`. Authors are given by surname: `A`, `A & B`, or `A et al.` A line written by hand in the post takes precedence.
- **Commits:** no AI attribution, enforced by `.github/workflows/no-ai-attribution.yml`.
