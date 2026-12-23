# Data sources and use

This directory contains selected-star photometry from two separate public releases. Their filters, reductions, and scientific teams differ; keep them separate unless a documented transformation and offset model is implemented.

## GO-1685 / SH0ES

- **Source:** Li & Riess, Zenodo record [10.5281/zenodo.10666761](https://doi.org/10.5281/zenodo.10666761), version v1.
- **File:** `JAGB_Stars.csv`, 706,960 rows; columns `Galaxy`, `F150W`, and `F277W`.
- **Source-record license:** Creative Commons Attribution 4.0 International (CC BY 4.0).
- **Description:** the record states the magnitudes are corrected for foreground extinction and crowding bias. The file is a selected-star catalogue; it does not contain source coordinates or IDs, parent detections, per-star uncertainties/quality fields, or raw artificial-star input and recovery rows.
- **Reuse:** retain source attribution and the license link, identify changes if the catalogue is adapted, and cite the associated paper and data record.

## GO-1995 / CCHP

- **Source:** Lee et al., Zenodo record [10.5281/zenodo.15121835](https://doi.org/10.5281/zenodo.15121835), version v4.
- **Files:** 11 galaxy CSV catalogues and the upstream derivative script `jagb_der.py` in `stage3/raw/`; the CSVs contain coordinates, galactocentric radius, F115W, and a long-wavelength F356W or F444W magnitude, depending on the source file.
- **Source-record license:** CC0 1.0 Universal.
- **Description:** these are published selected-star photometry products. They are not DOLPHOT artificial-star recovery products, and they do not provide the full injection/recovery record needed to reconstruct completeness.
- **Reuse:** cite the CCHP data record and associated publication even though CC0 does not require attribution.

## Integrity and reproduction

`stage3/dataset_manifest.csv` records the source record/version, file size, source MD5, observed MD5, and local SHA-256 for each catalogue file. `INPUT_SHA256.txt` lists SHA-256 hashes for the GO-1685 file and the 11 CCHP CSVs. From the repository root, verify a file with:

```powershell
Get-FileHash .\data\JAGB_Stars.csv -Algorithm SHA256
```

Compare the value with `data/INPUT_SHA256.txt`. The catalogues are reproduced as released; no source photometry or cuts have been altered in these files. No raw JWST FITS images, DOLPHOT AST injection records, non-recoveries, or host-target selection frame are included.
