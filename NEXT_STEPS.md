# Continuing this research: next steps

This note is for a researcher who wants to take the JWST JAGB catalogue work further. It states what is established, what is missing, and the order in which to tackle the missing pieces. Read the `README.md` first for scope and data-use terms.

## Where this repository leaves off

- Two public catalogues are audited: the SH0ES GO-1685 selected-star file (Zenodo 10666761, CC BY 4.0) and the CCHP GO-1995 files (Zenodo 15121835 v4, CC0 1.0). They are kept separate throughout.
- The checked deposits do **not** contain the complete machine-readable DOLPHOT artificial-star (AST) injection/recovery package, the parent detection lists, per-star uncertainties or quality flags, field identifiers (GO-1685), or the candidate-level host-selection frame.
- Published AST summaries and completeness maps do exist for some fields (see `docs/public_ast_and_host_selection_evidence.md`). They are real empirical results, but they are not the raw per-injection records needed to rebuild a uniform, cut-matched completeness surface for this sample.
- Gate status: `TRACK_A_CATALOGUE_PILOT`. The full selection-aware gate remains `NO_GO_TRACK_A`. No completeness curve is fitted here, and no H0 posterior is produced.

## What would unblock the next stage (in order)

1. **Obtain raw AST records.** Request or locate, per field: injected star list (magnitude, colour, position), recovered list with measured magnitudes, non-recoveries, and the exact cuts applied. Published summaries (e.g. Li et al. 2024, 2025) are the starting point for identifying which team/product holds these files. Without these records, do not estimate completeness from the already-selected JAGB stars.
2. **Rebuild the parent samples.** A completeness function needs the parent detections before JAGB selection, not only the selected stars. Ask for the full DOLPHOT output tables for the five GO-1685 galaxies (NGC 4258, NGC 1448, NGC 1559, NGC 5584, NGC 5643).
3. **Recover field identifiers.** The GO-1685 CSV has only a galaxy label. Field/pointing IDs are needed for field-level completeness and for leave-one-field-out checks.
4. **Reconstruct the host-selection frame.** The GO-1685 targets were chosen from the 37-galaxy SH0ES host sample favouring Cepheid- and SN-rich hosts (Riess et al. 2024). A selection function `S_host` requires the candidate list with eligibility and inclusion decisions, not only the executed target list.
5. **Only then** fit a completeness surface `C(m, colour, position)`, propagate it into the likelihood, and revisit the gate. Keep GO-1685 and CCHP photometry separate unless you explicitly model their filter/zeropoint offsets.

## Practical guidance

- Verify any catalogue you obtain against `data/INPUT_SHA256.txt` and `stage3/dataset_manifest.csv` before use; never silently swap in a newer Zenodo version.
- Reproduce the current audit with `python src/stage7_completeness_audit.py` and `python src/stage8_host_selection.py` from the repository root (see `README.md`). A successful run is a bookkeeping check, not scientific validation.
- Treat every number in this repository as catalogue-conditional on the fixed named target list. Do not describe results as completeness-corrected, selection-corrected, or as an H0 measurement.
- If you obtain the missing AST or selection records, document their source, version, licence, and checksum in `data/README.md` terms, and update the gate explicitly rather than overwriting these audit files.
