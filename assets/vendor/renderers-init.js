/* 本地渲染器。只有含相应内容的页面才会加载 MathJax 或 Mermaid。 */
window.MathJax = {
  tex: {
    inlineMath: [["\\(", "\\)"], ["$", "$"]],
    displayMath: [["\\[", "\\]"], ["$$", "$$"]],
    processEscapes: true,
    processEnvironments: true
  },
  options: {ignoreHtmlClass: ".*", processHtmlClass: "arithmatex"},
  svg: {scale: 0.98, fontCache: "local"}
};

document.addEventListener("DOMContentLoaded", () => {
  if (!window.mermaid) return;
  // SuperFences puts the diagram inside <code>. Feed Mermaid the text, not the markup.
  const diagrams = [...document.querySelectorAll("pre.mermaid")].map(node => ({
    node, source: node.textContent.trim()
  }));
  let generation = 0;
  async function draw() {
    const current = ++generation;
    const dark = document.documentElement.dataset.theme === "dark";
    const text = dark ? "#edf2fc" : "#202735";
    const line = dark ? "#a5bde5" : "#6077a4";
    const surface = dark ? "#263550" : "#ecf1fa";
    const background = dark ? "#20242b" : "#ffffff";
    mermaid.initialize({
      startOnLoad: false, theme: "base", securityLevel: "strict", suppressErrorRendering: true,
      fontFamily: 'system-ui,"PingFang SC","Microsoft YaHei",sans-serif',
      themeVariables: {
        darkMode: dark, background, primaryColor: surface, primaryBorderColor: line,
        primaryTextColor: text, lineColor: line, secondaryColor: surface, tertiaryColor: background,
        edgeLabelBackground: background, textColor: text, actorBkg: surface, actorTextColor: text,
        actorBorder: line, signalColor: line, signalTextColor: text, actorLineColor: line
      },
      flowchart: {curve: "basis", htmlLabels: true}
    });
    for (const [i, {node,source}] of diagrams.entries()) {
      if (current !== generation) return;
      try {
        const {svg} = await mermaid.render("rr-chart-" + current + "-" + i, source);
        if (current !== generation) return;
        node.innerHTML = svg;
        node.parentElement.querySelector(".enlarge")?.removeAttribute("hidden");
      } catch (error) {
        node.textContent = source;
        console.warn("图示渲染失败，保留原始文本", error);
      }
    }
  }
  new MutationObserver(draw).observe(document.documentElement, {attributeFilter:["data-theme"]});
  draw();
});
