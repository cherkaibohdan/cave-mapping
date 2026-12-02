(() => {
  const safeUrl = (u) => {
    try {
      const x = new URL(u, location.href);
      return /^https?:$/.test(x.protocol) ? x.href : "";
    } catch {
      return "";
    }
  };
  const localSrc = (s) => typeof s === "string" && s && !/^[a-z][a-z0-9+.-]*:|^\/\//i.test(s) && !/[\\]/.test(s);
  const record = (id) => {
    const all = window.TerraPhotoRecords;
    if (!all || typeof id !== "string" || !Object.prototype.hasOwnProperty.call(all, id)) return null;
    const r = all[id];
    return r && localSrc(r.src) ? r : null;
  };
  const credit = (text, url) => {
    const href = safeUrl(url);
    if (!href) return document.createTextNode(text);
    const a = document.createElement("a");
    a.textContent = text;
    a.href = href;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    return a;
  };

  window.TerraPhotoFigure = (id) => {
    const r = record(id);
    if (!r) return null;
    const fig = document.createElement("figure"),
      img = document.createElement("img"),
      cap = document.createElement("figcaption");
    fig.className = "hero site-photo";
    img.src = r.src;
    img.alt = r.alt || "";
    img.loading = "lazy";
    img.decoding = "async";
    img.onerror = () => fig.remove();
    cap.append(document.createTextNode("Photo: "));
    if (r.author) cap.append(credit(r.author, r.source));
    if (r.license) {
      if (r.author) cap.append(document.createTextNode(" · "));
      cap.append(credit(r.license, r.licenseUrl));
    }
    if (!r.author && !r.license && r.source) cap.append(credit("Source", r.source));
    fig.append(img, cap);
    const block = document.createElement("div");
    const description = document.createElement("p");
    description.append(r.summary, " ", credit("Source", r.infoUrl));
    block.append(fig, description);
    return block;
  };
})();
