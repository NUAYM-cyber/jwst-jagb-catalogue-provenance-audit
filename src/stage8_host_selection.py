"""Stage 8: fixed target-list and host-selection audit."""
from pathlib import Path
import pandas as pd
from model_common import ROOT, LI


def main():
    rows = []
    for g, (_, _, n) in LI.items():
        rows.append({"release": "SH0ES GO-1685", "galaxy": g, "role": "geometric anchor" if g == "NGC4258" else "SN Ia calibrator host", "targeting_context": "JWST GO-1685 targeted distance-ladder programme; host list conditioned upon", "selection_n": n, "analysis_status": "primary"})
    source = pd.read_csv(ROOT / "stage3" / "galaxy_audit.csv")
    cchp = source[source.release == "CCHP"]
    for _, r in cchp.iterrows():
        rows.append({"release": "CCHP GO-1995", "galaxy": r.galaxy, "role": r.role, "targeting_context": "JWST GO-1995 targeted CCHP distance-ladder programme; named list conditioned upon", "selection_n": int(r.selected_count), "analysis_status": "external catalogue check" if "excluded" in str(r.role) else "separate catalogue analysis"})
    out = pd.DataFrame(rows)
    (ROOT / "results").mkdir(exist_ok=True)
    out.to_csv(ROOT / "results" / "host_selection_summary.csv", index=False)
    doc = """# Fixed target list and selection flow

The primary SH0ES sample is the named five-galaxy GO-1685 list: NGC 4258 is the maser anchor, and NGC 1448, NGC 1559, NGC 5584, and NGC 5643 are Type Ia supernova calibrator hosts. They entered this catalogue through a targeted JWST programme designed for the distance ladder, not through a volume-limited draw of galaxies. The likelihood is conditional on this fixed list.

The independent CCHP GO-1995 release is kept separate because it uses F115W with F356W or F444W and a different reduction. NGC 4258 is its geometric anchor. Seven SN Ia hosts form the primary CCHP set; NGC 3972, NGC 4038, and NGC 4424 are discussed in the release but excluded from its primary calibration sample. The catalogue count checks in `stage3/STAGE3_DATA_AUDIT.md` are rounding-consistency checks, not exact replications.

The $D^2$ prior is included only as a volume-limited mathematical benchmark. It does not remove the selection of known SN Ia hosts or the targeted-program selection. No host-selection probability $S_{\rm host}(D)$ is identified in these catalogues. The flow table is `results/host_selection_summary.csv`.
"""
    (ROOT / "docs" / "selection_flow.md").write_text(doc, encoding="utf-8")
    print(out.groupby(["release", "analysis_status"], dropna=False).size().to_string())


if __name__ == "__main__":
    main()
