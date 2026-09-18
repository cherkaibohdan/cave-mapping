# Plan for Prof. Schatten (DRAFT v2, 2026-09-18, not sent)

One page. Brackets still need Ian's data or interview evidence. Numbers trace to research/.

## 1. Who we sell to first, and what they use now
First users are cave surveyors and preserve managers in Ian's network who already collect LiDAR scans
([devices from Ian's inventory]) and draft maps in Therion, Compass, or Walls plus Illustrator. Today the
scan and the map are separate workflows: scans become 3D models in CloudCompare or a vendor viewer, and
the map is still drafted by hand from sketches and DistoX shots. Cartographers say scans are "a model,
not a map" because they lack a centerline and stations. Drafting takes as long as the underground time,
and maps lag data by years.

First paying customers are institutions that already hold scans but have no maps from them: federal cave
units (Carlsbad, Wind Cave, Blanchard Springs have been scanned; only one paid map contract is public) and
karst geotechnical consultants, who bill $5-20k per void investigation using borings and geophysics.
Individual cavers get the tool free; they are our test bed and distribution.

## 2. The specific work we take off their hands
From a point cloud, registered to their existing survey stations, we generate: the centerline with
stations, plan-view wall outlines, cross-sections at every station, dimensions and areas, and an editable
draft map in their native format (Survex now; Therion, Compass, Walls next). The surveyor keeps the
judgment work: symbols, floor detail the scanner cannot see, naming. We replace the tracing and
digitizing step, which the community measures at 180-200 hours per 5-10 km of cave.

Our prototype already does this end to end in about a minute on a real 300 m lava tube from a public
dataset, with the centerline within 1 m of the published reference.

## 3. How we check accuracy and measure time saved
- Ground truth: Ian's [N] caves with both a scan and a manual survey, plus KarstConduitCatalogue, a
  public benchmark of 16 karst caves with reference centerlines and DistoX tie points.
- Accuracy: centerline distance to the survey centerline (mean, 95th percentile), leg-length error
  station to station, and left-right-up-down dimensions at stations versus the survey. Reported in the
  BCRA grade language surveyors trust. Proposed thresholds: centerline within 0.5 m mean, leg lengths
  within 3%, dimensions within 15%, [to be confirmed in interviews].
- Time: two or three surveyors time their current drafting on one passage, then the same passage starting
  from our draft. We log every correction they make. Nobody has published this number; it becomes our
  headline proof point.

## 4. Pricing and semester testers
Pricing hypothesis: free for individual cavers; $1,000-5,000 per cave project for institutions, since
buyers pay 3-10x more for modeled deliverables than raw clouds and professional scan software runs
$500-7,200 per seat per year. [Adjust with interview quotes.]

Semester testers: [names from Ian's list], each with a scan and survey pair. Success this semester: three
testers say the draft saved them time and would pay, plus one karst consultant conversation that confirms
or kills the adjacency.

Hardware: parked, and the research confirms it. Cave-capable scanners now run from free (phone) to under
1,000 euros (DIY) to $60k (handheld). Every tier produces the same formats. The gap is software.

The honest market picture: cave-only revenue is small, roughly $1-2M/yr in the US. Caves are the proving
ground. The same engine serves karst geotech, abandoned mine hazard mapping, and junior miners, where
comparable underground scan software sells for tens of thousands per year. We plan to fund the first 18
months through NSF SBIR (Phase I to $305k, deadlines Nov 4 2026 and Mar 4 2027) with Virginia matching.
