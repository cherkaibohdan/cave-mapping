# December 1 public map duplicate audit

The class map has 262,221 catalog records. The audit found 85 groups (171 records) with matching coordinates, broad type and case-insensitive name, including blank names. Six groups contain different feature subtypes. The 4,781 reviewed search circles have zero repeated combinations of name, kind, center and radius. A circle and a catalog record can describe the same cave.

## Why three markers can say “Adit”

Terra uses the feature type as its display name when a source supplies no name. That accounts for 66,229 adit records. Another 10 have “Adit” in the name field. Among the 10 are three OpenStreetMap nodes whose original tags name them Adit or adit. Their points lie approximately 169–719 metres apart. The source establishes three mapped positions. Whether the openings join underground is unknown. The three entries reported by the user could also be elsewhere. [First node](https://www.openstreetmap.org/node/2746071305) · [Second node](https://www.openstreetmap.org/node/2746071310) · [Third node](https://www.openstreetmap.org/node/2746071315)

Among unnamed adits, 27 pairs have identical positions; 826 additional pairs from different sources lie within ten metres. The source-ID queue includes the coincident records. Proximity can flag a repeated survey observation or separate entrances close together.

## What the source records show

* Five pairs of USGS adit symbols match on coordinates, map sheet, scale and feature subtype across two publication years. Buckner (1965/1990) has one pair, Old Baldy Mountain (1989/1997) has two, and Ash Mountain (1987/2000) has two. For a count of distinct mapped positions these ten historical records represent five positions. Both map editions are useful evidence. [USGS historical mine features](https://www.usgs.gov/centers/gggsc/science/usmin-mineral-deposit-database)
* Two Wikidata adit entries share the same coordinates but their source records cite different Finnish Heritage Agency registry identifiers, 602-2612/1 and 602-2605/1. Their identity needs separate review before treating them as one opening. [First record](https://www.wikidata.org/wiki/Q112089589) · [Second record](https://www.wikidata.org/wiki/Q112090591)

The accompanying JSON lists the exact-match source IDs and proximity counts. The audit leaves all markers, access notes, and source histories intact. Spelling variants, estimated coordinates and separate entrances to a common cave can escape this check. The number of unique caves or mines remains unknown.
