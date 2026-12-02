"use strict";
// Hand-checked access, contact and photo facts for the Austin-area caves in the public catalog.
// Every statement comes from the page named in `sources`, read on `checked`. No coordinates:
// records are matched by catalog id or by name plus an Austin/Travis County signal (austin_caves.js).
// Fields: ids (catalog ids, merged duplicates included), names, status {code, label, note},
// summary, managed {name, url}, request (a real route to ask for access, or null), inquiries and
// events (general, never an access request), documents, photo (reusable and credited, or null),
// photoPage (the organization's own photo page when nothing is reusable), sources.
(function (root) {
  const CC_BY_3 = "https://creativecommons.org/licenses/by/3.0/",
    CC_BY_SA_4 = "https://creativecommons.org/licenses/by-sa/4.0/",
    WILDLAND = { label: "Austin Water Wildland Conservation: 512-972-1660", href: "tel:+15129721660" },
    TCMA_CONTACT = { label: "TCMA contact form (info@tcmacaves.org)", href: "https://www.tcmacaves.org/contact/" },
    TCMA_CALENDAR = { label: "TCMA calendar", href: "https://www.tcmacaves.org/calendar/" };
  const data = {
    version: 1,
    checked: "2026-12-01",
    disclaimer: "Summarized from the pages linked under Sources. Rules change; confirm with the managing organization before any visit.",
    sites: [
      {
        key: "airmens-cave",
        name: "Airmen's Cave",
        names: ["Airmen's Cave", "Airman's Cave"],
        ids: ["wd:Q16002223", "osm:node/11411383297"],
        status: {
          code: "closed",
          label: "Closed to the public",
          note: "The City gated it in January 2012; access is by request to the cave manager.",
        },
        summary: "Two Bergstrom Air Force Base airmen dug open the entrance in March 1971, and a captain and local cavers mapped it that year. " +
          "It was open to the public for many years, then closed after repeated rescues of lost visitors and documented illegal activity.",
        managed: { name: "City of Austin, Austin Water (Wildland Conservation)", url: "https://www.austintexas.gov/water/wildland-caves" },
        request: {
          label: "Email the cave manager",
          href: "mailto:cait.mccann@austintexas.gov?subject=Airmens%20Cave",
          note: "Austin Water: “To request access, email the cave manager.”",
        },
        inquiries: [WILDLAND],
        events: [{ label: "Wildlands guided hikes and volunteer events (not cave trips)", href: "https://www.austintexas.gov/wildlandevents" }],
        photo: {
          file: "Airman's cave - panoramio.jpg",
          author: "goffster",
          license: "CC BY 3.0",
          license_url: CC_BY_3,
          caption: "Entrance, photographed 1 March 2008, before the 2012 gate. The photographer labelled it “Airman's cave”.",
        },
        sources: [
          { label: "Austin Water: Wildland caves", url: "https://www.austintexas.gov/water/wildland-caves" },
          { label: "City of Austin BCP Management Handbook, draft public access chapter (Dec 2018), p. 26: gate date", url: "https://services.austintexas.gov/edims/document.cfm?id=310885" },
          { label: "Commons file page for the photo", url: "https://commons.wikimedia.org/wiki/File:Airman%27s_cave_-_panoramio.jpg" },
        ],
      },
      {
        key: "backdoor-cave",
        name: "Backdoor Cave",
        names: ["Backdoor Cave"],
        ids: ["osm:node/5750365408"],
        status: {
          code: "unverified",
          label: "Access not verified",
          note: "No current City page confirms or restricts entry. The only City source found is a December 2018 draft with tracked edits.",
        },
        summary: "A short cave in Barton Creek Wilderness Park. The City's 2018 draft preserve access handbook calls it " +
          "“a relatively short non-permit cave that is not gated”, unlike the preserve's 62 permit caves.",
        managed: { name: "City of Austin, Balcones Canyonlands Preserve", url: "https://services.austintexas.gov/edims/document.cfm?id=310885" },
        request: null,
        requestNote: "No access-request route is published for this cave.",
        inquiries: [
          { label: "Ask Austin Water’s cave manager who handles access", href: "mailto:cait.mccann@austintexas.gov?subject=Backdoor%20Cave%20access%20inquiry" },
          WILDLAND,
          { label: "Parks and Recreation: Barton Creek Greenbelt (park page, no cave details)", href: "https://www.austintexas.gov/parks/locations/barton-creek-greenbelt" },
        ],
        events: [],
        photo: null,
        photoNote: "No reusable or official photo of this cave found.",
        sources: [
          { label: "City of Austin BCP Management Handbook, draft public access chapter (Dec 2018), p. 26", url: "https://services.austintexas.gov/edims/document.cfm?id=310885" },
          { label: "Parks and Recreation: Barton Creek Greenbelt", url: "https://www.austintexas.gov/parks/locations/barton-creek-greenbelt" },
        ],
      },
      {
        key: "whirlpool-cave",
        name: "Whirlpool Cave",
        names: ["Whirlpool Cave"],
        ids: ["osm:node/7383242173"],
        status: {
          code: "guided",
          label: "Guided trips only",
          note: "Gated. TCMA lists public beginner trips on the 2nd and 4th Wednesday at 6:30 pm, by email signup.",
        },
        summary: "Gated crawling cave in Travis County that the Texas Cave Management Association calls the first step for a beginning caver in Austin. " +
          "A trip is 2.5–3 hours of hands-and-knees and stomach crawling, and TCMA says it has the largest room of any Travis County cave.",
        managed: { name: "Texas Cave Management Association (TCMA)", url: "https://www.tcmacaves.org/preserves/whirlpool/" },
        request: {
          label: "Email TCMA to join a trip",
          href: "mailto:whirlpoolcavetrips@gmail.com?subject=Whirlpool%20Cave%20beginner%20trip",
          note: "Up to 5 people per signup; no youth-group or birthday trips. Bring knee and elbow pads, gloves and a headlamp.",
        },
        inquiries: [TCMA_CONTACT],
        documents: [{ label: "TCMA release form (PDF)", href: "https://www.tcmacaves.org/download/84/forms/2059/tcma-release-form.pdf" }],
        events: [
          TCMA_CALENDAR,
          { label: "Underground Texas Grotto, Austin caving club (meets 1st and 3rd Wednesdays)", href: "https://utgrotto.org/contact/" },
        ],
        photo: null,
        photoPage: {
          label: "Photos on TCMA's Whirlpool Cave page",
          href: "https://www.tcmacaves.org/preserves/whirlpool/",
          note: "TCMA's own photos with no reuse license stated, so they are not shown here.",
        },
        sources: [
          { label: "TCMA: Whirlpool Cave", url: "https://www.tcmacaves.org/preserves/whirlpool/" },
          { label: "TCMA: preserves list", url: "https://www.tcmacaves.org/preserves/" },
          { label: "Underground Texas Grotto", url: "https://utgrotto.org/" },
        ],
      },
      {
        key: "lost-oasis-cave",
        name: "Lost Oasis Cave Preserve",
        names: ["Lost Oasis Cave Preserve", "Lost Oasis Cave"],
        ids: ["wd:Q116396391", "osm:node/14192358185"],
        status: {
          code: "request",
          label: "Visits by request",
          note: "Private TCMA preserve. TCMA's preserve list says visits are by request.",
        },
        summary: "TCMA preserve in south Austin. Surveyors staking a road found the entrance in early 1985: a 60 × 30 cm hole with a strong air current. " +
          "Exploration found a main room about 11 × 12 m.",
        managed: { name: "Texas Cave Management Association (TCMA)", url: "https://www.tcmacaves.org/preserves/lostoasis/" },
        request: {
          label: "Email the preserve manager",
          href: "mailto:lostoasis@tcmacaves.org?subject=Lost%20Oasis%20Cave%20Preserve%20visit%20request",
          note: "TCMA asks for your group, its purpose, and where and when you want to visit.",
        },
        inquiries: [TCMA_CONTACT],
        events: [TCMA_CALENDAR],
        photo: {
          file: "Lost Oasis Cave Preserve.jpg",
          author: "VPaleontologist",
          license: "CC BY-SA 4.0",
          license_url: CC_BY_SA_4,
          caption: "The preserve's boundary sign and fence, photographed 29 January 2023. The cave is not visible.",
        },
        sources: [
          { label: "TCMA: Lost Oasis Cave Preserve", url: "https://www.tcmacaves.org/preserves/lostoasis/" },
          { label: "TCMA: preserves list", url: "https://www.tcmacaves.org/preserves/" },
          { label: "TCMA: contact", url: "https://www.tcmacaves.org/contact/" },
          { label: "Commons file page for the photo", url: "https://commons.wikimedia.org/wiki/File:Lost_Oasis_Cave_Preserve.jpg" },
        ],
      },
    ],
  };
  if (typeof module === "object" && module.exports) module.exports = data;
  else root.TerraAustinCavesData = data;
})(typeof window === "object" ? window : globalThis);
