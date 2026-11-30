"""Synthesis runner for v2.9.0:
Generates results/v290_full_spectrum_and_quantum_summary.json and paper/fig2_v290_synthesis_matrix.png containing:
  1) All 6 Machine-Verified Deductive Theorems (SymPy + Exhaustive F_p + Microsoft Z3 SMT),
  2) All 18 Observational & Experimental Pillars (with redshift-resolved CMB lensing & BH superradiance curves),
  3) Comparative Integration of Six Prior Theoretical Programs,
  4) Five Foundational Quantum Toy-Model & Field-Theoretic Consistency Checks,
  5) Deterministic emcee Bayesian MCMC Posteriors & AIC/BIC Confrontation.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from zero_eq_theta import __version__
from zero_eq_theta.audit.full_spectrum_matrix import (
    IAU_GM_SUN_OVER_C2_KM,
    SECONDS_PER_YEAR,
    evaluate_full_18_pillar_observational_matrix,
    evaluate_rescued_related_hypotheses,
)
from zero_eq_theta.core.deductive_theorems import run_all_deductive_theorem_proofs
from zero_eq_theta.core.units import HBAR_C_EV_M, HBAR_EV_S, MU_7_EV
from zero_eq_theta.macro.cosmo_model_v import (
    ModelVParams,
    deductive_xi0_anchors,
    solve_model_v_background,
)
from zero_eq_theta.macro.pilot_mcmc import run_pilot_bayesian_mcmc
from zero_eq_theta.micro.quantum_grand_challenges import (
    run_all_quantum_grand_challenges,
)


def _build_superradiance_mass_scan() -> dict[str, list[float]]:
    m_vac_ev = math.sqrt(2.0) * MU_7_EV
    lambda_bar_km = (HBAR_C_EV_M / m_vac_ev) * 1.0e-3
    omega_s = m_vac_ev / HBAR_EV_S
    masses = np.logspace(0.7, 3.3, 60)  # 5 M_sun to 2,000 M_sun
    tau_yr_list: list[float] = []
    alpha_list: list[float] = []
    a_star = 0.95
    alpha_crit = 0.5 * a_star / (1.0 + math.sqrt(1.0 - a_star ** 2))
    for m in masses:
        al = float(m * IAU_GM_SUN_OVER_C2_KM / lambda_bar_km)
        alpha_list.append(al)
        if al >= alpha_crit:
            tau_yr_list.append(1.0e20)
        else:
            gam = (1.0 / 24.0) * a_star * (al ** 9) * omega_s * (1.0 - al / alpha_crit)
            tau_yr_list.append(float(1.0 / max(gam * SECONDS_PER_YEAR, 1.0e-30)))
    return {
        "bh_mass_msun": [float(v) for v in masses],
        "alpha_sr": alpha_list,
        "instability_tau_yr": tau_yr_list,
    }


def _build_redshift_condensation_curve() -> dict[str, list[float]]:
    xi_ded = deductive_xi0_anchors()["uv_ir_horizon_duality_1_minus_ns"]
    p = ModelVParams(xi0=xi_ded, omega_m0=0.316534, omega_b0=0.022260 / (0.684035 ** 2), h=0.684035)
    bg = solve_model_v_background(p, z_max=10.0, n_future=None, compute_pole=False)
    z_grid = np.linspace(0.0, 5.0, 51)
    oth0 = bg.at_z(0.0)["omega_theta"]
    rel_cond = [float((bg.at_z(float(z))["omega_theta"] / oth0) ** 2) for z in z_grid]
    return {
        "z_grid": [round(float(z), 2) for z in z_grid],
        "relative_condensation_activity": rel_cond,
    }


def build_v290_summary() -> dict[str, Any]:
    theorems = run_all_deductive_theorem_proofs()
    matrix_18 = evaluate_full_18_pillar_observational_matrix()
    rescued_6 = evaluate_rescued_related_hypotheses()
    quantum_5 = run_all_quantum_grand_challenges()
    mcmc = run_pilot_bayesian_mcmc(n_walkers=12, n_steps=90, burn_in=30)

    return {
        "version": __version__,
        "deductive_theorems_6": theorems,
        "observational_matrix_18_pillars": matrix_18,
        "rescued_blocked_hypotheses_6": rescued_6,
        "quantum_grand_challenges_5": quantum_5,
        "pilot_bayesian_mcmc": mcmc,
        "plot_curves": {
            "redshift_condensation": _build_redshift_condensation_curve(),
            "superradiance_scan": _build_superradiance_mass_scan(),
        },
        "open_research_boundaries": [
            "Full raw-clik Planck PR4 + ACT DR6 + DESI DR2 Boltzmann perturbation likelihood MCMC",
            "Large-N open-system superconducting qutrit non-Markovian trajectory tomography",
            "Continuum Euclidean functional-determinant derivation of the discrete |SL_2(F_2)| = 6 factor",
            "Complete 3x3 CKM & PMNS off-diagonal mixing angles and Jarlskog CP invariant from finite-field modular forms",
        ],
    }


def render_fig2_synthesis_en(summary: dict[str, Any], out_png: Path) -> None:
    plt.rcParams["font.family"] = "DejaVu Sans"
    plt.rcParams["axes.unicode_minus"] = False

    qgc = summary["quantum_grand_challenges_5"]
    c2 = qgc["challenge2_unitary_bh_page_curve"]
    c4 = qgc["challenge4_collapse_free_quantum_darwinism"]
    rc = summary["plot_curves"]["redshift_condensation"]
    sr = summary["plot_curves"]["superradiance_scan"]
    cmbl = summary["observational_matrix_18_pillars"]["cmb_lensing_tomography"]

    fig, axes = plt.subplots(2, 2, figsize=(16.5, 11.6))
    fig.patch.set_facecolor("#FFFFFF")

    # Panel (a): Unitary Bipartite Page Curve Toy Model
    ax = axes[0, 0]
    k_steps = np.asarray(c2["evaporation_steps_k"])
    s_rad = np.asarray(c2["unitary_page_curve_svn"])
    s_cap = np.asarray(c2["window_capacity_ceiling"])
    ax.plot(k_steps, s_cap, "--", color="#94A3B8", lw=2.0, label="Subsystem capacity ceiling $\\min(k, N-k)\\ln 2$")
    ax.plot(
        k_steps,
        s_rad,
        "-o",
        color="#2563EB",
        lw=2.4,
        ms=6.0,
        label=f"Unitary radiation entropy $S_{{\\mathrm{{vN}}}}(\\rho_{{\\mathrm{{rad}}}}, k)$ (peak {c2['page_peak_svn']:.3f} nat)",
    )
    ax.axhline(0.0, color="#0F172A", lw=0.8, alpha=0.4)
    note_a = (
        f"Global pure state $S_{{\\mathrm{{vN}}}}(\\Psi_{{\\mathrm{{tot}}}}) = {c2['global_pure_state_svn']:.1e}$\n"
        f"Final evaporated residual $S_{{\\mathrm{{vN}}}}({c2['n_total_qubits']}) = {c2['final_evaporated_svn']:.1e}$\n"
        f"Horizon-partner smooth MI $I(A:B) = {c2['horizon_partner_smooth_mutual_info']:.3f}$ nat"
    )
    ax.text(
        0.04,
        0.10,
        note_a,
        transform=ax.transAxes,
        fontsize=8.8,
        bbox={"boxstyle": "round,pad=0.42", "facecolor": "#F8FAFC", "edgecolor": "#94A3B8"},
    )
    ax.set_xlabel(f"Evaporation swap step $k$ ($N = {c2['n_total_qubits']}$ bipartite qubits)", fontsize=10.5)
    ax.set_ylabel("Radiation entanglement entropy $S_{\\mathrm{vN}}$ (nat)", fontsize=10.5)
    ax.set_title("(a) Unitary Bipartite Page-Curve Toy Model ($\\mathcal{H}_{\\mathrm{BH}}\\otimes\\mathcal{H}_{\\mathrm{rad}}$)", fontsize=11.5, fontweight="bold", pad=9)
    ax.legend(loc="upper right", fontsize=8.6)
    ax.grid(alpha=0.25)

    # Panel (b): Tripartite Quantum Darwinism Mutual-Information Plateau
    ax = axes[0, 1]
    frag_m = np.asarray(c4["fragment_counts"])
    mi_curve = np.asarray(c4["mutual_information_curve_nat"])
    ax.plot(
        frag_m,
        mi_curve,
        "-s",
        color="#059669",
        lw=2.5,
        ms=6.5,
        label="Mutual information $I(\\mathcal{S} : \\mathcal{E}_{1:m})$",
    )
    ax.axhline(math.log(2.0), color="#DC2626", ls="--", lw=1.9, label="Classical pointer-information plateau $\\ln 2 \\approx 0.693$ nat")
    note_b = (
        f"Globally unitary tripartite evolution ($K = 5$ fragments)\n"
        f"Energy drift $|\\Delta\\langle H_{{\\mathrm{{tot}}}}\\rangle| = {c4['exact_energy_conservation_drift']:.2e}$\n"
        f"Spontaneous collapse heating rate $= {c4['vip2_spontaneous_xray_rate_ev_s']:.1f}$ eV/s (VIP-2 safe)"
    )
    ax.text(
        0.24,
        0.14,
        note_b,
        transform=ax.transAxes,
        fontsize=8.8,
        bbox={"boxstyle": "round,pad=0.42", "facecolor": "#F8FAFC", "edgecolor": "#94A3B8"},
    )
    ax.set_xlabel("Observed environment fragment count $m$ (out of $K = 5$)", fontsize=10.5)
    ax.set_ylabel("Mutual information $I(\\mathcal{S} : \\mathcal{E}_{1:m})$ (nat)", fontsize=10.5)
    ax.set_title("(b) Collapse-Free Quantum Darwinism Redundancy Plateau", fontsize=11.5, fontweight="bold", pad=9)
    ax.legend(loc="lower right", fontsize=8.6)
    ax.grid(alpha=0.25)

    # Panel (c): Redshift-Resolved Condensation Activity vs CMB Lensing Kernel
    ax = axes[1, 0]
    z_arr = np.asarray(rc["z_grid"])
    act_arr = np.asarray(rc["relative_condensation_activity"])
    supp_z2_pct = (1.0 - float(cmbl["condensation_rate_ratio_z2_over_z0"])) * 100.0
    ax.plot(
        z_arr,
        act_arr,
        "-",
        color="#7C3AED",
        lw=2.6,
        label="Normalized condensation rate $(\\Omega_\\Theta(z)/\\Omega_{\\Theta 0})^2$",
    )
    ax.axvspan(0.15, 0.90, color="#10B981", alpha=0.12, label="DES Y6 cosmic-shear sensitivity window ($z \\sim 0.3\\!–\\!0.8$)")
    ax.axvspan(1.50, 3.50, color="#F59E0B", alpha=0.14, label="ACT DR6 + Planck NPIPE CMB lensing kernel ($z \\sim 2$)")
    ax.axvline(2.0, color="#D97706", ls="--", lw=1.8)
    note_c = (
        f"Late-time onset ($z=2$ suppression: {supp_z2_pct:.1f}%)\n"
        f"• Low-$z$ $S_8 = {cmbl['s8_lowz_galaxy_tracer']:.4f}$ (DES Y6: $0.789 \\pm 0.012$)\n"
        f"• High-$z$ $S_8^{{\\mathrm{{CMBL}}}} = {cmbl['s8_cmbl_z2_kernel_effective']:.4f}$ (ACT+Planck: $0.813 \\pm 0.018$)"
    )
    ax.text(
        0.24,
        0.48,
        note_c,
        transform=ax.transAxes,
        fontsize=8.8,
        bbox={"boxstyle": "round,pad=0.42", "facecolor": "#F8FAFC", "edgecolor": "#94A3B8"},
    )
    ax.set_xlabel("Redshift $z$", fontsize=10.5)
    ax.set_ylabel("Relative condensation rate $(\\Omega_\\Theta(z)/\\Omega_{\\Theta 0})^2$", fontsize=10.5)
    ax.set_title("(c) Redshift-Resolved Condensation Rate: Low-$z$ Shear vs High-$z$ CMBL", fontsize=11.5, fontweight="bold", pad=9)
    ax.legend(loc="upper right", fontsize=8.4)
    ax.grid(alpha=0.25)

    # Panel (d): Kerr Black Hole Superradiance Instability Timescale (p=7 Symmetron)
    ax = axes[1, 1]
    m_bh = np.asarray(sr["bh_mass_msun"])
    tau_yr = np.asarray(sr["instability_tau_yr"])
    ax.loglog(
        m_bh,
        tau_yr,
        "-",
        color="#DC2626",
        lw=2.4,
        label="$p=7$ vacuum scalar $m_{\\mathrm{vac}} = \\sqrt{2}\\,\\mu_7 = 9.39\\times 10^{-14}$ eV ($a_*=0.95$)",
    )
    ax.axhline(4.5e7, color="#334155", ls="--", lw=1.8, label="Salpeter accretion benchmark $\\tau_{\\mathrm{Sal}} = 4.5\\times 10^7$ yr")
    ax.axvspan(5.0, 22.0, color="#3B82F6", alpha=0.12, label="High-spin X-ray binaries (Cyg X-1, GRS 1915+105: safe)")
    ax.axvspan(60.0, 450.0, color="#EF4444", alpha=0.12, label="Predicted IMBH spin-depletion band ($60–450\\;M_\\odot$)")
    ax.set_ylim(1.0e-1, 1.0e16)
    ax.set_xlabel("Black hole mass $M_{\\mathrm{BH}}$ ($M_\\odot$)", fontsize=10.5)
    ax.set_ylabel("Superradiance instability timescale $\\tau_{\\mathrm{SR}}$ (yr)", fontsize=10.5)
    ax.set_title("(d) Kerr Black-Hole Superradiance Window for $p = 7$ Symmetron", fontsize=11.5, fontweight="bold", pad=9)
    ax.legend(loc="upper right", fontsize=8.3)
    ax.grid(alpha=0.25, which="both")

    fig.suptitle(
        "Quantum Toy-Model Benchmarks, Redshift Tomography, and Black-Hole Superradiance Window in $0 = \\Theta$",
        fontsize=13.5,
        fontweight="bold",
        y=0.99,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.968])
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=220)
    plt.close(fig)
    print(f"Wrote {out_png}")


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    out_path = root / "results" / "v290_full_spectrum_and_quantum_summary.json"
    summary = build_v290_summary()
    out_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {out_path}")
    render_fig2_synthesis_en(summary, root / "paper" / "fig2_v290_synthesis_matrix.png")


if __name__ == "__main__":
    main()
