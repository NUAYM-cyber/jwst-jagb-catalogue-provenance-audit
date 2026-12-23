# Public AST and host-selection evidence

**Evidence review date:** 17 December 2026

## Public AST-derived results

The claim that no empirical AST evidence has been published would be too broad. The checked literature contains AST-derived findings for relevant but not uniformly complete subsets:

- Li et al. (2024) describe DOLPHOT artificial-star tests for GO-1685 JAGB fields, including a 10 × 10 spatial grid, three input magnitudes spaced by 1 mag, and 200 injected stars per grid cell and magnitude. Their published summary reports approximately 97% recovery for NGC 5584 at the faintest F150W test point in the JAGB region.
- Li et al. (2025) describe a later AST procedure across magnitude and color and publish interpolated completeness maps (their Figure 15) for the galaxies analyzed in that paper. They report 100–200 injected stars per 0.1-mag bin and sample F150W−F277W color in 0.1-mag steps. The sample includes GO-1685 NGC 5468 as well as observations from GO-2875; these programs must not be conflated.

These published results are genuine empirical summaries and may inform external checks or data requests. They are not being converted here into an unreported table or completeness surface. The checked papers and linked deposits do not supply all per-injection input/output rows, failed recoveries, applied-cut outcomes, cell denominators, and provenance needed to reproduce a uniform raw recovery package for every field in the analysis. A plotted or interpolated map and a mean recovery summary do not substitute for those records.

## Host-target selection evidence

Riess et al. (2024) state that GO-1685 targets were selected from the 37-galaxy SH0ES host sample, choosing galaxies richest in Cepheids and SNe Ia. STScI's public program record lists the program metadata and provides the proposal and public PDF. These sources establish the broad rationale and public target/program information.

The checked public records do not provide the complete 37-host candidate-level frame and contemporaneous targeting decision record needed to reconstruct the probability that a candidate host was selected. In particular, a fixed executed target list or a published broad rule is not a calibrated host-selection function. This project therefore conditions on the named targets.

## Consequence for this release

Keep the catalogue pilot on Track A. Do not infer `C(m,c,r)` from the released, already-selected JAGB stars; do not describe the analysis as host-selection corrected; and do not export an H₀ posterior from the prior/LF sensitivity analysis. The full planned selection-aware gate remains `NO_GO_TRACK_A` until the required AST and host-selection records, along with the other Stage 12 inputs, are independently validated.

## Sources

- Li, S. et al. (2024), “Reconnaissance with JWST of the J-region Asymptotic Giant Branch in Distance Ladder Galaxies,” *The Astrophysical Journal* 966, 20. [https://doi.org/10.3847/1538-4357/ad2f2b](https://doi.org/10.3847/1538-4357/ad2f2b)
- Li, S. et al. (2025), “JAGB 2.0: The JWST J-region Asymptotic Giant Branch Distance Scale,” *The Astrophysical Journal* 988, 97. [https://doi.org/10.3847/1538-4357/addd0c](https://doi.org/10.3847/1538-4357/addd0c)
- Riess, A. G. et al. (2024), “JWST Observations Reject Unrecognized Crowding of Cepheid Photometry,” *The Astrophysical Journal Letters* 962, L17. [https://doi.org/10.3847/2041-8213/ad1ddd](https://doi.org/10.3847/2041-8213/ad1ddd)
- STScI, [JWST GO-1685 program record](https://www.stsci.edu/jwst-program-info/program/?program=1685).
- Li & Riess, [GO-1685 JAGB catalogue, Zenodo 10666761](https://doi.org/10.5281/zenodo.10666761).
- Lee et al., [CCHP GO-1995 catalogue, Zenodo 15121835](https://doi.org/10.5281/zenodo.15121835).
