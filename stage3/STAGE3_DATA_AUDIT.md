# Stage 3 data audit: public JWST JAGB catalogues

**Completed:** 4 December 2026  
**Decision:** proceed to catalogue-conditional estimator and luminosity-function reconstruction; hold completeness-corrected and Hubble-constant claims pending further inputs.

## What Stage 3 tested

Stage 3 inventories the public SH0ES GO-1685 and CCHP JAGB catalogues, pins their releases, checks schemas and missing values, and compares reproducible selection counts with the source papers. It does not reproduce the full photometry pipelines, estimate an artificial-star completeness function, fit the planned Bayesian model, or infer (H_0).

## Sources and preserved files

| Release | Source record | Version and license | Audited data |
|---|---|---|---|
| SH0ES GO-1685 | [Zenodo 10666761](https://zenodo.org/records/10666761) | v1, CC BY 4.0 | `JAGB_Stars.csv`, 706,960 rows, three columns |
| CCHP | [Zenodo 15121835](https://zenodo.org/records/15121835) | v4, CC0 1.0 | 11 galaxy catalogues, 183,543 rows total, plus the released derivative script |

The source bytes are preserved in `data/JAGB_Stars.csv` and `stage3/raw/`. The manifest records archive MD5 and local SHA-256 checksums, file sizes, versions, links, and row counts. All 13 checked files match the archive MD5 values. The catalogue schemas and per-column missing-value counts are in `schema_report.csv`.

The SH0ES release provides `Galaxy`, `F150W`, and `F277W`; the Zenodo record says the magnitudes already include foreground-extinction and crowding-bias corrections. The CCHP files provide position, galactocentric radius, F115W, and one long-wavelength magnitude. NGC 4258 combines F356W and F444W pointings; each row has one of those long-wavelength measurements. The records and column descriptions are in the [SH0ES data release](https://zenodo.org/records/10666761) and [CCHP data release](https://zenodo.org/records/15121835).

## GO-1685 audit and pilot statistic

The GO-1685 file has no missing values. Applying the published strict color interval (1 < F150W-F277W < 1.5) and the per-galaxy F150W limits used for the Figure 5 baseline reproduces all five reported counts exactly. The sample definitions and observation context are described by [Li et al. (2024)](https://arxiv.org/html/2401.04777v2).

| Galaxy | Role | Raw rows | Reproduced Figure 5 rows | Published rows |
|---|---|---:|---:|---:|
| NGC 4258 | Maser anchor | 314,174 | 1,050 | 1,050 |
| NGC 1448 | SN Ia host | 51,034 | 816 | 816 |
| NGC 1559 | SN Ia host | 143,971 | 5,127 | 5,127 |
| NGC 5584 | SN Ia host | 89,704 | 3,154 | 3,154 |
| NGC 5643 | SN Ia host | 108,077 | 1,303 | 1,303 |

As a catalogue-conditional pilot, the same selected rows were summarized by their mean and median. For host (h), the reported contrast is

\[
\delta_h = (\bar m_h-\bar m_{4258})-(\tilde m_h-\tilde m_{4258}),
\]

where the first term is the host-to-anchor modulus contrast under mean magnitudes and the second is the corresponding median-based contrast. The four-host average is **−0.0550 mag**. The host values are NGC 1448 **−0.0680**, NGC 1559 **−0.0455**, NGC 5584 **−0.0620**, and NGC 5643 **−0.0445 mag**. A 6,000-resample shared-anchor percentile bootstrap gives **[−0.0780, −0.0282] mag** for the four-host average (random seed 30685; see `audit_results.json`).

This number measures how two summaries of these released, already-selected and corrected magnitudes differ. The bootstrap resamples catalogue rows and does not account for spatial dependence, calibration and anchor uncertainty, the stellar measurement process, completeness, or uncertainty in the host list. It is not a corrected distance bias, a posterior comparison of distance priors, or evidence for a change in (H_0).

## CCHP catalogue audit

The CCHP selection audit follows the paper's filter-specific color intervals, printed radial cuts, and each galaxy's published JAGB mode; it counts stars within 0.75 mag of that mode. The reported published counts appear in Table 4 of [Lee et al. (2025)](https://arxiv.org/html/2408.03474v3). The table below compares those counts with rows selected from the released catalogue. The final two columns give a per-galaxy range obtained by varying the printed radial cut by 0.05 kpc and the printed mode by 0.005 mag, the half-units of their displayed precision. These are **rounding sensitivity ranges, not statistical intervals**.

| Galaxy | Role in source paper | Selected rows | Published rows | Difference | Range from printed precision |
|---|---|---:|---:|---:|---:|
| M101 | SN Ia host | 1,284 | 1,279 | +5 | 1,257–1,313 |
| NGC 1365 | SN Ia host | 1,222 | 1,242 | −20 | 1,202–1,252 |
| NGC 2442 | SN Ia host | 928 | 931 | −3 | 926–932 |
| NGC 3972 | Discussed, not in primary calibration sample | 828 | 829 | −1 | 814–846 |
| NGC 4038 | Discussed, not in primary calibration sample | 432 | 435 | −3 | 427–441 |
| NGC 4258 | Maser anchor | 2,900 | 2,872 | +28 | 2,867–2,932 |
| NGC 4424 | Discussed, not in primary calibration sample | 382 | 381 | +1 | 374–385 |
| NGC 4536 | SN Ia host | 2,828 | 2,824 | +4 | 2,808–2,848 |
| NGC 4639 | SN Ia host | 1,276 | 1,292 | −16 | 1,241–1,312 |
| NGC 5643 | SN Ia host | 1,097 | 1,098 | −1 | 1,093–1,104 |
| NGC 7250 | SN Ia host | 855 | 848 | +7 | 840–861 |

All eleven catalogue counts fall within their corresponding displayed-precision ranges, but none is an exact count match at the tabulated cut values. The result is therefore a bounded consistency check, not an exact reproduction of the CCHP photometry or luminosity-function pipeline. Spiral-arm masks are used in the paper's radial-convergence analysis; they are recorded separately and are not applied to these final luminosity-function counts. The audit also confirms zero repeated coordinate pairs within the released CCHP catalogues. The overlap between the two releases is only NGC 4258 and NGC 5643; their filters and reductions differ, so the catalogues remain separate analyses.

## What the catalogues do not identify

- The GO-1685 release has no positions, source identifiers, field labels, per-star photometric uncertainties, quality metrics, or injection-and-recovery records. Repeated rounded photometry cannot be resolved into repeated sources without identifiers or positions.
- The CCHP release has coordinates and radius, but no per-star uncertainty columns, released quality-cut metrics, explicit field identifier, or artificial-star recovery table. Its released rows do not allow independent reapplication of every DOLPHOT quality cut.
- Neither Zenodo catalogue release supplies the parent detections and matched artificial-star results needed to estimate the probability that a star of given magnitude, color, and position enters the final catalogue. Public imaging can be queried through the [MAST portal](https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html), but availability of images alone does not establish that a reproducible reduction and validated recovery grid are feasible.
- The target list is a set of named galaxies selected for JWST and supernova-distance work. Its inclusion probability is not established by these star catalogues. A (D^2) population prior is not justified for this target list without a documented population and host-selection model.

## Stage 3 decision and next work

**GO:** proceed to the next catalogue track: reconstruct the published SH0ES luminosity-function summaries, define uncertainty-aware descriptive comparisons, and keep CCHP separate as an external catalogue check. Treat the current mean-versus-median result as a pilot statistic only.

**HOLD:** do not describe the analysis as selection-corrected or claim a measured stellar-completeness effect until field-matched artificial-star recovery is available or rebuilt and validated. Keep galaxy-target selection conditional unless its selection process can be supported independently.

**NO-GO at this stage:** no Hubble-constant estimate. The present audit does not include a calibrated SN Ia likelihood, Hubble-flow sample, covariance, or matching survey-selection corrections.

The next data gate is to query MAST for the exact GO-1685 and GO-1995 products, record product identifiers and calibration versions, and run a one-field feasibility trial before committing to full artificial-star tests. If that gate fails, the paper should retain a catalogue-conditional title, objective, and conclusions.

## Reproducibility files

- `audit.py` — checks schemas, archive hashes, selection counts, rounding ranges, and the GO-1685 pilot statistic.
- `fetch_cchp.py` — download metadata for the pinned CCHP release.
- `dataset_manifest.csv` — 13 checked source assets with archive and local checksums.
- `schema_report.csv` — field types, row counts, missingness, and observed ranges.
- `galaxy_audit.csv` — per-galaxy catalogue counts, cuts, and checks.
- `cchp_filter_coverage.csv` — filter availability and color-cut coverage.
- `audit_results.json` — pilot summary, bootstrap settings, release totals, and software versions.

## Working abstract and objective

The opening manuscript now uses a draft abstract that reports the GO-1685 result as catalogue-conditional, states the CCHP rounding check accurately, and leaves the completeness model and prior comparison as pending work. Its research objective is:

> Our objective is to test how estimator choice, field variation, measurement errors, and stellar recovery affect NGC 4258-anchored JAGB distances; prior comparisons will condition on the named hosts.

The abstract and objective remain provisional until the uncertainty and artificial-star data gate is resolved. They do not report a selection-aware posterior or an (H_0) result.
