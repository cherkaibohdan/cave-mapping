"use strict";
// Keys are Terra place and catalog identifiers for the same photographed site.
window.TerraPhotoRecords = Object.create(null);
for (const [ids, photo] of [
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
  [["wd:Q15823183"], {
    "src": "site_photos/q15823183-68442dc6.webp",
    "summary": "Salzburg’s catacombs are chambers cut into the cliff above St. Peter’s Cemetery. Hermits once lived here, and the rock also served as a burial place. A narrow stair climbs between the Gertrauden and Maximus chapels.",
    "alt": "Narrow stone staircase with a handrail climbing along a rough rock wall inside the Salzburg chambers.",
    "infoUrl": "https://www.erzabtei.at/de/kloster/index.asp?dat=Friedhof-Katakomben",
    "author": "Isiwal",
    "source": "https://commons.wikimedia.org/wiki/File:Salzburg_Katakomben_Maximuskapelle_Treppe-4355.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q5054927"], {
    "src": "site_photos/q5054927-bd189e8a.webp",
    "summary": "Cave Without a Name is a limestone cave formed by dissolving rock, in the Texas Hill Country near Boerne. It has National Natural Landmark status.",
    "alt": "Warm orange-lit stalactites and flowstone columns glowing against a dark cave chamber.",
    "infoUrl": "https://en.wikipedia.org/wiki/Cave_Without_a_Name",
    "author": "Peggy Hollin at en.wikipedia",
    "source": "https://commons.wikimedia.org/wiki/File:Queen%27s_throne.JPG",
    "license": "CC0",
    "licenseUrl": "https://creativecommons.org/publicdomain/zero/1.0/deed.en"
  }],
  [["wd:Q387762"], {
    "src": "site_photos/q387762-c71cb28f.webp",
    "summary": "Kartchner Caverns is a limestone cave system near Benson, Arizona, protected within a state park. Local cavers found it in 1974, and its mineral formations are still growing.",
    "alt": "Wide cave chamber with warm-lit rock walls, hanging formations and a pale pool on the floor.",
    "infoUrl": "https://en.wikipedia.org/wiki/Kartchner_Caverns_State_Park",
    "author": "Mike Lewis",
    "source": "https://commons.wikimedia.org/wiki/File:Kartchner_Big_Room.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q639485"], {
    "src": "site_photos/q639485-2f4f7321.webp",
    "summary": "Blanchard Springs Caverns is a three-level cave system in the Ozark–St. Francis National Forest in northern Arkansas. Its Ghost Room is a small but richly decorated chamber on the uppermost level, with a huge white flowstone.",
    "alt": "Smooth white flowstone mass beside hanging stalactites in a dim, warmly lit cave room.",
    "infoUrl": "https://en.wikipedia.org/wiki/Blanchard_Springs_Caverns",
    "author": "Eric Hunt",
    "source": "https://commons.wikimedia.org/wiki/File:Ghost_Room.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q5434180"], {
    "src": "site_photos/q5434180-457ccaab.webp",
    "summary": "Fantastic Caverns is a cave in Springfield, Missouri. Its route follows the path left by an ancient underground river, and Jeep-drawn trams drive along that path.",
    "alt": "Two large ridged, light-colored flowstone columns standing side by side in a dark cavern.",
    "infoUrl": "https://en.wikipedia.org/wiki/Fantastic_Caverns",
    "author": "Nfarrow",
    "source": "https://commons.wikimedia.org/wiki/File:The_Hall_of_Giants.jpg",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/"
  }],
  [["wd:Q2101566"], {
    "src": "site_photos/q2101566-5cee4422.webp",
    "summary": "Lake Shasta Caverns is a network of caves near the McCloud arm of Shasta Lake in California. It was formerly known as Chalk Cave and Baird Cave, after Spencer Fullerton Baird.",
    "alt": "Tall white stalagmite and hanging stalactites lit against warm orange rock in a cave.",
    "infoUrl": "https://en.wikipedia.org/wiki/Lake_Shasta_Caverns",
    "author": "Oleg Alexandrov",
    "source": "https://commons.wikimedia.org/wiki/File:Shasta_Caverns4.JPG",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q15903"], {
    "src": "site_photos/q15903-db6738c0.webp",
    "summary": "Postojna Cave is a karst cave system in southwestern Slovenia, near the town of Postojna. It was created by the Pivka River and is also known in German as Adelsberger Grotte.",
    "alt": "Warmly lit stalagmite columns rise from a rocky cave floor beneath a rough pale ceiling",
    "infoUrl": "https://en.wikipedia.org/wiki/Postojna_Cave",
    "author": "Original uploader was Boštjan Burger ( Lander ) at sl.wikipedia",
    "source": "https://commons.wikimedia.org/wiki/File:Burger_PostojnskaJama.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/"
  }],
  [["wd:Q1259107"], {
    "src": "site_photos/q1259107-3b61f901.webp",
    "summary": "Driny is a limestone cave in the Little Carpathians of western Slovakia, about two kilometres southwest of Smolenice. It was not fully explored until 1929, and was declared a nature monument in 1968.",
    "alt": "Orange-lit stalactites and stalagmites beside a dark, rough-walled passage curving away into the cave",
    "infoUrl": "https://en.wikipedia.org/wiki/Driny",
    "author": "Peko",
    "source": "https://commons.wikimedia.org/wiki/File:Driny_cave_interior_12.JPG",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q1033211"], {
    "src": "site_photos/q1033211-6aac00e8.webp",
    "summary": "Cango Caves are a system of tunnels and chambers in Precambrian limestone at the foot of the Swartberg range, near Oudtshoorn in South Africa's Western Cape. The system extends beyond four kilometres.",
    "alt": "Warmly lit stalactites, stalagmites and flowstone columns filling a large cave hall",
    "infoUrl": "https://en.wikipedia.org/wiki/Cango_Caves",
    "author": "Rute Martins of Leoa's Photography ( www.leoa.co.za )",
    "source": "https://commons.wikimedia.org/wiki/File:Cango_Caves-001.JPG",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q1480756"], {
    "src": "site_photos/q1480756-f5434391.webp",
    "summary": "Wonder Cave is a single large limestone chamber at Kromdraai in the Cradle of Humankind, Gauteng, South Africa. Miners found it in the late nineteenth century while dynamiting limestone for cement.",
    "alt": "Pale stalactites hanging from a dark cave ceiling above shadowed stalagmite formations",
    "infoUrl": "https://en.wikipedia.org/wiki/Wonder_Cave_(Kromdraai,_Gauteng)",
    "author": "Bothar at English Wikipedia",
    "source": "https://commons.wikimedia.org/wiki/File:WonderCaves_Stalagmites.JPG",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/"
  }],
  [["wd:Q2670579"], {
    "src": "site_photos/q2670579-eee1a024.webp",
    "summary": "Avshalom Cave, known to scientists as Soreq Cave, is a cave in the Judean hills of Israel with a dense concentration of stalactites. Its formations also serve as a record of climate over about 185,000 years.",
    "alt": "Orange-lit cave chamber with dense stalactites, columns and glowing stalagmites over a dark floor",
    "infoUrl": "https://en.wikipedia.org/wiki/Avshalom_Cave",
    "author": "Relly.hendel",
    "source": "https://commons.wikimedia.org/wiki/File:Soreq_Cave.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q1573013"], {
    "src": "site_photos/q1573013-c71c4b12.webp",
    "summary": "Melissani is a cave lake, or cenote, on the Greek island of Kefalonia, northwest of Sami. It formed in 1953 when a collapse of limestone bedrock exposed the groundwater.",
    "alt": "Turquoise underground lake beneath a rocky cave opening, with a small boat floating",
    "infoUrl": "https://en.wikipedia.org/wiki/Melissani_Cave",
    "author": "Matt Sims",
    "source": "https://commons.wikimedia.org/wiki/File:Melissani_Cave,_Kefalonia_1.jpg",
    "license": "CC BY 2.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/2.0"
  }],
  [["wd:Q16328676"], {
    "src": "site_photos/q16328676-0c6c9576.webp",
    "summary": "Cave of the Lakes is an old underground river cave of three levels near Kastria, Achaea, Greece. In summer it dries to leave thirteen lakes, while winter snowmelt turns it into a flowing river with waterfalls.",
    "alt": "Sweeping curtains of cream and brown flowstone and stalactites lit against a gray rock wall",
    "infoUrl": "https://en.wikipedia.org/wiki/Cave_of_the_Lakes",
    "author": "Ore.mk",
    "source": "https://commons.wikimedia.org/wiki/File:Lake_cave_(5).JPG",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q2756370"], {
    "src": "site_photos/q2756370-97083d24.webp",
    "summary": "Devetashka Cave is a large karst cave beside the Osam river near the village of Devetaki in Bulgaria. People occupied it continuously for tens of thousands of years, and bats still live there.",
    "alt": "Enormous cave mouth framing green daylight, with a grassy slope descending into shadow",
    "infoUrl": "https://en.wikipedia.org/wiki/Devetashka_Cave",
    "author": "Mincov",
    "source": "https://commons.wikimedia.org/wiki/File:%D0%9A%D1%83%D1%80%D1%88%D1%83%D0%BD%D0%B0,%D0%94%D0%B5%D0%B2%D0%B5%D1%82%D0%B0%D1%88%D0%BA%D0%B0_%D0%BF%D0%B5%D1%89%D0%B5%D1%80%D0%B0_032.JPG",
    "license": "CC BY 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/3.0"
  }],
  [["wd:Q3657889"], {
    "src": "site_photos/q3657889-57affecc.webp",
    "summary": "Prohodna is a karst cave in the Iskar Gorge near Karlukovo in north-central Bulgaria. Two eye-shaped holes in its ceiling are known as the \"Eyes of God.\"",
    "alt": "Curved brown cave ceiling with a rounded skylight showing blue sky and white clouds",
    "infoUrl": "https://en.wikipedia.org/wiki/Prohodna",
    "author": "Kaloyan Karaivanov",
    "source": "https://commons.wikimedia.org/wiki/File:Prohodna_cave_entrance_panorama.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q1450358"], {
    "src": "site_photos/q1450358-29d62479.webp",
    "summary": "Marble Cave is a cave on the lower plateau of the Chatyr-Dag massif in Crimea. It was admitted to the International Association of Equipped Caves in 1992.",
    "alt": "Pale stalactites and thick stalagmites in a softly lit cave chamber with rippled ceiling",
    "infoUrl": "https://en.wikipedia.org/wiki/Marble_Cave_(Crimea)",
    "author": "Maxim Gavrilyuk",
    "source": "https://commons.wikimedia.org/wiki/File:Marmurova_pechera2.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q4852313"], {
    "src": "site_photos/q4852313-afc2d714.webp",
    "summary": "Ballıca Cave is a small fossil cave near Pazar in Tokat Province, Turkey, arranged on several levels. Its halls include a Stalactite and Stalagmite Hall, a Fossil Hall and a Bat Hall.",
    "alt": "Golden-lit rough cave walls and stalactites with green lights glowing in the dark passage beyond",
    "infoUrl": "https://en.wikipedia.org/wiki/Ball%C4%B1ca_Cave",
    "author": "Ümit1991",
    "source": "https://commons.wikimedia.org/wiki/File:Ballica-magarasi_109064.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q1643807"], {
    "src": "site_photos/q1643807-acf270f9.webp",
    "summary": "Psychro Cave, also known as Dikteon Andron, is an ancient Minoan sacred cave on the Lasithi plateau in eastern Crete. Some early twentieth-century scholars linked it to Zeus's upbringing, though later scholars disputed this.",
    "alt": "Visitors on a lit walkway among large stalactites and stalagmites in an amber cave",
    "infoUrl": "https://en.wikipedia.org/wiki/Psychro_Cave",
    "author": "Jerzy Strzelecki",
    "source": "https://commons.wikimedia.org/wiki/File:Cave_Dikti12(js).jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q4952411"], {
    "src": "site_photos/q4952411-b1d42b98.webp",
    "summary": "Boyden Cavern is a cave in Giant Sequoia National Monument, within California's Sequoia National Forest. It lies along the Kings Canyon Scenic Byway in Fresno County, just west of Kings Canyon National Park.",
    "alt": "Pale, ribbed cave drapery hanging from a dark ceiling, lit brightly against black surroundings",
    "infoUrl": "https://en.wikipedia.org/wiki/Boyden_Cavern",
    "author": "Vlad & Marina Butsky",
    "source": "https://commons.wikimedia.org/wiki/File:Cave_drapery,_Boyden_Cave,_Calif.jpg",
    "license": "CC BY 2.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/2.0"
  }],
  [["wd:Q3364043"], {
    "src": "site_photos/q3364043-579b36fb.webp",
    "summary": "Florida Caverns State Park, on the Chipola River near Marianna, protects a karst landscape of named caves. The passages were dissolved from limestone as the river cut its valley deeper and the water table fell.",
    "alt": "Warmly lit flowstone and columns glowing orange beneath a low, dark cave ceiling",
    "infoUrl": "https://en.wikipedia.org/wiki/Florida_Caverns_State_Park",
    "author": "Tim Ross",
    "source": "https://commons.wikimedia.org/wiki/File:FLCaverns-Jan2007.jpg",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/"
  }],
  [["wd:Q6886428"], {
    "src": "site_photos/q6886428-5e792e2a.webp",
    "summary": "Moaning Cavern is a vertical solution cave in Calaveras County, California, formed along a fracture in metamorphosed limestone. Its developed section is a spacious shaft, descended partly by a spiral staircase built in the early 1900s.",
    "alt": "Tall textured cave wall rising beside a lit chamber with distant lights and structure",
    "infoUrl": "https://en.wikipedia.org/wiki/Moaning_Cavern",
    "author": "UnifiedFunctionality",
    "source": "https://commons.wikimedia.org/wiki/File:Moaning_Cavern_%22chocolate_fountain%22.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q5193847"], {
    "src": "site_photos/q5193847-06e5ae9b.webp",
    "summary": "Cumberland Caverns is a cave in Warren County, Tennessee, near the town of McMinnville, and is designated a National Natural Landmark.",
    "alt": "Three golden stalagmite columns lit from below in a dark cavern with arching ceiling",
    "infoUrl": "https://en.wikipedia.org/wiki/Cumberland_Caverns",
    "author": "Denlah",
    "source": "https://commons.wikimedia.org/wiki/File:Cumberland_Caverns_-_Three_Chessmen.JPG",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q5612364"], {
    "src": "site_photos/q5612364-87b7b60a.webp",
    "summary": "Grutas de García is a cave complex inside the Sierra del Fraile mountain and protected area in Nuevo León, northern Mexico, about 30 km from Monterrey.",
    "alt": "Orange-lit curtain formations in a rounded cave alcove with a small figure silhouetted at left",
    "infoUrl": "https://en.wikipedia.org/wiki/Grutas_de_Garc%C3%ADa",
    "author": "Chris Muenzer",
    "source": "https://commons.wikimedia.org/wiki/File:Grutas_de_Garc%C3%ADa.jpg",
    "license": "CC BY 2.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/2.0"
  }],
  [["wd:Q2918763"], {
    "src": "site_photos/q2918763-fed9a594.webp",
    "summary": "California Caverns is a limestone cave in Cave City, in the Sierra Nevada foothills of Calaveras County, California. It consists of a series of interconnected caverns in the Mother Lode region.",
    "alt": "Clusters of pale stalactites hanging over dark rock in a softly lit cave room",
    "infoUrl": "https://en.wikipedia.org/wiki/California_Caverns",
    "author": "Dave Bunnell",
    "source": "https://commons.wikimedia.org/wiki/File:California_Caverns.jpg",
    "license": "CC BY 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/3.0"
  }],
  [["wd:Q21013094"], {
    "src": "site_photos/q21013094-4c7757cd.webp",
    "summary": "La Verna is a cave in Sainte-Engrâce in the French Pyrenees, where a mined tunnel leads into an enormous chamber, the Salle de la Verna. A river cascades into it from halfway up its east wall.",
    "alt": "Visitor platform and a shaft of light crossing a vast, dark cave chamber",
    "infoUrl": "https://en.wikipedia.org/wiki/La_Verna_Cave",
    "author": "Camuspeleo",
    "source": "https://commons.wikimedia.org/wiki/File:La_Verna_platform.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q1684173"], {
    "src": "site_photos/q1684173-b01476d8.webp",
    "summary": "Schellenberg Ice Cave is an ice-filled cave in the Untersberg massif of the Berchtesgaden Alps, near the Austrian border. It was first mentioned in writing in 1826 and fully explored by 1874.",
    "alt": "Caver in red jacket with headlamp beside a smooth wall of ice and rock",
    "infoUrl": "https://en.wikipedia.org/wiki/Schellenberg_Ice_Cave",
    "author": "Snsurver",
    "source": "https://commons.wikimedia.org/wiki/File:R5075305_SchellenbergerEish%C3%B6hle.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q2674737"], {
    "src": "site_photos/q2674737-0c6277db.webp",
    "summary": "Raj Cave, also called Paradise Cave, is a horizontal karst cave inside Malik hill, south of Kielce in Poland's Holy Cross Mountains.",
    "alt": "Tall stalagmite column and boulders reflected in still water beneath hanging stalactites",
    "infoUrl": "https://en.wikipedia.org/wiki/Paradise_Cave",
    "author": "PT Łysogóry",
    "source": "https://commons.wikimedia.org/wiki/File:Raj_Cave_stalagmite_2020.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q874850"], {
    "src": "site_photos/q874850-1ba23783.webp",
    "summary": "Lamprechtsofen is a limestone karst river cave in the Leogang Mountains of Salzburg state, Austria, near Weißbach bei Lofer. It descends 1,735 metres.",
    "alt": "Wooden walkways winding through a glowing orange-lit cave passage with dark rock walls",
    "infoUrl": "https://en.wikipedia.org/wiki/Lamprechtsofen",
    "author": "Sebastian Grünwald",
    "source": "https://commons.wikimedia.org/wiki/File:Lamprechtsofen_-_Lamprechtsh%C3%B6hle_-_Lamprechts_Cave_-_2.JPG",
    "license": "CC BY 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/3.0"
  }],
  [["wd:Q11087651"], {
    "src": "site_photos/q11087651-ec09137b.webp",
    "summary": "The Mladeč caves are a complex of fissure corridors and chambers inside the calcite hill of Třesín in the Czech Republic. Stalactites, stalagmites and sinter decorate them, with highlights called Nature's Temple and the Virgin Cave.",
    "alt": "Single lit stalagmite with layered, rounded form standing in a dark cave",
    "infoUrl": "https://en.wikipedia.org/wiki/Mlade%C4%8D_Caves",
    "author": "Nazgul02",
    "source": "https://commons.wikimedia.org/wiki/File:Mlade%C4%8Dsk%C3%A1_jeskyn%C4%9B_1.JPG",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q2607150"], {
    "src": "site_photos/q2607150-b74a721f.webp",
    "summary": "Kungur Ice Cave is a karst cave on the right bank of the Sylva River near Kungur in Perm Krai, Russia. It is noted for its ice formations.",
    "alt": "Ice formations and rock lit in blue, orange and white inside a cave grotto",
    "infoUrl": "https://en.wikipedia.org/wiki/Kungur_Ice_Cave",
    "author": "Владимир Чуприков / reworked by A.Savin",
    "source": "https://commons.wikimedia.org/wiki/File:%D0%9F%D0%BE_%D0%B3%D1%80%D0%BE%D1%82%D0%B0%D0%BC_%D0%BF%D0%B5%D1%89%D0%B5%D1%80%D1%8B_1.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q6549953"], {
    "src": "site_photos/q6549953-6332ede8.webp",
    "summary": "Sangtarashan, also called Sangshekanan, is a hand-carved excavation south of Jahrom in southern Iran, not a natural cave. It has several corridors, columns and openings and dates back about 150 years.",
    "alt": "Wide carved chamber with thick stone pillars and daylight entering through an opening",
    "infoUrl": "https://en.wikipedia.org/wiki/Sangtarashan_cave",
    "author": "مجتبی امیرزاده",
    "source": "https://commons.wikimedia.org/wiki/File:Sangshekan.JPG",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/"
  }],
  [["wd:Q10954073"], {
    "src": "site_photos/q10954073-fd1c5d6a.webp",
    "summary": "Mammoth Cave is a large limestone cave south of Margaret River in Western Australia, in Leeuwin-Naturaliste National Park and surrounded by karri and marri forest. Fossils of extinct animals have been found inside.",
    "alt": "Warmly lit cave chamber with dense stalactites overhead and rocky floor below",
    "infoUrl": "https://en.wikipedia.org/wiki/Mammoth_Cave_(Western_Australia)",
    "author": "The original uploader was Tirin at English Wikipedia .",
    "source": "https://commons.wikimedia.org/wiki/File:Mammoth_Cave_Western_Australia.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/"
  }],
  [["wd:Q1585579"], {
    "src": "site_photos/q1585579-6c5a1880.webp",
    "summary": "Harmanecká Cave is a stalactite cave in central Slovakia, on the northern side of the Kotolnica massif. It formed in dark-grey Middle Triassic Gutenstein limestone.",
    "alt": "Pale stalactites hang from a rough cave ceiling above a green pool of water.",
    "infoUrl": "https://en.wikipedia.org/wiki/Harmaneck%C3%A1_Cave",
    "author": "Juloml",
    "source": "https://commons.wikimedia.org/wiki/File:Harmanecka_cave_2.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q11450564"], {
    "src": "site_photos/q11450564-89c51f67.webp",
    "summary": "Akkadō is a limestone cavern in Iwaizumi, Iwate Prefecture, in northern Japan. The Japanese government designated it a natural monument in 1980.",
    "alt": "Spotlit stalactites and columns glow in a dark chamber, with a wooden railing in the foreground.",
    "infoUrl": "https://en.wikipedia.org/wiki/Akkad%C5%8D",
    "author": "(関西地方)",
    "source": "https://commons.wikimedia.org/wiki/File:Akkado_SHINDEN.jpg",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/"
  }],
  [["wd:Q685710"], {
    "src": "site_photos/q685710-a8d791d1.webp",
    "summary": "Grotte aux Fées, meaning Cave of the Fairies, is a natural limestone cave in the cliffs above Saint-Maurice in Valais, Switzerland. It contains an underground waterfall about 77 metres high.",
    "alt": "A pale waterfall flows down a lit cave wall beside a railed walkway.",
    "infoUrl": "https://en.wikipedia.org/wiki/Grotte_aux_F%C3%A9es_(Switzerland)",
    "author": "Tania81",
    "source": "https://commons.wikimedia.org/wiki/File:Grotte_aux_F%C3%A9es.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q1517071"], {
    "src": "site_photos/q1517071-1f77c44d.webp",
    "summary": "Ledenika is a karst cave in the northwestern Balkan Mountains of Bulgaria, near Vratsa, with galleries of stalactites and stalagmites. A peak on Graham Land in Antarctica is named after it.",
    "alt": "Warmly lit stalactites and stalagmites crowd a large cave chamber, with a path along one side.",
    "infoUrl": "https://en.wikipedia.org/wiki/Ledenika",
    "author": "Martin Marinov",
    "source": "https://commons.wikimedia.org/wiki/File:LedenikaCave.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q5055055"], {
    "src": "site_photos/q5055055-33ae2894.webp",
    "summary": "Caverna do Diabo, meaning Devil's Cave and also called Caverna da Tapagem, is a cave in Caverna do Diabo State Park in São Paulo state, Brazil, next to Alto Ribeira Tourist State Park.",
    "alt": "Long exposure shows golden flowstone formations beside an illuminated staircase descending through a cave.",
    "infoUrl": "https://en.wikipedia.org/wiki/Caverna_da_Tapagem",
    "author": "Jônatas Cunha from Itapeúna, Brasil",
    "source": "https://commons.wikimedia.org/wiki/File:Caverna_do_Diabo5.jpg",
    "license": "CC BY-SA 2.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/2.0"
  }],
  [["wd:Q866295"], {
    "src": "site_photos/q866295-9cff71f6.webp",
    "summary": "Biserujka is a karst cave on the Croatian island of Krk, near Dobrinj, whose entrance is hidden inside a plain stone house in bare karst terrain. One hall is suited to concerts.",
    "alt": "A lit walkway winds past dense stalactites and stalagmites in a golden-brown cave.",
    "infoUrl": "https://en.wikipedia.org/wiki/Biserujka",
    "author": "Steffen 962",
    "source": "https://commons.wikimedia.org/wiki/File:Biserujka_H%C3%B6hle_2007_Kroatien_112.jpg",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/"
  }],
  [["wd:Q7714247"], {
    "src": "site_photos/q7714247-cd09790e.webp",
    "summary": "The Well of Souls is a partly natural, partly man-made cave beneath the Dome of the Rock in Jerusalem. Its name comes from a medieval Islamic legend about spirits of the dead.",
    "alt": "Daylight streams through a round opening in a rock ceiling above a dim chamber with a lamp.",
    "infoUrl": "https://en.wikipedia.org/wiki/Well_of_Souls",
    "author": "Eassa",
    "source": "https://commons.wikimedia.org/wiki/File:Opening_in_the_Foundation_Stone_at_The_Dome_Of_The_Rock.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q2662680"], {
    "src": "site_photos/q2662680-ed7c7aa6.webp",
    "summary": "The Neptune Caves, also called Grottes de l'Adugeoir, are a series of natural caves on the Eau Noire river near Petigny in Couvin, Wallonia, Belgium. An underground river runs through part of it.",
    "alt": "Dark cave wall of layered rock with pale flowstone and dripping formations lit from within",
    "infoUrl": "https://en.wikipedia.org/wiki/Neptune_Caves",
    "author": "Trougnouf (Benoit Brummer)",
    "source": "https://commons.wikimedia.org/wiki/File:Grottes_de_Neptune_(DSC05238).jpg",
    "license": "CC BY 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/4.0"
  }],
  [["wd:Q12867363"], {
    "src": "site_photos/q12867363-42039a3e.webp",
    "summary": "Navenakhevi Cave is a karst cave near Navenakhevi village in Terjola Municipality, Imereti, western Georgia, at 235 metres above sea level. It was refurbished in 2017 as a tourist attraction.",
    "alt": "Narrow golden-lit cave passage with wooden railings and a staircase descending into shadow",
    "infoUrl": "https://en.wikipedia.org/wiki/Navenakhevi_Cave_Natural_Monument",
    "author": "Ninomirotadze",
    "source": "https://commons.wikimedia.org/wiki/File:%E1%B2%9C%E1%83%90%E1%83%95%E1%83%94%E1%83%9C%E1%83%90%E1%83%AE%E1%83%94%E1%83%95%E1%83%98%E1%83%A1_%E1%83%9B%E1%83%A6%E1%83%95%E1%83%98%E1%83%9B%E1%83%94.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q775801"], {
    "src": "site_photos/q775801-9d7ee9f4.webp",
    "summary": "Scărișoara Cave is an ice cave in Romania's Apuseni Mountains, in the western Romanian Carpathians. It has also been described as a glacier cave.",
    "alt": "Cluster of tall white ice stalagmites glowing against dark brown cave walls",
    "infoUrl": "https://en.wikipedia.org/wiki/Sc%C4%83ri%C8%99oara_Cave",
    "author": "Beradrian at the English-language Wikipedia",
    "source": "https://commons.wikimedia.org/wiki/File:Pestera_Scarisoara_-_Sala_Biserica.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0/"
  }],
  [["wd:Q132177937"], {
    "src": "site_photos/q132177937-00d6d6b5.webp",
    "summary": "Lake Neuron is an underground thermal lake near Leskovik, Albania, lying 127 metres underground. Scientists discovered it in 2025.",
    "alt": "Bright turquoise pool in a cave, ringed by curving banded white rock walls",
    "infoUrl": "https://en.wikipedia.org/wiki/Lake_Neuron",
    "author": "Marek Audy",
    "source": "https://commons.wikimedia.org/wiki/File:Lake_Neuron,_southern_quarter.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q5250695"], {
    "src": "site_photos/q5250695-ca336dc7.webp",
    "summary": "Deer Cave, or Gua Rusa, is a cave in Gunung Mulu National Park in Sarawak, Malaysia, surveyed in 1961 by G. E. Wilford of the British Borneo Geological Survey. Its name is said to come from deer that licked salt-bearing rocks and sheltered there.",
    "alt": "Huge dim cave passage with a thin waterfall and daylight glowing at the far end",
    "infoUrl": "https://en.wikipedia.org/wiki/Deer_Cave",
    "author": "Dave Bunnell / Under Earth Images",
    "source": "https://commons.wikimedia.org/wiki/File:Deer_Cave_passage.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q28197238"], {
    "src": "site_photos/q28197238-9a34a85f.webp",
    "summary": "The Tú Làn cave system lies on the Nan river in Tân Hóa village, Minh Hóa District, Quang Binh, Vietnam, about 70 km northwest of Phong Nha–Ke Bang National Park.",
    "alt": "Silhouetted people with raised arms stand inside a cave mouth framing bright green foliage",
    "infoUrl": "https://en.wikipedia.org/wiki/T%C3%BA_L%C3%A0n_Caves_System",
    "author": "Bbbaongoc",
    "source": "https://commons.wikimedia.org/wiki/File:Tu_Lan_Caves_System.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q2091650"], {
    "src": "site_photos/q2091650-09e69a75.webp",
    "summary": "Viengxay is a network of limestone caves in Houaphanh Province, northeastern Laos, used by Pathet Lao forces to shelter from American bombing during the Second Indochina War. They held a hospital, school, offices, shops and a theatre.",
    "alt": "Wide limestone cave chamber with rough overhanging rock and daylight entering at the far end",
    "infoUrl": "https://en.wikipedia.org/wiki/Viengxay_Caves",
    "author": "GuillaumeG",
    "source": "https://commons.wikimedia.org/wiki/File:Grotte_de_spectacle.JPG",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q2671839"], {
    "src": "site_photos/q2671839-34eeb6bf.webp",
    "summary": "Kom el Shoqafa is a burial complex tunnelled into bedrock in Alexandria, Egypt, dating to the second century CE. Many of its features blend Egyptian, Greek and Roman styles.",
    "alt": "Warmly lit carved tomb facade with columns and a pediment inside a rock-cut chamber",
    "infoUrl": "https://en.wikipedia.org/wiki/Catacombs_of_Kom_El_Shoqafa",
    "author": "Asiatologist",
    "source": "https://commons.wikimedia.org/wiki/File:%CE%9A%CE%B1%CF%84%CE%B1%CE%BA%CF%8C%CE%BC%CE%B2%CE%B5%CF%82_%CE%9A%CE%BF%CE%BC_%CE%95%CE%BB_%CE%A3%CE%BF%CF%85%CE%BA%CE%AC%CF%86%CE%B1.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q1547654"], {
    "src": "site_photos/q1547654-d37a9afd.webp",
    "summary": "Lummelunda Cave is a karst cave north of Visby on Gotland, Sweden, formed by drainage water from the Martebo mire. Three teenage boys found its main part, although the entrance had been known for centuries.",
    "alt": "View from the dark cave interior toward a bright green opening, with a stream reflecting light",
    "infoUrl": "https://en.wikipedia.org/wiki/Lummelunda_Cave",
    "author": "Carl von Blixen",
    "source": "https://commons.wikimedia.org/wiki/File:Lummelundagrottans_mynning_inifran.jpg",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/"
  }],
  [["wd:Q263710"], {
    "src": "site_photos/q263710-ce5b79df.webp",
    "summary": "Gutmanis Cave is a sandstone cave beside the Gauja River in Gauja National Park near Sigulda, Latvia. Its walls carry inscriptions from the 17th century.",
    "alt": "Broad orange sandstone cave recess with a curved path running across its sunlit floor",
    "infoUrl": "https://en.wikipedia.org/wiki/Gutman%27s_Cave",
    "author": "Gatis Pāvils",
    "source": "https://commons.wikimedia.org/wiki/File:Gutmana_ala3_8sep07.jpg",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/"
  }],
  [["wd:Q184272"], {
    "src": "site_photos/q184272-41214a4e.webp",
    "summary": "Zedekiah's Cave, also called Solomon's Quarries, is an underground limestone quarry beneath the Muslim Quarter of Jerusalem's Old City. It was carved over several thousand years and runs the length of five city blocks.",
    "alt": "Warm golden light fills a rock-cut quarry gallery with square pillars and a dark floor",
    "infoUrl": "https://en.wikipedia.org/wiki/Zedekiah%27s_Cave",
    "author": "Zairon",
    "source": "https://commons.wikimedia.org/wiki/File:Jerusalem_Zedekia-H%C3%B6hle_22.JPG",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q12244393"], {
    "src": "site_photos/q12244393-d4b524d8.webp",
    "summary": "The Caves of Hercules are an archaeological cave complex at Cape Spartel, near the Moroccan city of Tangier, on the country's northwestern coast.",
    "alt": "Lamplit cave chamber whose walls are covered in rounded, scalloped millstone-cut hollows",
    "infoUrl": "https://en.wikipedia.org/wiki/Caves_of_Hercules",
    "author": "Diego Delso",
    "source": "https://commons.wikimedia.org/wiki/File:Cuevas_de_H%C3%A9rcules,_Cabo_Espartel,_Marruecos,_2015-12-11,_DD_22-24_HDR.JPG",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q38593"], {
    "src": "site_photos/q38593-0e256135.webp",
    "summary": "Baatara gorge sinkhole, also called the Cave of the Three Bridges, is a Jurassic limestone pothole near Tannourine, Lebanon. Three natural bridges rise one above another over the chasm, with a spring-melt waterfall behind them.",
    "alt": "Dark sinkhole opening beneath overhanging rock bridges, with green vegetation at the rim",
    "infoUrl": "https://en.wikipedia.org/wiki/Baatara_gorge_waterfall",
    "author": "Elie plus at English Wikipedia",
    "source": "https://commons.wikimedia.org/wiki/File:Baatara_gorge.JPG",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q29415392"], {
    "src": "site_photos/q29415392-0786070b.webp",
    "summary": "Cueva de Saturno is a cenote cave near Varadero in Matanzas Province, Cuba, with a large opening and several side caverns. Blind cavefish and cave shrimp live in its water.",
    "alt": "Stalactite-hung cave ceiling above a bright blue pool and pale flowstone formations",
    "infoUrl": "https://en.wikipedia.org/wiki/Cueva_de_Saturno",
    "author": "Emmanuel Huybrechts from Laval, Canada",
    "source": "https://commons.wikimedia.org/wiki/File:Cueva_Saturno,_Cuba_(5974966696).jpg",
    "license": "CC BY 2.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/2.0"
  }],
  [["wd:Q1551739"], {
    "src": "site_photos/q1551739-727976bb.webp",
    "summary": "Grønligrotta is a marble karst cave in Rana Municipality, Nordland, northern Norway, in the valley of Røvassdalen. It was first explored in 1914.",
    "alt": "Lit, water-sculpted marble pothole with a small stream running down its smooth curved walls",
    "infoUrl": "https://en.wikipedia.org/wiki/Gr%C3%B8nnligrotta",
    "author": "Kroelleboelle",
    "source": "https://commons.wikimedia.org/wiki/File:Gr%C3%B6nligrotta_Strudelloch.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q7272782"], {
    "src": "site_photos/q7272782-3b3b93f6.webp",
    "summary": "A cluster of natural and hand-cut caves beside the Qumran archaeological site in the Judaean Desert. Ancient manuscripts known as the Dead Sea Scrolls were found inside them.",
    "alt": "Dark rocky cave opening framing a bright view of desert and distant sea",
    "infoUrl": "https://en.wikipedia.org/wiki/Qumran_Caves",
    "author": "Eric Matson",
    "source": "https://commons.wikimedia.org/wiki/File:Jericho_and_Dead_Sea_area_and_River_Jordan._Qumran,_caves_where_Dead_Sea_scrolls_were_found._Dead_Sea_in_distance_LOC_matpc.22897_(cropped_and_level_adjusted).jpg",
    "license": "Public domain",
    "licenseUrl": "https://creativecommons.org/publicdomain/mark/1.0/"
  }],
  [["wd:Q1662138"], {
    "src": "site_photos/q1662138-500e2fbc.webp",
    "summary": "Marble Cave, also called Gadime Cave, is a limestone karst cave beneath the village of Gadime e Ulët in Kosovo. A villager found it in 1966 while working a garden plot, and much remains unexplored.",
    "alt": "Wide cave chamber with layered rock ceiling, stalactites and lit rubble floor",
    "infoUrl": "https://en.wikipedia.org/wiki/Marble_Cave,_Kosovo",
    "author": "Arben Llapashtica",
    "source": "https://commons.wikimedia.org/wiki/File:Shpella_e_gadimes_foto_Arben_Llapashtica.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q3721993"], {
    "src": "site_photos/q3721993-b47c93f2.webp",
    "summary": "Fa Hien Cave is a limestone rock shelter in Sri Lanka. Excavations beneath its floor uncovered human remains dating to the Late Pleistocene.",
    "alt": "Shadowed cave interior with a huge arched mouth showing trees and sky outside",
    "infoUrl": "https://en.wikipedia.org/wiki/Fa_Hien_Cave",
    "author": "Rapa123",
    "source": "https://commons.wikimedia.org/wiki/File:Batadombalena.JPG",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q123601626"], {
    "src": "site_photos/q123601626-ee9c3b6a.webp",
    "summary": "The Shah Allah Ditta caves are an ancient site in Islamabad's Margalla Hills, used for meditation by Buddhist monks, then Hindu and Muslim ascetics. They are believed to be roughly 2,400 years old.",
    "alt": "Dark cave interior with a rounded opening revealing green hills and distant mountains",
    "infoUrl": "https://en.wikipedia.org/wiki/Shah_Allah_Ditta_caves",
    "author": "Muhammad Bin Naveed",
    "source": "https://commons.wikimedia.org/wiki/File:Shah_Allah_Ditta_caves_8.JPG",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q4699728"], {
    "src": "site_photos/q4699728-01cfc8b8.webp",
    "summary": "Ajydaar-Üngkür is a karst cave in southern Kyrgyzstan. Its long, narrow passage winds through limestone and provides a roost for bats.",
    "alt": "Arched rock tunnel receding into darkness with shallow water on the floor",
    "infoUrl": "https://en.wikipedia.org/wiki/Ajydaar-%C3%9Cngk%C3%BCr",
    "author": "Oldnewleftist",
    "source": "https://commons.wikimedia.org/wiki/File:Ajyadar.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q6062972"], {
    "src": "site_photos/q6062972-382f1f09.webp",
    "summary": "Cueva de las Maravillas is a limestone cave in the southeast Dominican Republic, about 800 metres long and 25 metres underground. Its walls hold roughly 500 Taíno paintings and engravings.",
    "alt": "Warmly lit cave chamber with stalactites, stalagmite columns and reflective water in foreground",
    "infoUrl": "https://en.wikipedia.org/wiki/Cueva_de_las_Maravillas_National_Park",
    "author": "Danu Widjajanto",
    "source": "https://commons.wikimedia.org/wiki/File:Cuevas_de_las_Maravillas.jpg",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"
  }],
  [["wd:Q10856113"], {
    "src": "site_photos/q10856113-10e6ea23.webp",
    "summary": "Natural Bridge Caverns is a cave in the Texas Hill Country near San Antonio. Its name comes from a limestone slab spanning the entrance, left suspended when a sinkhole collapsed beneath it.",
    "alt": "A large ribbed, golden stalactite hangs from a dark cave ceiling, lit warmly against shadowy rock.",
    "infoUrl": "https://en.wikipedia.org/wiki/Natural_Bridge_Caverns",
    "author": "James Sumner",
    "source": "https://commons.wikimedia.org/wiki/File:Natural_Bridge_Cavern_The_Chandelier.jpg",
    "license": "CC BY 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/3.0"
  }],
  [["wd:Q6035585"], {
    "src": "site_photos/q6035585-bd46f62c.webp",
    "summary": "Inner Space Cavern, also called Laubach Cave, is a karst cave in Georgetown, Texas, formed by water passing through Edwards limestone. The Texas Highway Department discovered it in 1963.",
    "alt": "Stalactites hang above a rocky cave chamber, with stalagmites and boulders lit in warm orange against dark surroundings",
    "infoUrl": "https://en.wikipedia.org/wiki/Inner_Space_Cavern",
    "author": "Rvassar",
    "source": "https://commons.wikimedia.org/wiki/File:Innerspace_cavern0700.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
  [["wd:Q254117"], {
    "src": "site_photos/q254117-e23523ad.webp",
    "summary": "Eisriesenwelt, German for 'World of the Ice Giants', is a limestone and ice cave inside the Hochkogel mountain in the Tennengebirge, near Werfen, south of Salzburg.",
    "alt": "A glowing fringe of pale ice hangs over a smooth frozen floor in a dark chamber.",
    "infoUrl": "https://en.wikipedia.org/wiki/Eisriesenwelt",
    "author": "Zairon",
    "source": "https://commons.wikimedia.org/wiki/File:Werfen_Eisriesenwelt_4.jpg",
    "license": "CC BY-SA 3.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/3.0"
  }],
]) {
  for (const id of ids) window.TerraPhotoRecords[id] = photo;
}
