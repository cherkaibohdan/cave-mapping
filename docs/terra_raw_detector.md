# Raw LiDAR scan for Terra

The offline scanner looks for individual airborne returns below their surrounding ground. Use a local LAS or LAZ point cloud with classified ground and original non-ground returns. A hillshade or elevation raster lacks the individual returns this method uses. The current scanner treats the point cloud's native sample spacing as the evidence limit.

## Run it

Install the public app's normal Python dependencies, then add the optional point readers to the environment used for this command.

```sh
python -m pip install "laspy[lazrs]>=2.5,<3" "pyproj>=3.6,<4"
python scripts/terra_raw_returns.py fixture --output private-fixture.json --report private-fixture-run.json
```

For real data, choose the area in Discover and download the WGS84 rectangle. Supply the raw files that cover that rectangle. Get the vertical unit and datum from their metadata. Keep the output and report in a private folder outside the repository.

```sh
python scripts/terra_raw_returns.py scan --input tile.laz --bounds-file terra-raw-scan-area.json --dataset "Dataset name" --vertical-unit m --vertical-datum NAVD88 --output /private/evidence.json --report /private/run.json
```

Use `--bounds WEST SOUTH EAST NORTH` in WGS84 as an alternative to `--bounds-file`. Add `--source-crs EPSG:26914`, or the verified projected EPSG for the input, only if absent from the LAS header. When the input has an embedded vertical CRS, the program checks the unit against it. Import the evidence JSON in Discover's private **Review raw-return evidence** screen. A run with zero sites prints its counts and can write the diagnostic report. It leaves the evidence file absent because Terra imports batches with at least one site.

The scan accepts up to four inputs, 2 GB and 30 million file records in total, a projected rectangle at most 1.5 km across, and up to 350,000 points after cropping with an 8 m ground-support margin. Dense areas can exceed the fitting cap sooner. Start with a small region. The command runs offline and records input hashes, settings, bounds, rejected point counts and emitted sites. It never starts raw processing on the Terra web server.

## How to read a suggestion

- Fit a sloping plane to nearby class-2 ground in a 2.5–8 m ring. Require ground on multiple sides and reject weak fits, steep slopes, and rough ground. The candidate returns never participate in the fit. These checks deliberately give up on some ambiguous cliff, ravine, sparse and border cases.
- Consider original classes 0, 1 and 7 below that reference. Deduplicate coincident positions before review. Preserve class 7 as a possible signal with noise risk. The default depth threshold is 0.8 m, adjusted for local roughness. The default maximum offset is 30 m, which excludes extreme ghosts and can also omit genuine deep returns.
- Suggest A for a small cluster of horizontally distinct points. Suggest B for an isolated return or effectively one horizontal position. The source ranking is based on reference-relative depth, fit roughness and spatial support. Dozens of duplicate samples at one position do not buy a higher category. Original LAS point-source numbers can appear in the viewer. Their relationship to independent pulses or flight passes is unverified.
- The plan and sections show supplied samples and offsets below the fitted ground. Point depth measures an offset from that surface. Keep or discard leads after examination and record any field observation separately.

This is an independently implemented baseline and gives priority to inspectable evidence. It has no training set, field validation, measured discovery accuracy or proven gain over DEM-only search. The fixture covers a slope, a two-return cluster, a single return, a coincident duplicate, and an extreme false return. The same detector was verified through generated binary LAS and LAZ inputs. For evaluation, prepare separately labeled sites and non-sites, preserve naturally difficult terrain and multiple acquisitions, and reserve whole regions for evaluation before selecting thresholds. Compare at the same number of leads sent for review.

The November 16 USGS lookup found an 11,078,917-byte public-domain Kentucky 3DEP tile. Its listed download returned HTTP 429. The official catalog listed no alternate LAZ download, so this tile has no scanner result or runtime. [USGS dataset access and license](https://data.usgs.gov/datacatalog/data/USGS%3Ab7e353d2-325f-4fc6-8d95-01254705638a) · [Tile metadata](https://www.sciencebase.gov/catalog/item/66c01d8cd34e0338828403af)

A second November 16 check completed on two public-domain USGS Southeast Maryland LAZ chunks. From 89,545 source points, the ~75 × 75 m crop and halo retained 59,800 points. None of the 1,942 examined non-ground returns met the 0.8 m minimum offset, so the 6.53-second run produced a diagnostic report with zero sites. The chunks were partial-depth EPT samples with project-supplied vertical datum. There were no field labels or independently verified targets in this sample. [NOAA catalog and data link](https://www.fisheries.noaa.gov/inport/item/67614) · [USGS collection and license](https://registry.opendata.aws/usgs-lidar/)

[LAS reading and chunking](https://laspy.readthedocs.io/en/latest/basic.html) · [USGS LiDAR classes](https://www.usgs.gov/ngp-standards-and-specifications/lidar-base-specification-tables)
