from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from adm1_lite.adm1 import simulate_adm1_lite


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    t = np.linspace(0, 60, 200)
    nom = simulate_adm1_lite(t, s_in_g_l=20.0, hrt_d=20.0)
    shock = simulate_adm1_lite(t, s_in_g_l=55.0, hrt_d=10.0)
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=180)
    axes[0].plot(t, nom["VFA"], lw=2, label="Nominal OLR (1.0 g/L·d)")
    axes[0].plot(t, shock["VFA"], lw=2, color="#dc2626", label="Shock OLR (5.5 g/L·d)")
    axes[0].set(xlabel="Time (days)", ylabel="VFA (g COD/L)", title="VFA Accumulation & Souring")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].plot(t, nom["CH4_L_Ld"], lw=2, label="Nominal CH₄")
    axes[1].plot(t, shock["CH4_L_Ld"], lw=2, color="#dc2626", label="Shock CH₄")
    axes[1].set(xlabel="Time (days)", ylabel="CH₄ Rate (L/L·d)", title="Biogas Methane Productivity")
    axes[1].legend(fontsize=8)
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    summary = {"project_id": "C-02", "data_origin": "deterministic_bioprocess_ode", "nom_final_VFA": float(nom["VFA"][-1]), "shock_final_VFA": float(shock["VFA"][-1]), "nom_final_CH4": float(nom["CH4_L_Ld"][-1]), "shock_final_CH4": float(shock["CH4_L_Ld"][-1])}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# C-02 Verification Report\n\n- **Nominal final VFA:** {summary['nom_final_VFA']:.2f} g/L (CH₄={summary['nom_final_CH4']:.2f} L/L·d)\n- **Shock final VFA:** {summary['shock_final_VFA']:.2f} g/L (CH₄={summary['shock_final_CH4']:.2f} L/L·d)\n", encoding="utf-8")


if __name__ == "__main__":
    main()
