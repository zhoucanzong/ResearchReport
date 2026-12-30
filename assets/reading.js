(() => {
  "use strict";
  const one = (selector, parent = document) => parent.querySelector(selector);
  const all = (selector, parent = document) => Array.from(parent.querySelectorAll(selector));
  const root = document.documentElement;
  const base = new URL(root.dataset.root, location.href);
  const body = document.body;
  const store = (key, value) => {
    try { localStorage.setItem("rr-" + key, value); } catch {}
  };
  const recall = key => {
    try { return localStorage.getItem("rr-" + key); } catch { return null; }
  };
  const expand = (control, state) => {
    control.setAttribute("aria-expanded", state);
    document.getElementById(control.getAttribute("aria-controls")).hidden = !state;
  };
  const menu = one(".menu-btn");
  const mode = one(".mode");
  const mobile = matchMedia("(max-width:1159px)");
  const sizeButton = one(".size-btn");
  const themeQuery = matchMedia("(prefers-color-scheme:dark)");
  function theme(value) {
    root.dataset.theme = value;
    const label = value === "light" ? "切换到深色模式" : "切换到浅色模式";
    mode.title = label;
    mode.setAttribute("aria-label", label);
  }
  theme(recall("theme") || (themeQuery.matches ? "dark" : "light"));
  themeQuery.addEventListener("change", () => {
    if (!recall("theme")) theme(themeQuery.matches ? "dark" : "light");
  });
  mode.onclick = () => {
    theme(root.dataset.theme === "light" ? "dark" : "light");
    store("theme", root.dataset.theme);
  };
  menu.onclick = () => expand(menu, one("#menu").hidden);
  function dismiss(event) {
    if (!event?.target?.closest(".menu-btn")) expand(menu, false);
    if (sizeButton && !event?.target?.closest(".reading-tools")) expand(sizeButton, false);
  }
  document.addEventListener("click", dismiss);
  all("dialog").forEach(dialog => {
    dialog.addEventListener("click", event => {
      if (event.target !== dialog) return;
      const r = dialog.getBoundingClientRect();
      if (event.clientX < r.left || event.clientX > r.right ||
          event.clientY < r.top || event.clientY > r.bottom) dialog.close();
    });
  });

  // Small title catalog first. Fetch the Material section index only on a text query.
  const box = one("#searchBox");
  const input = one("#searchInput");
  const results = one(".results", box);
  const status = one(".result-head", box);
  const normalize = text => text.toLowerCase().normalize("NFKC").replace(/\s+/g, " ").trim();
  // Accept an arXiv label, a bare identifier or a copied abstract, HTML or PDF URL.
  function searchTerms(text) {
    return normalize(text).replace(/(?:arxiv\s*:\s*|https?:\/\/arxiv\.org\/(?:abs|html|pdf)\/)(\d{4}\.\d{4,5}(?:v\d+)?)(?:\.pdf)?(?:[?#]\S*)?/g, "$1");
  }
  if (one("#browse")) initResearchDirectory(normalize, searchTerms);
  let catalog, sections, loadingCatalog, loadingSections, error;
  const more = one(".more-results", box);
  const papersOnly = one("#onlyPapers", box);
  const batch = 40;
  let filter = "", selected = 0, debounce, limit = batch;
  const fetchJSON = async asset => {
    const response = await fetch(new URL(asset + "?v=" + root.dataset.catalog, base));
    if (!response.ok) throw Error(response.status);
    return response.json();
  };
  function loadTitles() {
    if (loadingCatalog) return;
    loadingCatalog = fetchJSON("assets/catalog.json").then(data => {
      catalog = new Map(Object.entries(data).map(([path, [kind, title, subject, reference]]) =>
        [path, {kind, title, path, subject, heading: normalize(title),
          text: normalize([title, subject, kind, path, reference].join(" "))}]));
    }).catch(() => { error = "加载目录失败，请重新打开搜索。"; loadingCatalog = null; })
      .finally(render);
  }
  function loadSections() {
    if (loadingSections) return;
    loadingSections = fetchJSON("search/search_index.json").then(data => {
      sections = data.docs.map(doc => ({
        page: doc.location.split("#")[0], path: doc.location, title: doc.title,
        heading: normalize(doc.title), text: normalize(doc.text.replace(/<[^>]+>/g, " ")),
      }));
    }).catch(() => { error = "全文索引暂时不可用，当前仅检索标题。"; loadingSections = null; })
      .finally(render);
  }
  function ranked(query) {
    const terms = query.split(" ");
    const hits = new Map();
    const relevant = row => !filter || row.kind === filter;
    const matches = text => terms.every(term => text.includes(term));
    for (const row of catalog.values()) {
      if (!relevant(row) || !matches(row.text)) continue;
      const score = row.heading === query ? 100 : row.heading.startsWith(query) ? 91 :
        row.heading.includes(query) ? 86 : matches(row.heading) ? 78 :
        row.kind === "主报告" ? 65 : row.path.toLowerCase().includes(query) ? 58 : 28;
      hits.set(row.path, {...row, score});
    }
    for (const section of sections || []) {
      const row = catalog.get(section.page);
      if (!row || !relevant(row) || hits.get(row.path)?.score >= 65) continue;
      const headingHit = matches(section.heading);
      if (!headingHit && !matches(section.text) &&
          !(terms.length > 1 && terms.every(t => row.text.includes(t) ||
            section.heading.includes(t) || section.text.includes(t)))) continue;
      const score = headingHit ? 52 : 12;
      if (score <= (hits.get(row.path)?.score || 0)) continue;
      hits.set(row.path, {...row, score, path: section.path,
        section: section.path.includes("#") ? section.title : ""});
    }
    return [...hits.values()].sort((a, b) => b.score - a.score || a.title.length - b.title.length);
  }
  function makeResult(row, index) {
    const item = document.createElement("a");
    item.href = new URL(row.path, base);
    item.dataset.page = row.path.split("#")[0];
    const meta = document.createElement("small");
    meta.textContent = [row.kind, row.subject, row.section].filter(Boolean).join("  ·  ");
    const title = document.createElement("strong");
    title.textContent = row.title;
    item.append(meta, title);
    if (row.section) item.title = row.title + " · " + row.section;
    item.id = "result-" + index;
    item.addEventListener("click", () => box.close());
    item.addEventListener("focus", () => select(index, false));
    return item;
  }
  function select(index, scroll = true) {
    if (!results.children[index]?.href) return;
    results.children[selected]?.classList.remove("selected");
    selected = index;
    const item = results.children[index];
    item.classList.add("selected");
    if (scroll) item.scrollIntoView({block:"nearest"});
    input.setAttribute("aria-activedescendant", item.id);
  }
  function render() {
    if (!box.open) return;
    const query = searchTerms(input.value);
    const last = results.children[selected]?.dataset.page;
    const scrollTop = results.scrollTop;
    const refocus = results.contains(document.activeElement);
    more.hidden = true;
    results.replaceChildren();
    input.removeAttribute("aria-activedescendant");
    if (!catalog) {
      status.textContent = error || "正在读取目录…";
      return;
    }
    let rows;
    if (query) {
      rows = ranked(query);
      status.textContent = "共 " + rows.length + " 条结果" +
        (rows.length > limit ? "，已显示 " + limit + " 条" : "") +
        (error ? " · " + error : !sections ? " · 正在检索全文…" : "");
      more.hidden = rows.length <= limit;
      if (!more.hidden) more.textContent = "加载更多（剩余 " + (rows.length - limit) + " 条）";
      rows = rows.slice(0, limit);
    } else if (filter) {
      rows = [...catalog.values()].filter(row => row.kind === filter);
      status.textContent = "论文精读 · " + rows.length + " 份文档";
    } else {
      const suggestions = ["index/by-topic/", "index/papers/", "docs/lineages/", "docs/learning-paths/", "index/recent/"];
      rows = suggestions.map(path => catalog.get(path)).filter(Boolean);
      status.textContent = "阅读入口";
    }
    if (!rows.length && (sections || error)) {
      const p = document.createElement("p");
      p.textContent = "没有匹配的内容。可尝试更短的关键词或论文编号。";
      results.append(p);
    }
    results.append(...rows.map(makeResult));
    const prior = last && [...results.children].findIndex(a => a.dataset.page === last);
    select(prior > 0 ? prior : 0, false);
    results.scrollTop = scrollTop;
    if (refocus) results.children[selected]?.focus();
  }
  function showMore() {
    const firstNew = results.childElementCount;
    limit += batch;
    render();
    select(firstNew);
  }
  more.onclick = () => {
    showMore();
    results.children[selected]?.focus({preventScroll:true});
  };
  function resetSearch() {
    clearTimeout(debounce);
    limit = batch;
    selected = 0;
    more.hidden = true;
    filter = papersOnly.checked ? "论文精读" : "";
    input.placeholder = filter ? "查找论文、作者或 arXiv 编号" : "搜索论文、模型或技术问题";
    results.replaceChildren();
    results.scrollTop = 0;
  }
  papersOnly.onchange = () => {
    resetSearch();
    if (normalize(input.value)) loadSections();
    render();
    input.focus();
  };
  function openSearch(kind = "") {
    if (box.open || one("dialog[open]") || body.dataset.drawer) return;
    dismiss();
    error = null;
    papersOnly.checked = kind === "论文精读";
    input.value = "";
    resetSearch();
    box.showModal();
    input.focus();
    loadTitles();
    render();
    results.scrollTop = 0;
  }
  all("[data-search]").forEach(button => button.onclick = () => openSearch(button.dataset.filter));
  input.addEventListener("input", event => {
    if (event.isComposing) return;
    resetSearch();
    debounce = setTimeout(() => {
      if (normalize(input.value)) loadSections();
      render();
      results.scrollTop = 0;
    }, 90);
  });
  box.addEventListener("keydown", event => {
    if (event.isComposing) return;
    if (event.key === "Escape") {
      event.preventDefault();
      box.close();
      return;
    }
    if (event.key === "Enter" && event.target === input) {
      event.preventDefault();
      if (!results.childElementCount) render();
      results.children[selected]?.click();
    }
    if (["ArrowDown", "ArrowUp"].includes(event.key) && results.childElementCount > 0) {
      event.preventDefault();
      if (event.target !== input) input.focus();
      const count = results.childElementCount;
      if (event.key === "ArrowDown" && selected === count - 1 && !more.hidden) {
        showMore();
        return;
      }
      select((selected + (event.key === "ArrowDown" ? 1 : -1) + count) % count);
    }
  });
  document.addEventListener("keydown", event => {
    if (one("dialog[open]") || event.isComposing) return;
    if (event.key === "Escape") {
      if (body.dataset.drawer) closeDrawer();
      else if (!one("#menu").hidden || (sizeButton && !one("#type-panel").hidden)) dismiss();
      else if (one(".focus")?.getAttribute("aria-pressed") === "true") one(".focus").click();
      return;
    }
    if (event.target.matches("input,textarea,select,[contenteditable]")) return;
    if ((event.key === "/" && !event.ctrlKey && !event.metaKey) ||
        (event.key === "k" && (event.ctrlKey || event.metaKey))) {
      event.preventDefault();
      openSearch();
    }
  });

  if (!body.classList.contains("reader")) return;
  const sides = all("[data-side]");
  const focus = one(".focus");
  const overlay = one(".drawer-overlay");
  const article = one("article");
  const focused = () => body.classList.contains("focused");
  const bothClosed = () => body.classList.contains("hide-left") && body.classList.contains("hide-right");
  function syncSides() {
    sides.forEach(button => {
      const side = button.dataset.side;
      const opened = mobile.matches ? body.dataset.drawer === side :
        !focused() && !body.classList.contains("hide-" + side);
      button.setAttribute("aria-expanded", opened);
    });
    focus.setAttribute("aria-pressed", focused() || bothClosed());
    focus.title = focused() || bothClosed() ? "退出专注阅读" : "专注阅读";
    focus.setAttribute("aria-label", focus.title);
  }
  function drawerInert(value) {
    all(".masthead,.tools-wrap,main,.foot").forEach(el => {el.inert = value;});
  }
  function closeDrawer(restoreFocus = true) {
    const active = one(".sidebar.open");
    if (!active) return;
    delete body.dataset.drawer;
    active.classList.remove("open");
    overlay.hidden = true;
    drawerInert(false);
    syncSides();
    if (restoreFocus) one('[aria-controls="' + active.id + '"]').focus({preventScroll:true});
  }
  function toggleSide(button) {
    const side = button.dataset.side;
    if (mobile.matches) {
      const panel = document.getElementById(button.getAttribute("aria-controls"));
      dismiss();
      body.dataset.drawer = side;
      panel.classList.add("open");
      overlay.hidden = false;
      drawerInert(true);
      panel.focus({preventScroll:true});
      panel.querySelector("[aria-current]")?.scrollIntoView({block:"nearest"});
    } else {
      if (focused()) {
        body.classList.remove("focused");
        body.classList.add("hide-left", "hide-right");
      }
      body.classList.toggle("hide-" + side);
    }
    syncSides();
  }
  sides.forEach(button => button.onclick = () => toggleSide(button));
  all(".close-side").forEach(button => button.onclick = () => closeDrawer());
  overlay.onclick = () => closeDrawer();
  all(".sidebar a").forEach(link => link.addEventListener("click", () => closeDrawer(false)));
  focus.onclick = () => {
    if (bothClosed()) body.classList.remove("hide-left", "hide-right");
    else body.classList.toggle("focused");
    syncSides();
  };
  mobile.addEventListener("change", () => {closeDrawer(false);syncSides();});
  syncSides();
  all(".expand").forEach(button => {
    const text = button.firstChild.textContent;
    button.onclick = () => {
      const show = button.getAttribute("aria-expanded") !== "true";
      all("[data-more]", button.previousElementSibling).forEach(item => item.hidden = !show);
      button.setAttribute("aria-expanded", show);
      button.firstChild.textContent = show ? "收起列表 " : text;
      if (!show) button.closest("details").scrollIntoView({block:"nearest"});
    };
  });
  const sizeText = one("#font-size");
  function updateSize(size) {
    const value = Math.min(23, Math.max(15, size));
    body.style.setProperty("--size", value + "px");
    sizeText.textContent = value + " px";
    all("[data-step]").forEach(button => button.disabled =
      (value === 15 && button.dataset.step === "-1") || (value === 23 && button.dataset.step === "1"));
  }
  updateSize(Number(recall("size")) || parseInt(getComputedStyle(body).getPropertyValue("--size")));
  sizeButton.onclick = () => expand(sizeButton, one("#type-panel").hidden);
  all("[data-step]").forEach(button => button.onclick = () => {
    const size = parseInt(sizeText.textContent) + Number(button.dataset.step);
    updateSize(size);
    store("size", size);
  });

  // Width depends on math rendering, the chosen font size and the reading columns.
  const blocks = all(".table-scroll, .equation", article);
  if (blocks.length) {
    const hints = new Map();
    const overflow = new ResizeObserver(entries => {
      for (const {target} of entries) {
        const box = target.closest(".equation") || target;
        const parts = box.matches(".equation") ? all(".arithmatex", box) : [box];
        let wide = false;
        for (const part of parts) {
          const scrollable = part.scrollWidth > part.clientWidth + 1;
          part.tabIndex = scrollable ? 0 : -1;
          wide ||= scrollable;
        }
        hints.get(box).hidden = !wide;
      }
    });
    for (const box of blocks) {
      const hint = document.createElement("span");
      hint.className = "scroll-hint";
      const label = box.matches(".equation") ? "公式" : "表格";
      hint.textContent = "左右滑动查看完整" + label + " ↔";
      hint.hidden = true;
      if (box.matches(".table-scroll")) box.before(hint);
      else box.after(hint);
      hints.set(box, hint);
      overflow.observe(box);
      if (box.matches(".equation")) all(".arithmatex", box).forEach(part => overflow.observe(part));
    }
  }

  // Scroll the contents list on its own, without changing the reader's position.
  const anchors = all("[data-anchor]").map(link => [link, document.getElementById(link.dataset.anchor)])
    .filter(pair => pair[1]);
  let selectedHeading;
  let queued = false;
  const bar = one(".tools-wrap");
  const meter = one(".meter");
  const contents = one("#contents");
  function updateProgress() {
    queued = false;
    const top = bar.getBoundingClientRect().bottom;
    const progress = (top - article.getBoundingClientRect().top) /
      Math.max(1, article.offsetHeight - innerHeight + top);
    meter.style.setProperty("--progress", Math.max(0, Math.min(1, progress)));
    let active = anchors[0]?.[0];
    for (const [link, section] of anchors) {
      if (section.getBoundingClientRect().top > top + 68 && progress < 1) break;
      active = link;
    }
    if (!active || active === selectedHeading) return;
    selectedHeading?.removeAttribute("aria-current");
    selectedHeading = active;
    active.setAttribute("aria-current", "location");
    if (!mobile.matches && contents.offsetHeight && !contents.matches(":hover")) {
      const rect = active.getBoundingClientRect();
      const pane = contents.getBoundingClientRect();
      if (rect.top < pane.top + 12 || rect.bottom > pane.bottom - 12)
        contents.scrollTop += rect.top - pane.top - pane.height / 3;
    }
  }
  function schedule() {
    if (!queued) requestAnimationFrame(updateProgress);
    queued = true;
  }
  window.addEventListener("scroll", schedule, {passive:true});
  window.addEventListener("resize", schedule);
  new ResizeObserver(schedule).observe(article);
  updateProgress();

  const zoom = one("#zoomDialog");
  const viewer = one(".zoom-scroll", zoom);
  zoom.addEventListener("close", () => viewer.replaceChildren());
  function addViewer(container, selector, caption) {
    const button = one("#zoomButton").content.firstElementChild.cloneNode(true);
    if (!one(selector, container)) button.hidden = true;
    container.append(button);
    button.onclick = () => {
      const target = one(selector, container);
      if (!target) return;
      const copy = target.cloneNode(true);
      if (copy.matches("svg")) copy.removeAttribute("id");
      viewer.replaceChildren(copy);
      one("p", zoom).textContent = caption;
      zoom.showModal();
      viewer.scrollLeft = 0;
      viewer.scrollTop = 0;
    };
  }
  all(".chart").forEach(chart => addViewer(chart, ".example",
    chart.closest("figure").querySelector("figcaption").textContent));
  all(".prose pre.mermaid, .prose img:not(a img)").forEach(element => {
    if (element.matches("img") && element.src.includes("shields.io")) return;
    const wrapper = document.createElement("div");
    wrapper.className = "diagram";
    element.replaceWith(wrapper);
    wrapper.append(element);
    addViewer(wrapper, element.matches("img") ? "img" : "svg", element.alt || "");
  });
  function checkInlineMath() {
    all(".prose span.arithmatex").forEach(el => {
      const svg = one("svg", el);
      if (svg) el.classList.toggle("inline-scroll", svg.getBoundingClientRect().width > el.parentElement.clientWidth);
    });
  }
  if (window.MathJax?.startup?.promise) {
    window.MathJax.startup.promise.then(checkInlineMath);
    new ResizeObserver(checkInlineMath).observe(article);
  }
})();
