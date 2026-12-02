/* Local cave descriptions and current access evidence for existing map records. */
(() => {
  "use strict";
  const records = window.TerraAustinPinData || {};
  function link(label, href) {
    const a = document.createElement("a");
    a.textContent = label;
    a.href = href;
    if (href.startsWith("https://")) {
      a.target = "_blank";
      a.rel = "noopener noreferrer";
    }
    return a;
  }
  function figure(photo) {
    const fig = document.createElement("figure");
    fig.className = "hero";
    const imageLink = link("", photo.page);
    const image = document.createElement("img");
    image.alt = photo.caption;
    image.addEventListener("error", () => imageLink.replaceChildren("View original photograph"), {once: true});
    image.src = photo.src;
    imageLink.append(image);
    const caption = document.createElement("figcaption");
    caption.append(photo.caption + " ", link(photo.author, photo.page));
    if (photo.license) caption.append(" · ", link(photo.license, photo.license_url));
    fig.append(imageLink, caption);
    return fig;
  }
  function card(record, curated) {
    const section = document.createElement("section");
    section.className = "austin-pin-card";
    const summary = document.createElement("p");
    summary.textContent = record.description;
    const access = document.createElement("p");
    access.append(record.accessText);
    if (record.accessLink) access.append(" ", link(...record.accessLink));
    section.append(curated || summary, access);
    if (!curated && record.photo) section.append(figure(record.photo));
    const references = [record.photoLink, record.source].filter(Boolean);
    if (references.length) {
      const p = document.createElement("p");
      p.className = "muted";
      references.forEach((ref, i) => {
        if (i) p.append(" · ");
        p.append(link(...ref));
      });
      section.append(p);
    }
    return section;
  }
  window.TerraAustinPins = {get: (id) => Object.hasOwn(records, id) ? records[id] : undefined, card};
})();
