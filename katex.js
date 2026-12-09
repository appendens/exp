// Maths: build.py wraps each formula from a post's KaTeX twin as <span class="math">, holding
// \(...\) inline or \[...\] displayed; KaTeX (pinned in build.py, loaded before this) renders
// those elements only, so a $ anywhere else stays text. Adapted from knuth-fascicles'
// katex.js. The check workflow has already parsed every formula with the same KaTeX.
(() => {
  "use strict";
  const render = () => {
    if (!window.katex) return;
    document.querySelectorAll("span.math").forEach((el) => {
      if (el.dataset.katex) return;
      const tex = el.textContent.trim();
      const display = tex.slice(0, 2) === "\\[";
      window.katex.render(tex.slice(2, -2), el, { displayMode: display, throwOnError: false });
      el.dataset.katex = "1";
    });
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", render);
  else render();
})();
