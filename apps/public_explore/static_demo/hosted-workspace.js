(() => {
  "use strict";
  const header = document.querySelector("body > header");
  if (!header || document.getElementById("terra-workspace")) return;

  const limit = 5 * 1024 * 1024;
  const controls = document.createElement("div");
  controls.className = "workspace-controls";
  controls.innerHTML = `
    <a id="workspace-sign-in" class="button" target="_top" hidden>Sign in</a>
    <button id="workspace-files" type="button" hidden>Files</button>
    <button id="workspace-account" type="button" hidden>Account</button>`;
  header.append(controls);

  const dialog = document.createElement("dialog");
  dialog.id = "terra-workspace";
  dialog.setAttribute("aria-labelledby", "workspace-title");
  dialog.innerHTML = `
    <div class="workspace-heading">
      <h2 id="workspace-title">Private files</h2>
      <button id="workspace-close" type="button" aria-label="Close" autofocus>×</button>
    </div>
    <p id="workspace-status" role="status" aria-live="polite"></p>
    <button id="workspace-retry" type="button" hidden>Try again</button>
    <a id="workspace-dialog-sign-in" class="button" target="_top" hidden>Sign in with ChatGPT</a>
    <section id="workspace-file-view" hidden>
      <form id="workspace-upload">
        <label for="workspace-upload-file">Choose a file</label>
        <input id="workspace-upload-file" type="file" required
          accept=".pdf,.txt,.jpg,.jpeg,.png,.webp" aria-describedby="workspace-size-hint">
        <span id="workspace-size-hint" class="workspace-muted">PDF, TXT, JPG, PNG or WebP · Up to 5 MB</span>
        <label for="workspace-place">Place <span class="workspace-muted">(optional)</span></label>
        <input id="workspace-place" type="text" maxlength="160" autocomplete="off">
        <button class="primary" type="submit">Upload</button>
      </form>
      <ul id="workspace-list" aria-label="Private files"></ul>
      <p id="workspace-empty" class="workspace-muted">No files yet.</p>
    </section>
    <section id="workspace-account-view" hidden>
      <div class="workspace-account-row">
        <span id="workspace-display-name"></span>
        <a id="workspace-sign-out" target="_top">Sign out</a>
      </div>
      <details id="workspace-key-details">
        <summary>Recovery code</summary>
        <p>Save a code to recover your files if you lose this sign-in. Anyone with the code can take ownership of your files.</p>
        <button id="workspace-key" type="button">Create recovery code</button>
        <div id="workspace-key-result" hidden>
          <label for="workspace-code">Save this code somewhere private. It’s shown once.</label>
          <input id="workspace-code" type="text" autocomplete="off" spellcheck="false" readonly>
          <button type="button" id="workspace-copy">Copy code</button>
        </div>
      </details>
      <details id="workspace-restore-details" hidden>
        <summary>Recover files</summary>
        <form id="workspace-restore">
          <label for="workspace-restore-code">Recovery code from your previous account</label>
          <input id="workspace-restore-code" type="password" autocomplete="off" spellcheck="false" required>
          <button type="submit">Recover files</button>
        </form>
      </details>
    </section>`;
  document.body.append(dialog);
  const $ = id => document.getElementById("workspace-" + id);
  let snapshot = null;
  let view = "files";
  let loading = 0;
  let busy = false;

  function authLinks() {
    const returnTo = encodeURIComponent(location.pathname + location.search + location.hash);
    for (const id of ["sign-in", "dialog-sign-in"]) $(id).href = "/signin-with-chatgpt?return_to=" + returnTo;
    $("sign-out").href = "/signout-with-chatgpt?return_to=" + returnTo;
  }
  authLinks();
  window.addEventListener("hashchange", authLinks);

  async function request(path = "", options = {}) {
    const headers = options.method ? {"X-Terra-Request": "workspace", ...options.headers} : {};
    const response = await fetch("/api/workspace" + path, {
      credentials: "same-origin", cache: "no-store", ...options, headers
    });
    if (response.status === 401) {
      ++loading;
      snapshot = {user: null};
      clearSensitive();
      render();
    }
    if (response.status === 204) return {};
    let data = null;
    if (response.headers.get("content-type")?.includes("application/json")) data = await response.json();
    if (!response.ok || !data) {
      throw new Error(typeof data?.detail === "string" ? data.detail : "Couldn’t reach your account. Try again.");
    }
    return data;
  }

  function message(value, error = false) {
    $("status").textContent = value;
    $("status").classList.toggle("workspace-error", error);
  }

  function clearSensitive() {
    $("code").value = "";
    $("key-result").hidden = true;
    $("key-details").open = false;
    $("restore-details").open = false;
    $("restore").reset();
    $("upload").reset();
    $("list").replaceChildren();
    $("display-name").textContent = "";
  }

  function sizeText(size) {
    if (size < 1024) return size + " B";
    if (size < 1024 * 1024) return Math.ceil(size / 1024) + " KB";
    return (size / (1024 * 1024)).toFixed(1) + " MB";
  }

  function render() {
    const signedIn = Boolean(snapshot?.user);
    $("sign-in").hidden = !snapshot || signedIn;
    $("files").hidden = !signedIn;
    // A failed connection still leaves a way to retry from the header.
    $("account").hidden = Boolean(snapshot) && !signedIn;
    if (!dialog.open) return;
    $("title").textContent = view === "files" ? "Private files" : "Account";
    $("file-view").hidden = !signedIn || view !== "files";
    $("account-view").hidden = !signedIn || view !== "account";
    $("dialog-sign-in").hidden = !snapshot || signedIn;
    if (!signedIn) return;
    const files = snapshot.files;
    $("display-name").textContent = snapshot.user.name;
    $("key").textContent = snapshot.recovery_configured ? "Replace recovery code" : "Create recovery code";
    $("restore-details").hidden = files.length > 0;
    $("empty").hidden = files.length > 0;
    $("list").replaceChildren();
    for (const file of files) {
      const item = document.createElement("li");
      const description = document.createElement("div");
      const download = document.createElement("a");
      download.href = "/api/workspace/files/" + encodeURIComponent(file.id);
      download.download = file.name;
      download.textContent = file.name;
      const meta = document.createElement("span");
      meta.textContent = [file.place, sizeText(file.size)].filter(Boolean).join(" · ");
      const remove = document.createElement("button");
      remove.type = "button";
      remove.textContent = "Delete";
      remove.setAttribute("aria-label", "Delete " + file.name);
      remove.addEventListener("click", () => {
        if (!busy && window.confirm("Delete “" + file.name + "”?")) {
          run(async () => {
            await request("/files/" + encodeURIComponent(file.id), {method:"DELETE"});
            snapshot.files = snapshot.files.filter(entry => entry.id !== file.id);
            render();
            message("File deleted.");
            $("upload-file").focus();
          });
        }
      });
      description.append(download, meta);
      item.append(description, remove);
      $("list").append(item);
    }
  }

  async function refresh() {
    const sequence = ++loading;
    $("retry").hidden = true;
    try {
      const next = await request();
      if (sequence !== loading) return;
      snapshot = next;
      render();
      message(!next.user && dialog.open ? "Sign in to open your private files." : "");
    } catch (error) {
      if (sequence !== loading) return;
      snapshot = null;
      clearSensitive();
      render();
      message(error.message, true);
      $("retry").hidden = false;
    }
  }

  async function run(task) {
    if (busy) return;
    busy = true;
    const activeControls = [...dialog.querySelectorAll("button,input")].filter(node => !node.disabled);
    activeControls.forEach(node => node.disabled = true);
    try {
      await task();
    } catch (error) {
      message(error.message || "Something went wrong. Try again.", true);
    } finally {
      busy = false;
      activeControls.forEach(node => node.disabled = false);
    }
  }

  function open(nextView) {
    if (busy) return;
    clearSensitive();
    view = nextView;
    const detail = document.getElementById("detail");
    if (view === "files" && detail?.getClientRects().length) {
      $("place").value = (detail.querySelector("h1,h2")?.textContent || "").trim().slice(0, 160);
    }
    message("Loading…");
    if (!dialog.open) dialog.showModal();
    // Read ownership again before displaying private records.
    $("file-view").hidden = true;
    $("account-view").hidden = true;
    $("dialog-sign-in").hidden = true;
    $("title").textContent = view === "files" ? "Private files" : "Account";
    refresh();
  }

  $("files").addEventListener("click", () => open("files"));
  $("account").addEventListener("click", () => open("account"));
  $("close").addEventListener("click", () => dialog.close());
  $("retry").addEventListener("click", refresh);
  dialog.addEventListener("cancel", event => { if (busy) event.preventDefault(); });
  dialog.addEventListener("close", () => {
    clearSensitive();
    if (snapshot?.user) snapshot = {user: snapshot.user};
    message("");
  });

  $("upload").addEventListener("submit", event => {
    event.preventDefault();
    const file = $("upload-file").files[0];
    if (!file) return;
    if (file.size === 0 || file.size > limit) {
      message("Choose a nonempty file no larger than 5 MB.", true);
      return;
    }
    run(async () => {
      message("Uploading…");
      const form = new FormData();
      form.set("file", file);
      form.set("place", $("place").value.trim());
      await request("/files", {method:"POST", body:form});
      $("upload-file").value = "";
      await refresh();
      if (snapshot?.user) message("File uploaded.");
    });
  });

  $("key").addEventListener("click", () => {
    if (snapshot?.recovery_configured && !window.confirm("Replace the recovery code? The previous code will stop working.")) return;
    run(async () => {
      const {code} = await request("/recovery-key", {method:"POST"});
      snapshot.recovery_configured = true;
      render();
      $("code").value = code;
      $("key-result").hidden = false;
      $("code").disabled = false;
      $("code").focus();
      $("code").select();
      message("Recovery code created.");
    });
  });
  $("copy").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText($("code").value);
      message("Recovery code copied.");
    } catch {
      $("code").focus();
      $("code").select();
      message("Select and copy the recovery code.");
    }
  });
  $("restore").addEventListener("submit", event => {
    event.preventDefault();
    const code = $("restore-code").value.trim();
    if (!code || !window.confirm("Move the previous account’s files to this account? The recovery code can only be used once.")) return;
    run(async () => {
      await request("/recover", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({code})});
      clearSensitive();
      view = "files";
      await refresh();
      if (snapshot?.user) message("Files recovered. Create a new recovery code in Account.");
    });
  });

  window.TerraWorkspace = {openFiles: () => open("files"), openAccount: () => open("account")};
  window.addEventListener("pagehide", () => {
    ++loading;
    snapshot = null;
    if (dialog.open) dialog.close();
    clearSensitive();
  });
  window.addEventListener("pageshow", event => { if (event.persisted) refresh(); });
  refresh();
})();
