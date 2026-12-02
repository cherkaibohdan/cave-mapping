"use strict";
// Keys are Terra place and catalog identifiers for the same photographed site.
window.TerraPhotoRecords = Object.create(null);
for (const [ids, photo] of [
  [["wd:Q15823183"], {
    "src": "site_photos/salzburg.webp",
    "alt": "Daylight falls across the stone floor and painted walls of the Gertraudenkapelle.",
    "summary": "At St. Peter’s cemetery, the stairs to the catacombs climb up into the cliff. Two chapels are cut into the rock. In the Gertraudenkapelle, fragments of a fresco survive on the wall.",
    "infoUrl": "https://www.salzburg.info/01-das-ist-salzburg/kirchenstadt/Kirchen-Rundgang-Flyer_2017.pdf#page=2",
    "author": "Isiwal",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Salzburg_Katakomben_Gertraudenkapelle-4333.jpg"
  }],
  [["carlsbad-caverns", "wd:Q95742097", "wd:Q273195"], {
    "src": "site_photos/carlsbad.webp",
    "alt": "Tall stalagmites in the New York Skyline formation in Carlsbad’s Big Room.",
    "summary": "The Big Room is a single chamber covering 8.2 acres. On its floor, a row of slender stalagmites rises like a distant city. The formation is called the New York Skyline.",
    "infoUrl": "https://www.nps.gov/cave/learn/news/interesting-facts-about-carlsbad-caverns.htm",
    "author": "Daniel Leifheit / NPS",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/",
    "source": "https://commons.wikimedia.org/wiki/File:New_York_Skyline%2C_Big_Room%2C_Carlsbad_Cavern_%2851201733077%29.jpg"
  }],
  [["wind-cave", "wd:Q9375154"], {
    "src": "site_photos/wind.webp",
    "alt": "Intersecting fins of calcite in Wind Cave’s Assembly Room.",
    "summary": "Look up in Wind Cave’s Assembly Room and the rock resembles a honeycomb. Thin blades of calcite once filled cracks in the limestone. As the surrounding rock wore away, the lattice was left standing.",
    "infoUrl": "https://www.nps.gov/wica/learn/nature/speleothems-boxwork.htm",
    "author": "National Park Service",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Cave_Boxwork_in_Assembly_Room_of_Wind_Cave.jpg"
  }],
  [["staple-bend", "osm:way/55946597"], {
    "src": "site_photos/staple.webp",
    "alt": "The rough arched interior of Staple Bend Tunnel, looking west toward daylight.",
    "summary": "Crews used black powder to blast this 901-foot railroad tunnel through the hillside. Finished in 1833, its rough rock interior gives way to an ornamental stone portal at the west end.",
    "infoUrl": "https://www.nps.gov/alpo/learn/historyculture/staplebend.htm",
    "author": "Coasterlover1994",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Staple_Bend_Tunnel_Interior.jpg"
  }],
  [["mammoth-cave", "wd:Q2666855"], {
    "src": "site_photos/mammoth.webp",
    "alt": "Layered limestone walls narrow around Boone Avenue in Mammoth Cave.",
    "summary": "Mammoth Cave changes shape as you move through it. Boone Avenue is a narrow canyon with limestone walls that curve around each other. Elsewhere, the Grand Avenue route opens into tall canyons and tube-shaped passages.",
    "infoUrl": "https://www.nps.gov/maca/planyourvisit/explore-all-tours.htm",
    "author": "James St. John",
    "license": "CC BY 2.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/2.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Canyon_passage_%28Boone_Avenue%2C_Mammoth_Cave%2C_Kentucky%2C_USA%29_21.jpg"
  }],
  [["jewel-cave", "wd:Q11725941"], {
    "src": "site_photos/jewel.webp",
    "alt": "A rippled ribbon of calcite hangs from the rock in Jewel Cave.",
    "summary": "A twenty-foot ribbon of “cave bacon” hangs along Jewel Cave’s Scenic Tour. Water running down an overhanging wall deposited layer after layer of calcite, building the thin, striped curtain.",
    "infoUrl": "https://www.nps.gov/jeca/formations-of-jewel-cave.htm",
    "author": "Clyde Charles Brown",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Large_specimen_of_cave_bacon_at_Jewel_Cave_National_Monument%2C_South_Dakota%2C_US.jpg"
  }],
]) {
  for (const id of ids) window.TerraPhotoRecords[id] = photo;
}
