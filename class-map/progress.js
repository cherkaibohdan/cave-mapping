// Explorer progress: device-only badges for research and reading.
// Rewards verifying sources and reading records. Nothing here rewards visiting a site,
// and nothing is sent to the server. Counts stay in this browser's localStorage.
(function () {
  const KEY = "terra-progress-v1";
  const BADGES = [
    { id: "first-look", title: "First look", need: { place: 1 }, text: "Open your first place record." },
    { id: "source-checker", title: "Source checker", need: { source: 3 }, text: "Read the sources behind three search areas." },
    { id: "archivist", title: "Archivist", need: { place: 25 }, text: "Read 25 place records." },
    { id: "researcher", title: "Researcher", need: { source: 15, place: 25 }, text: "Read 15 search areas and 25 place records." },
  ];

  function load() {
    try {
      const d = JSON.parse(localStorage.getItem(KEY) || "{}") || {};
      const list = (v) => (Array.isArray(v) ? v.filter((x) => typeof x === "string") : []);
      return { place: list(d.place), source: list(d.source) };
    } catch (e) {
      return { place: [], source: [] };
    }
  }

  let state = load();

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* storage blocked: progress is not kept */ }
  }

  function counts() {
    return { place: state.place.length, source: state.source.length };
  }

  function earned(badge) {
    const c = counts();
    return Object.entries(badge.need).every(([k, n]) => c[k] >= n);
  }

  function el(tag, text, css) {
    const n = document.createElement(tag);
    if (text != null) n.textContent = text;
    if (css) n.style.cssText = css;
    return n;
  }

  let button, panel;

  function render() {
    if (!button) return;
    const got = BADGES.filter(earned).length;
    button.textContent = `Progress ${got}/${BADGES.length}`;
    if (!panel || panel.hidden) return;
    const c = counts();
    panel.replaceChildren(
      el("strong", "Your progress", "display:block;margin-bottom:6px"),
      el("p", `${c.place} place records read · ${c.source} search areas read`, "margin:0 0 8px;font-size:13px"),
      ...BADGES.map((b) => el("div", `${earned(b) ? "✔" : "○"} ${b.title}: ${b.text}`,
        `font-size:13px;margin:4px 0;color:${earned(b) ? "#123b32" : "#5b6b66"}`)),
      el("p", "Saved on this device only. Reading records earns badges; visiting a site never does.",
        "margin:8px 0 0;font-size:12px;color:#5b6b66"),
    );
  }

  function mount() {
    button = el("button", "Progress 0/" + BADGES.length,
      "position:fixed;right:12px;bottom:12px;z-index:1000;padding:6px 10px;border:1px solid #245c50;" +
      "border-radius:6px;background:#fff;color:#123b32;font:13px system-ui,sans-serif;cursor:pointer");
    button.type = "button";
    panel = el("div", null,
      "position:fixed;right:12px;bottom:48px;z-index:1000;width:280px;max-width:90vw;padding:12px;" +
      "background:#fff;border:1px solid #b0dfcf;border-radius:8px;box-shadow:0 4px 16px rgba(0,0,0,.12);" +
      "font:13px system-ui,sans-serif;color:#123b32");
    panel.hidden = true;
    button.addEventListener("click", () => { panel.hidden = !panel.hidden; render(); });
    document.body.append(panel, button);
    render();
  }

  // kind: "place" | "source"; id: the record id being read.
  function viewed(kind, id) {
    if (kind !== "place" && kind !== "source") return;
    const key = String(id);
    if (!key || state[kind].includes(key)) return;
    state[kind].push(key);
    save();
    render();
  }

  window.TerraProgress = { viewed };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount);
  else mount();
})();
