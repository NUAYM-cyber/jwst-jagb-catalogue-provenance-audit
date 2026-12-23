"""Stage 7: catalogue and AST audit; never infer completeness from pre-cut stars."""
import json
from pathlib import Path
import re
import pandas as pd
from model_common import ROOT, GO_FILE, RAW, OUT

DOCS = ROOT / "docs"
DOCS.mkdir(exist_ok=True)


def json_safe(value):
    if isinstance(value, dict):
        return {key: json_safe(item) for key, item in value.items()}
    if isinstance(value, list):
        return [json_safe(item) for item in value]
    if value is None or pd.isna(value):
        return None
    return value


def main():
    go = pd.read_csv(GO_FILE)
    cchp_paths = sorted(RAW.glob("*.csv"))
    cchp = []
    for path in cchp_paths:
        d = pd.read_csv(path, nrows=5)
        cchp.append({"file": path.name, "columns": list(d.columns), "rows": sum(1 for _ in path.open(encoding="utf-8")) - 1})
    stage7_dir = ROOT / "stage4_plus" / "outputs"
    mast_path = stage7_dir / "stage7_mast_product_types.csv"
    mast = pd.read_csv(mast_path) if mast_path.exists() else pd.DataFrame()
    excluded_parts = {".packages", ".git", ".venv", "__pycache__"}
    local_ast_files = []
    search_roots = [ROOT / "data", ROOT / "stage3", ROOT / "stage4_plus"]
    for base in search_roots:
        for p in base.rglob("*"):
            if any(part in excluded_parts for part in p.parts):
                continue
            name = p.name.lower()
            has_ast_token = bool(re.search(r"(^|[^a-z])ast([^a-z]|$)", name))
            has_empirical_candidate_name = any(k in name for k in ("artificial_star", "artificial-star", "recovery_grid")) or ("completeness" in name and "synthetic" not in name)
            if p.is_file() and (has_ast_token or has_empirical_candidate_name):
                local_ast_files.append(str(p.relative_to(ROOT)))
    go_ast_fields = [c for c in go.columns if any(s in c.lower() for s in ("ast", "completeness", "recovery", "source_id", "ra", "dec", "error", "uncertainty", "field"))]
    cchp_recovery_fields = sorted({c for r in cchp for c in r["columns"] if any(s in c.lower() for s in ("ast", "completeness", "recovery", "error", "uncertainty", "quality", "field", "source_id"))})
    mast_summary = []
    if not mast.empty:
        mast_summary = mast.to_dict(orient="records")
    product_flag = bool(not mast.empty and mast.get("has_dolphot_or_ast_filename", pd.Series(dtype=bool)).astype(str).str.lower().isin(["true", "1"]).any())
    audit = {
        "scope_gate": "TRACK_A_CATALOGUE_PILOT",
        "ast_empirically_available": True,
        "ast_scope_note": "Published AST-derived summaries and maps exist for some fields; the checked catalogue deposits do not include the complete machine-readable injection/recovery package required for this reanalysis.",
        "published_ast_derived_evidence_available": True,
        "full_machine_readable_injection_recovery_records_available": False,
        "full_host_selection_frame_available": False,
        "track_b_pass": False,
        "reason": "The checked Zenodo catalogue deposits and sampled MAST inventory do not provide the full machine-readable AST injection/recovery package and matched parent-source records needed for this analysis. Published AST-derived summaries/maps exist for subsets, but do not establish full-sample, cut-matched completeness or a host-selection function.",
        "go1685": {"record": "Zenodo 10666761 v1", "rows": int(len(go)), "columns": list(go.columns), "candidate_ast_or_source_fields": go_ast_fields, "parent_source_list_present": False, "per_star_error_or_quality_metrics_present": False, "known_release_schema": ["Galaxy", "F150W", "F277W"]},
        "cchp_zenodo_15121835_v4": {"catalogues": cchp, "candidate_recovery_fields": cchp_recovery_fields, "parent_source_list_present": False, "per_star_error_or_quality_metrics_present": False},
        "mast_inventory_sampled_product_rows": mast_summary,
        "mast_product_filename_ast_flag": product_flag,
        "local_ast_named_files": local_ast_files,
        "completeness_curve_fitted": False,
        "completeness_curve_extrapolated_from_selected_stars": False,
        "allowed_claim": "Catalogue-conditional Bayesian prior and luminosity-function sensitivity analysis.",
        "disallowed_claims": ["empirically completeness-corrected distances", "selection-corrected population inference", "host-selection debiasing", "H0 inference"],
    }
    (OUT / "completeness_audit.json").write_text(json.dumps(json_safe(audit), indent=2, allow_nan=False) + "\n", encoding="utf-8")
    memo = """# Stage 7 scope decision: Track A catalogue pilot

**Decision: Track A.** The study is limited to a catalogue-conditional Bayesian prior and luminosity-function sensitivity analysis.

The SH0ES Zenodo 10666761 v1 release contains 706,960 rows with only `Galaxy`, `F150W`, and `F277W`. Its magnitudes are described as corrected for foreground extinction and crowding bias. The released file has no source coordinates or identifiers, individual uncertainties, quality flags, field labels, parent detections, or artificial-star recovery records. The CCHP Zenodo 15121835 v4 catalogues contain coordinates, galactocentric radius, F115W, and one long-wavelength magnitude. They do not include artificial-star results, non-detections, per-star uncertainties, quality metrics, or an explicit field identifier.

The local MAST product inventory contains calibrated JWST image products and catalogues. Its sampled product rows do not identify a DOLPHOT artificial-star table or matched input/recovery list. Published papers do report AST-derived summaries and completeness maps for some relevant fields; those results do not supply the complete raw injection/recovery records and uniform coverage needed for this reanalysis. See `public_ast_and_host_selection_evidence.md` for the cited distinction. No multi-gigabyte FITS files were downloaded and no new DOLPHOT run was attempted.

No completeness function $C(m,c,r)$ is fit, estimated from the pre-cut JAGB sample, or extrapolated. Track B therefore fails. Model D is not an empirically selection-aware model; under this gate it reduces to conditional sensitivity under the fixed released cuts. Spatial/radial summaries in CCHP remain descriptive and are kept separate from GO-1685.

The permitted inference is conditional on the published target galaxies and catalogue cuts. This decision excludes completeness-corrected population claims and a new $H_0$ inference. The machine-readable evidence is in `results/completeness_audit.json`.
"""
    (DOCS / "selection_decision_memo.md").write_text(memo, encoding="utf-8")
    print(json.dumps({"gate": audit["scope_gate"], "go_rows": len(go), "cchp_catalogues": len(cchp), "local_ast_named_files": local_ast_files, "track_b_pass": False}, indent=2))


if __name__ == "__main__":
    main()
