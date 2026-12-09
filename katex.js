// Maths: build.py wraps each formula from a post's KaTeX twin as <span class="math">, holding
// \(...\) inline or \[...\] displayed; KaTeX (pinned in build.py, loaded before this) renders
// those elements only, so a $ anywhere else stays text. Adapted from knuth-fascicles'
// katex.js. The check workflow has already parsed every formula with the same KaTeX.
//
// Copying: KaTeX writes each formula twice, as hidden MathML for screen readers and as visible
// HTML, and a plain copy takes both ("F L FL"). As in KaTeX's copy-tex, a selection is widened
// to whole formulas and its plain text takes each formula's TeX source, in the post's \(...\)
// and \[...\] delimiters; the rich-text copy is left as selected.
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

  const formula = (node) => {
    const el = node instanceof Element ? node : node.parentElement;
    return el && el.closest(".katex");
  };
  document.addEventListener("copy", (event) => {
    const selection = window.getSelection();
    if (!selection || selection.isCollapsed || !event.clipboardData) return;
    const range = selection.getRangeAt(0);
    const start = formula(range.startContainer);
    const end = formula(range.endContainer);
    if (start) range.setStartBefore(start);
    if (end) range.setEndAfter(end);
    const fragment = range.cloneContents();
    if (!fragment.querySelector(".katex-mathml")) return;
    // Laid out off screen so that innerText keeps the line breaks between paragraphs.
    const box = document.createElement("div");
    box.style.cssText = "position: fixed; left: -99999px; top: 0; white-space: normal;";
    box.appendChild(fragment);
    event.clipboardData.setData("text/html", box.innerHTML);
    box.querySelectorAll(".katex-html").forEach((el) => el.remove());
    box.querySelectorAll(".katex-mathml").forEach((el) => {
      const tex = el.querySelector("annotation");
      const display = el.closest(".katex-display");
      el.replaceWith(display ? `\\[${tex.textContent}\\]` : `\\(${tex.textContent}\\)`);
    });
    document.body.appendChild(box);
    event.clipboardData.setData("text/plain", box.innerText);
    box.remove();
    event.preventDefault();
  });
})();
