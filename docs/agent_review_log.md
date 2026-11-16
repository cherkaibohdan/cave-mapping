# Terra implementation review · November 15, 2026

## Claude Code attempt

The authorized VPS had Claude Code 2.1.287. A sanitized implementation diff, synthetic fixture, and passing focused first-round output were sent to a private scratch directory. Claude returned `Failed to authenticate: OAuth session expired and could not be refreshed`. No Claude review was generated. The exact prompt, response JSON and test logs remain in local workspace `work/terra-handoff-20261115/` alongside the current-state notes. No raw evidence or ranch data entered the review upload.

## Direct review, repair, retest

| Finding | Reproduction | Repair and verification |
|---|---|---|
| Packaged startup fails | Running with just the old Docker COPY layout raised `ModuleNotFoundError: No module named 'catalog'`. | Added missing runtime module and new assets. Corrected layout served health, viewer and anonymous 401. GitHub CI now starts the Docker image. |
| Cancelled terrain search leaves an artifact | Deleting during elevation fetch returned 404 on later reads but left a private grid on disk. | Liveness check after fetch and atomic staging during final transaction. Both fetch-time and save-time deletion tests pass. |
| Coincident return metadata could imply extra corroboration | A synthetic duplicate shared its XYZ with a low sample and carried different source/pulse/acquisition tags. | Retain both sample records. Count one low position and conservatively use the first surviving metadata record for that position. Regression verifies original point display and no inflated support. |
| Input could describe a positive offset as low | Schema review identified disagreement between plot role and the below-reference support summary for such a point. | Reject that combination before writing the batch. Added a focused acceptance case. |
| Prior field lists could obscure reference provenance | Source materials show known pin insertion during delivered-list creation. | Require explicit stage on imported sites, display reference pins separately, and exclude them from field-list exports. Imports provide no evidence of independent inference. |

Final Windows verification passed 276 Python tests and 16 subtests, plus 14 Node tests and JavaScript syntax checks. Browser flow covered signup, public source/access, save, private note, opt-in Discover navigation, synthetic evidence, three charts, and a review that survived server restart. Live USGS terrain smoke completed with two results, no notices, and both result downloads returning 200. The feature's raw-LiDAR data path remains at the precomputed import stage.
