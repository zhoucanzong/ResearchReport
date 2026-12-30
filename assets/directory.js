// The full directory is rendered in HTML. Filters only narrow that list.
function initResearchDirectory(normalize, searchTerms) {
  "use strict";
  const browse = document.querySelector("#browse");
  const all = (selector, parent = browse) => Array.from(parent.querySelectorAll(selector));
  const one = selector => browse.querySelector(selector);
  const papers = browse.dataset.mode === "papers";
  const query = one("#browse-query");
  const area = one(".area-chooser");
  const narrow = one("#narrow");
  const reset = one(".clear-filters");
  const fields = all(".area");
  const shortcuts = all("[data-area]");
  const parts = all(".entry").map(entry => {
    const field = entry.closest(".area");
    const subject = [entry.dataset.topic, entry.querySelector("h3").textContent,
      field.querySelector("h2").textContent].join(" ");
    const items = papers ? all(".notes li", entry) : [entry];
    const rows = items.map(el => {
      const links = all("a", el).map(a => a.getAttribute("href")).join(" ");
      return {el, text: normalize([subject, el.textContent, el.dataset.citation, links].join(" "))};
    });
    return {field, entry, rows};
  });
  const params = papers ? "topic" : "category";
  function apply() {
    const words = searchTerms(query.value).split(" ");
    const visible = new Set();
    const counts = new Map(fields.map(field => [field, 0]));
    let total = 0;
    for (const {field, entry, rows} of parts) {
      const chosen = papers ? entry.dataset.topic : field.dataset.category;
      const include = !narrow.value || chosen === narrow.value;
      const current = !area.value || area.value === field.dataset.field;
      let n = 0;
      for (const {el, text} of rows) {
        const hit = words.every(word => text.includes(word));
        if (hit) counts.set(field, counts.get(field) + 1);
        el.hidden = !(hit && include && current);
        if (!el.hidden) n++;
      }
      entry.hidden = n === 0;
      if (!entry.hidden) {
        visible.add(entry.dataset.topic);
        total += n;
      }
    }
    for (const field of fields) {
      field.hidden = !field.querySelector(".entry:not([hidden])");
    }
    for (const link of shortcuts) {
      const id = link.dataset.area;
      const selectedField = area.value || (papers && narrow.value ? narrow.selectedOptions[0].parentElement.dataset.owner : "");
      link.setAttribute("aria-current", String(id === selectedField));
      const field = fields.find(item => item.dataset.field === id);
      link.querySelector("span").textContent = field ? counts.get(field) :
        Array.from(counts.values()).reduce((a, b) => a + b, 0);
    }
    one("[role=status]").textContent = "共 " + total + (papers ? " 篇精读" : " 份主报告");
    one(".no-matches").hidden = total > 0;
    reset.hidden = !(query.value || narrow.value || area.value);
    if (papers) {
      for (const group of all("#narrow optgroup")) {
        group.hidden = !!area.value && area.value !== group.dataset.owner;
      }
    } else {
      const collections = all("[data-collection]");
      for (const row of collections) row.hidden = !visible.has(row.dataset.collection);
      for (const link of all(".analysis-list,[data-analyses]")) {
        link.hidden = !collections.some(item => !item.hidden);
      }
      for (const choice of Array.from(narrow.options)) {
        choice.disabled = !!area.value && !!choice.value && !fields.some(field =>
          field.dataset.field === area.value && field.dataset.category === choice.value);
      }
    }
  }
  function update() {
    const url = new URL(location.href);
    for (const [name, value] of [["q", query.value.trim()], ["field", area.value], [params, narrow.value]]) {
      if (value) url.searchParams.set(name, value);
      else url.searchParams.delete(name);
    }
    url.hash = "";
    history.replaceState(history.state, "", url);
    apply();
  }
  function changeField(value) {
    area.value = value;
    if (narrow.value && value) {
      const matches = papers ? narrow.selectedOptions[0].parentElement.dataset.owner === value :
        fields.some(f => f.dataset.field === value && f.dataset.category === narrow.value);
      if (!matches) narrow.value = "";
    }
  }
  function restore() {
    const url = new URL(location.href);
    query.value = url.searchParams.get("q") || "";
    narrow.value = url.searchParams.get(params) || "";
    if (narrow.selectedIndex === -1) narrow.selectedIndex = 0;
    changeField(url.searchParams.get("field") || "");
    if (area.selectedIndex === -1) area.selectedIndex = 0;
    apply();
  }
  one(".filters").hidden = false;
  for (const link of shortcuts) {
    link.addEventListener("click", event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      narrow.value = "";
      changeField(link.dataset.area);
      update();
      browse.scrollIntoView({block:"start"});
    });
  }
  query.oninput = narrow.onchange = update;
  area.onchange = () => { narrow.value = ""; update(); };
  reset.onclick = () => {
    query.value = narrow.value = area.value = "";
    update();
    query.focus();
  };
  addEventListener("popstate", restore);
  addEventListener("pageshow", restore);
  restore();
}
