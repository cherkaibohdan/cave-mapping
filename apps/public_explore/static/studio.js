"use strict";
// Operator page for campaigns and responses. All server text is rendered via textContent.
const $ = (id) => document.getElementById(id);
const FIELDS = ["name", "segment", "offer", "message", "cta", "channel", "details"];
let csrf = "",
  campaigns = [],
  current = null,
  leads = [];

async function api(path, method = "GET", payload) {
  const options = { method, headers: {}, credentials: "same-origin" };
  if (method !== "GET") options.headers["X-CSRF-Token"] = csrf;
  if (payload !== undefined) {
    options.body = JSON.stringify(payload);
    options.headers["Content-Type"] = "application/json";
  }
  const response = await fetch("/api" + path, options);
  let result;
  try {
    result = await response.json();
  } catch {
    throw Error("Server unavailable");
  }
  if (!response.ok) throw Error(typeof result.detail === "string" ? result.detail : "Request failed");
  return result;
}
const status = (text) => ($("status").textContent = text);
const when = (seconds) => new Date(seconds * 1000).toLocaleString();
function el(tag, text, attributes = {}) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
  return node;
}
function button(text, action) {
  const node = el("button", text, { type: "button" });
  node.addEventListener("click", () => run(action));
  return node;
}
function row(cells, tag = "td") {
  const tr = el("tr");
  for (const cell of cells) {
    const td = el(tag);
    td.append(cell instanceof Node ? cell : String(cell));
    tr.append(td);
  }
  return tr;
}
async function run(action) {
  status("");
  try {
    await action();
  } catch (error) {
    status(error.message);
  }
}

async function loadSummary() {
  const data = await api("/studio/summary");
  const table = $("summary");
  table.replaceChildren(
    row(["Campaign", "Page requests", "Real responses", "Real qualified", "Real distinct emails", "Test responses", "Test qualified"], "th"),
  );
  const line = (name, c) =>
    row([name, c.page_requests, c.real.responses, c.real.qualified, c.real.distinct_emails, c.test.responses, c.test.qualified]);
  for (const c of data.campaigns) table.append(line(c.name + " (" + c.slug + ")", c));
  table.append(line("All campaigns", data.totals));
}

async function loadCampaigns() {
  campaigns = (await api("/studio/campaigns")).campaigns;
  const table = $("campaigns");
  table.replaceChildren(row(["Name", "Slug", "Draft", "Public", ""], "th"));
  for (const c of campaigns) {
    const published = c.published ? "v" + c.published.version + (c.draft_changed ? " (draft changed)" : "") : "not published";
    table.append(row([c.draft.name, c.slug, "v" + c.version, published, button("Open", () => openCampaign(c.id))]));
  }
  const filter = $("lead-filter"),
    selected = filter.value;
  filter.replaceChildren(el("option", "All campaigns", { value: "" }));
  for (const c of campaigns) filter.append(el("option", c.draft.name + " (" + c.slug + ")", { value: c.id }));
  filter.value = selected;
}

function openNew() {
  current = null;
  $("brief").reset();
  $("brief").elements.slug.disabled = false;
  $("editor-title").textContent = "New campaign";
  $("review").hidden = true;
  $("editor").hidden = false;
  $("brief").elements.slug.focus();
}

async function openCampaign(id) {
  current = await api("/studio/campaigns/" + id);
  const form = $("brief");
  form.elements.slug.value = current.slug;
  form.elements.slug.disabled = true;
  for (const key of FIELDS) form.elements[key].value = current.draft[key];
  renderReview();
  $("editor").hidden = false;
  $("editor").scrollIntoView();
}

function materialTexts(m) {
  const l = m.landing;
  return [
    ["Landing page", [l.title, l.message, l.cta, l.note, l.url].join("\n\n")],
    ["Social post", m.social],
    ["Invitation", m.invitation],
    ["Follow-up", m.follow_up],
  ];
}

function renderReview() {
  const c = current,
    p = c.published;
  $("editor-title").textContent = c.draft.name + " · draft v" + c.version;
  const state = $("publish-state");
  if (!p) state.replaceChildren("Not published. The public link shows nothing yet.");
  else {
    state.replaceChildren(
      (c.draft_changed
        ? "Public page shows v" + p.version + ". Draft v" + c.version + " has unreviewed changes. "
        : "Public page shows v" + p.version + ". ") +
        "Published " + when(p.published_at) + " by " + p.reviewed_by + ": ",
      el("a", c.public_url, { href: c.public_url }),
    );
  }
  $("draft-head").textContent = "Draft v" + c.version;
  $("published-head").textContent = p ? "Published v" + p.version : "Published";
  const draft = materialTexts(c.draft_materials),
    live = p ? materialTexts(p.materials) : [];
  const body = $("materials").tBodies[0];
  body.replaceChildren();
  draft.forEach(([label, text], i) => {
    const liveCell = el("td");
    liveCell.setAttribute("data-label", p ? "Published v" + p.version : "Published");
    if (live[i]) {
      const liveText = live[i][1];
      liveCell.append(el("pre", liveText), button("Copy", () => copy(liveText)));
    } else liveCell.textContent = "Not published";
    const tr = row([label, el("pre", text)]);
    tr.cells[1].setAttribute("data-label", "Draft v" + c.version);
    if (live[i] && live[i][1] !== text) tr.cells[1].className = "changed";
    tr.append(liveCell);
    body.append(tr);
  });
  $("confirm").checked = false;
  $("confirm-label").textContent =
    "I reviewed draft v" + c.version + " above. It offers only the free beta and makes no unsupported claims.";
  $("publish").disabled = Boolean(p && !c.draft_changed);
  $("unpublish").hidden = !p;
  $("export").hidden = !p;
  $("export").href = "/api/studio/campaigns/" + c.id + "/export";
  $("history").replaceChildren(
    ...c.history.map((h) => el("li", when(h.created) + " · v" + h.version + " · " + h.action + " · " + (h.actor || "unknown"))),
  );
  $("review").hidden = false;
}

async function copy(text) {
  try {
    await navigator.clipboard.writeText(text);
    status("Copied.");
  } catch {
    status("Copy failed. Select the text and copy it manually.");
  }
}

async function save() {
  const form = $("brief"),
    payload = {};
  for (const key of FIELDS) payload[key] = form.elements[key].value;
  if (current) current = await api("/studio/campaigns/" + current.id, "PUT", { ...payload, version: current.version });
  else current = await api("/studio/campaigns", "POST", { ...payload, slug: form.elements.slug.value.trim() });
  form.elements.slug.disabled = true;
  renderReview();
  status("Draft saved as v" + current.version + ". The public page is unchanged until you publish.");
  await Promise.all([loadCampaigns(), loadSummary()]);
}

async function publish() {
  if (!$("confirm").checked) throw Error("Tick the review box first.");
  current = await api("/studio/campaigns/" + current.id + "/publish", "POST", { version: current.version, confirmed: true });
  renderReview();
  status("Published v" + current.version + ".");
  await Promise.all([loadCampaigns(), loadSummary()]);
}

async function unpublish() {
  current = await api("/studio/campaigns/" + current.id + "/unpublish", "POST", { version: current.version });
  renderReview();
  status("Unpublished. The public link now shows nothing.");
  await loadCampaigns();
}

async function loadLeads() {
  const filter = $("lead-filter").value;
  leads = (await api("/studio/leads" + (filter ? "?campaign=" + encodeURIComponent(filter) : ""))).leads;
  renderLeads();
}

async function patchLead(lead, change) {
  const updated = await api("/studio/leads/" + lead.id, "PATCH", { version: lead.version, ...change });
  leads = leads.map((l) => (l.id === updated.id ? updated : l));
  renderLeads();
  await loadSummary();
}

function renderLeads() {
  const container = $("leads");
  if (!leads.length) {
    container.replaceChildren(el("p", "No responses yet.", { class: "hint" }));
    return;
  }
  container.replaceChildren(
    ...leads.map((lead) => {
      const box = el("div", undefined, { class: "lead" });
      box.append(
        el(
          "strong",
          when(lead.created) + " · " + lead.slug + " v" + lead.campaign_version + " · " +
            (lead.status === "qualified" ? "Qualified" : "Inquiry") + " · " + (lead.is_test ? "Test" : "Real"),
        ),
      );
      const dl = el("dl");
      for (const [label, value] of [
        ["Name", lead.name],
        ["Email", lead.email],
        ["Use", lead.use_case],
        ["Feedback", lead.feedback],
      ])
        dl.append(el("dt", label), el("dd", value || "—"));
      const notes = el("textarea", undefined, { rows: "2", maxlength: "2000", "aria-label": "Notes" });
      notes.value = lead.notes;
      const notesLabel = el("label", "Notes");
      notesLabel.append(notes);
      box.append(
        dl,
        notesLabel,
        button(lead.status === "qualified" ? "Unqualify" : "Qualify", () =>
          patchLead(lead, { status: lead.status === "qualified" ? "inquiry" : "qualified" }),
        ),
        button(lead.is_test ? "Mark real" : "Mark test", () => patchLead(lead, { is_test: !lead.is_test })),
        button("Save notes", () => patchLead(lead, { notes: notes.value })),
      );
      if (lead.name || lead.email)
        box.append(
          button("Erase contact", () => {
            if (window.confirm("Erase this name and email permanently?")) return patchLead(lead, { erase_contact: true });
          }),
        );
      box.append(
        el("p", "History: " + lead.history.map((h) => h.action + " " + when(h.created) + (h.actor ? " by " + h.actor : "")).join("; "), {
          class: "hint",
        }),
      );
      return box;
    }),
  );
}

$("new").addEventListener("click", openNew);
$("close-editor").addEventListener("click", () => ($("editor").hidden = true));
$("brief").addEventListener("submit", (event) => {
  event.preventDefault();
  run(save);
});
$("publish").addEventListener("click", () => run(publish));
$("unpublish").addEventListener("click", () => run(unpublish));
$("lead-filter").addEventListener("change", () => run(loadLeads));

run(async () => {
  const session = await api("/session");
  if (!session.user || session.user.role !== "admin") {
    $("signin").hidden = false;
    return;
  }
  csrf = session.csrf;
  $("studio").hidden = false;
  await Promise.all([loadCampaigns(), loadSummary(), loadLeads()]);
});
