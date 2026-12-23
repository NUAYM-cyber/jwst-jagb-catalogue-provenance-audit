# JWST JAGB Catalogue Provenance and Selection Audit

**Release:** 0.1.0 (18 December 2026)
**Scientific scope:** Track A catalogue-conditional audit. This repository does not report an H₀ posterior or a new H₀ measurement.

> **Start here if you are new to this project.** This is repository 1 of 3 in a staged JWST JAGB series: (1) catalogue provenance and selection audit — this repo; (2) [bounded prior sensitivity](https://github.com/NUAYM-cyber/jwst-jagb-prior-sensitivity); (3) [anchor validation and H₀ gate](https://github.com/NUAYM-cyber/jwst-jagb-anchor-validation). Each repository is self-contained. If you want to continue the research, read [`NEXT_STEPS.md`](NEXT_STEPS.md) after this README.

## Purpose

This release documents the provenance and limitations of two public JWST JAGB photometry releases and audits the named host samples used in the Stage 7–8 catalogue pilot. Its results are conditional on the released catalogues, the published selection cuts, and the fixed named target lists. It does not reproduce the original DOLPHOT reductions or establish population-level selection corrections.

## Main finding

The GO-1685 and GO-1995 Zenodo catalogue files included here do not contain the complete machine-readable DOLPHOT artificial-star injection/recovery package needed to independently estimate a field- and cut-matched completeness surface. Published papers do report real AST-derived summaries and completeness maps for some fields; those results are recorded separately in [`docs/public_ast_and_host_selection_evidence.md`](docs/public_ast_and_host_selection_evidence.md). They do not provide the complete raw injection and non-recovery records, uniform full-sample coverage, and host-candidate selection frame required by the proposed selection-aware analysis. No completeness curve is inferred from the selected JAGB stars.

The audited GO-1685 JAGB subset is a fixed named set: NGC 4258 (maser anchor) and NGC 1448, NGC 1559, NGC 5584, and NGC 5643 (SN Ia calibrator hosts). The independent CCHP GO-1995 release is kept separate. The public literature describes GO-1685 target selection from the 37-galaxy SH0ES host sample, favoring hosts rich in Cepheids and SNe Ia, but the complete candidate-level decision frame and per-host selection records were not found in the checked public materials. The inference is therefore conditional on the named targets, not corrected for host-selection probability.

**Gate:** `TRACK_A_CATALOGUE_PILOT`; the full selection-aware gate remains `NO_GO_TRACK_A`. The D² prior is only a volume-limited mathematical benchmark and does not debias a targeted SN-host sample. No H₀ inference is included.

## Contents

- `data/`: the released GO-1685 selected-star CSV and the 11 CCHP v4 galaxy CSVs, with separate provenance and reuse terms.
- `stage3/`: source-data manifest, schema/count audits, and archived CCHP catalogue inputs used by the earlier audit.
- `stage4_plus/outputs/stage7_mast_product_types.csv`: the sampled MAST product inventory used in the local filename audit; it is not a complete MAST archive inventory.
- `src/`: Stage 7 catalogue/AST availability audit, Stage 8 fixed-target-list audit, and their shared model utilities.
- `results/`: machine-readable audit results and the host summary table.
- `docs/`: scope decision, host-selection flow, and the distinction between published AST summaries and raw files available for independent reanalysis.
- `environment/` and `requirements.txt`: the recorded software environment for the audit scripts.
- [`NEXT_STEPS.md`](NEXT_STEPS.md): what is missing, in what order to obtain it, and how to continue the research.

Temporary smoke logs, Python bytecode, raw JWST FITS products, and NetCDF posterior traces are not part of this release.

## Data use and attribution

Both source catalogues are redistributed under the terms stated by their source records. The GO-1685 file is CC BY 4.0; cite the source and retain attribution when sharing it or adaptations. The CCHP Zenodo v4 record is CC0 1.0. The separate source citations, versions, field descriptions, and checksum instructions are in [`data/README.md`](data/README.md), [`stage3/dataset_manifest.csv`](stage3/dataset_manifest.csv), and [`data/INPUT_SHA256.txt`](data/INPUT_SHA256.txt).

These are selected-star photometry products, not parent detections or artificial-star injection records. Do not interpret their contents as a completeness table. Do not merge GO-1685 and GO-1995 photometry without explicitly modeling their different filters, reductions, and field/team offsets.

## Reproduce the catalogue audits

The recorded environment is Python 3.15.0; package versions are listed in `environment/software_versions.json` and pinned in `requirements.txt`. Reproduction on another platform may require compatible package versions. From the repository root:

```powershell
python -m pip install -r requirements.txt
python src/stage7_completeness_audit.py
python src/stage8_host_selection.py
```

The scripts read the included catalogues and audit inputs, then write `results/completeness_audit.json`, `results/host_selection_summary.csv`, and the corresponding selection memo. They do not fit an H₀ model, run a DOLPHOT artificial-star campaign, or create a completeness curve. Check the source and local SHA-256 values before comparing a rerun; do not treat successful script execution as scientific validation. Note that the Stage 7 script rewrites `docs/selection_decision_memo.md`; check `git diff` after a rerun and keep any changes deliberate.

## Citation and rights

Cite this repository using [`CITATION.cff`](CITATION.cff), and cite the underlying data releases and papers independently. The repository's analysis code has no selected open-source license; see [`LICENSE_STATUS.md`](LICENSE_STATUS.md). A public GitHub repository does not itself grant permission to reuse unlicensed code.

## Sources

- Li & Riess (2024), GO-1685 JAGB data, Zenodo record [10.5281/zenodo.10666761](https://doi.org/10.5281/zenodo.10666761).
- Lee et al. (2025), CCHP GO-1995 JAGB data, Zenodo record [10.5281/zenodo.15121835](https://doi.org/10.5281/zenodo.15121835).
- Li et al. (2024), *The Astrophysical Journal*, [10.3847/1538-4357/ad2f2b](https://doi.org/10.3847/1538-4357/ad2f2b).
- Li et al. (2025), *The Astrophysical Journal*, [10.3847/1538-4357/addd0c](https://doi.org/10.3847/1538-4357/addd0c).
- Riess et al. (2024), *The Astrophysical Journal Letters*, [10.3847/2041-8213/ad1ddd](https://doi.org/10.3847/2041-8213/ad1ddd).

This repository is an independent audit and is not endorsed by or affiliated with the source teams, NASA, STScI, SH0ES, or CCHP.
