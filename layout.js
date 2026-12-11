// The figure layout toggle: slides (each figure full width, its description beneath) or a
// handout (a small figure to the left, its description beside it, as printed slides with notes).
// build.py writes the checkbox hidden and a one-line head script that applies a saved choice
// before the page paints; this shows the checkbox, keeps its label and tooltip in step, saves
// the choice, and in the handout lets a click on a figure open it full width and close it again.
(() => {
  const root = document.documentElement;
  const KEY = "exp-layout";
  const TIP = {
    slides: "Figures as slides, full width; tick for a handout",
    handout: "Figures as a handout, small beside their descriptions; untick for slides",
  };
  const label = document.querySelector("label.layout-toggle");
  if (!label) return;
  const box = label.querySelector("input");
  const mode = label.querySelector(".layout-mode");
  const figures = () => document.querySelectorAll("#article-content .post figure");

  function set(handout, save) {
    root.classList.toggle("handout", handout);
    box.checked = handout;
    mode.textContent = handout ? "Handout" : "Slides";
    label.title = box.title = TIP[handout ? "handout" : "slides"];
    figures().forEach((f) => {
      f.classList.remove("open");
      const img = f.querySelector("img");
      if (!img) return;
      if (handout) {
        img.tabIndex = 0;
        img.setAttribute("role", "button");
        img.setAttribute("aria-expanded", "false");
      } else {
        img.removeAttribute("tabindex");
        img.removeAttribute("role");
        img.removeAttribute("aria-expanded");
      }
    });
    if (save) {
      try { localStorage.setItem(KEY, handout ? "handout" : "slides"); } catch (e) { /* private mode */ }
    }
  }

  function flip(img) {
    const fig = img.closest("figure");
    const open = fig.classList.toggle("open");
    img.setAttribute("aria-expanded", String(open));
  }

  document.addEventListener("click", (e) => {
    if (!root.classList.contains("handout")) return;
    const img = e.target.closest("#article-content .post figure img");
    if (img) flip(img);
  });
  document.addEventListener("keydown", (e) => {
    if (!root.classList.contains("handout") || (e.key !== "Enter" && e.key !== " ")) return;
    const img = e.target.closest && e.target.closest("#article-content .post figure img");
    if (img) { e.preventDefault(); flip(img); }
  });
  box.addEventListener("change", () => set(box.checked, true));
  set(root.classList.contains("handout"), false);
  label.hidden = false;
})();
