"""Track C-1 (Exploratory): Weinberg-Operator RGE Seesaw, Vacuum Mass Floor, and Yukawa Scales.

Implements:
  1) Coupled 1-loop Standard Model + Weinberg dimension-5 operator RGE (g_1, g_2, g_3, y_t, λ_H, κ_W)
     from M_Z to M_R = M̄_Pl exp(-[2]_1(S_1)) at rtol = 1e-12 (yielding R_Weinberg = 0.77676037),
  2) Direct cosmological vacuum-density fourth-root floor m_ν1 = m_Θ = (3 Ω_Θ0 H_0^2 M̄_Pl^2)^(1/4)
     combined with NuFIT 6.0 Δm²_21 = 7.49e-5 eV²,
  3) Separation between the bare Dirac coupling branch (y_ν3(M_R) == 1) and the testable domain-wall
     horizon-offset branch (y_ν3(M_R) = 1 + (1 - n_s) = 1.03701147), propagating CODATA/PDG 1σ uncertainties.
"""

from __future__ import annotations

import math
from typing import Any

from scipy.integrate import solve_ivp

from zero_eq_theta.core.algebra import scalar_mul_k
from zero_eq_theta.core.primes import prime_adjoint_capacity
from zero_eq_theta.core.units import (
    M_HIGGS_GEV,
    M_PL_REDUCED_GEV,
    M_PL_REL_1SIGMA,
    M_Z_GEV,
    V_EW_PDG_GEV,
    vacuum_mass_scale_ev,
)
from zero_eq_theta.particles.gauge_couplings import (
    evaluate_prime_gauge_couplings,
    top_msbar_yukawa_at_mt,
)

LEPTON_MASSES_MEV: tuple[float, float, float] = (0.51099895000, 105.6583755, 1776.86)
DOWN_QUARK_MASSES_2GEV_MEV: tuple[float, float, float] = (4.70, 93.5, 4180.0)
NUFIT6_DM21_EV2: tuple[float, float] = (7.49e-5, 0.19e-5)
NUFIT6_DM31_EV2: tuple[float, float, float] = (2.513e-3, 0.021e-3, 0.019e-3)


def koide_parameter(m1: float, m2: float, m3: float) -> float:
    """Compute Koide ratio K(m1, m2, m3) = (m1 + m2 + m3) / (√m1 + √m2 + √m3)²."""
    if m1 <= 0.0 or m2 <= 0.0 or m3 <= 0.0:
        raise ValueError("Masses must be strictly positive.")
    num = m1 + m2 + m3
    den = (math.sqrt(m1) + math.sqrt(m2) + math.sqrt(m3)) ** 2
    return num / den


def integrate_weinberg_operator_rg(m_r_gev: float) -> dict[str, float]:
    """Integrate coupled SM 1-loop RGE for (g_1, g_2, g_3, y_t, λ_H, ln κ_W) from M_Z to M_R (Antusch et al. 2001/2003)."""
    gc = evaluate_prime_gauge_couplings()
    g1_mz = math.sqrt(4.0 * math.pi * (5.0 / 3.0) / float(gc["alpha_Y_inv_mz"]))
    g2_mz = math.sqrt(4.0 * math.pi / float(gc["alpha_2_inv_mz"]))
    g3_mz = math.sqrt(4.0 * math.pi / float(gc["alpha_3_inv_mz"]))
    yt_mz = top_msbar_yukawa_at_mt(alpha_3_mt=1.0 / float(gc["alpha_3_inv_mz"]))
    lam_mz = (M_HIGGS_GEV / V_EW_PDG_GEV) ** 2

    def _sm_weinberg_rhs(_t: float, y: list[float]) -> list[float]:
        g1, g2, g3, yt, lam, _lnk = y
        inv16pi2 = 1.0 / (16.0 * (math.pi ** 2))
        dg1 = inv16pi2 * (41.0 / 10.0) * (g1 ** 3)
        dg2 = inv16pi2 * (-19.0 / 6.0) * (g2 ** 3)
        dg3 = inv16pi2 * (-7.0) * (g3 ** 3)
        dyt = inv16pi2 * yt * (4.5 * (yt ** 2) - 8.0 * (g3 ** 2) - 2.25 * (g2 ** 2) - 0.85 * (g1 ** 2))
        g1p2 = 0.6 * (g1 ** 2)
        dlam = inv16pi2 * (
            12.0 * (lam ** 2)
            + 12.0 * lam * (yt ** 2)
            - 12.0 * (yt ** 4)
            - 3.0 * lam * (3.0 * (g2 ** 2) + g1p2)
            + 0.75 * (2.0 * (g2 ** 4) + ((g2 ** 2) + g1p2) ** 2)
        )
        # Antusch, Kersten, Lindner & Ratz (Phys. Lett. B 519, 238, 2001, Eq. 14) with m_H^2 = λ v^2 => λ_AKLR = 2 * lam
        dlnk = inv16pi2 * (-3.0 * (g2 ** 2) + 2.0 * lam + 6.0 * (yt ** 2))
        return [dg1, dg2, dg3, dyt, dlam, dlnk]

    sol = solve_ivp(
        _sm_weinberg_rhs,
        (math.log(M_Z_GEV), math.log(m_r_gev)),
        [g1_mz, g2_mz, g3_mz, yt_mz, lam_mz, 0.0],
        method="DOP853",
        rtol=1e-12,
        atol=1e-14,
    )
    r_weinberg = math.exp(-float(sol.y[5, -1]))
    return {
        "r_weinberg_mz_over_mr": float(r_weinberg),
        "yt_at_mr": float(sol.y[3, -1]),
        "lambda_at_mr": float(sol.y[4, -1]),
    }


def evaluate_track_c1_yukawa_and_seesaw(
    h_cosmo: float = 0.68403503,
    omega_theta0: float = 0.68346630,
) -> dict[str, Any]:
    """Evaluate Track C-1 particle-mass correspondences using coupled 1-loop RGE and cosmological links."""
    s1 = prime_adjoint_capacity(2)
    s3 = prime_adjoint_capacity(5)
    s4 = prime_adjoint_capacity(7)
    ds_7_5 = s4 - s3

    # 1. Higgs VEV from p = 5 ceiling tunneling exp(-S_3) = 5^(-24) and |SL_2(F_2)| = 6 (with Newton-G 1σ error)
    tunnel_scale_gev = M_PL_REDUCED_GEV * math.exp(-s3)
    v0_gev = 6.0 * tunnel_scale_gev
    v0_1sigma_gev = v0_gev * M_PL_REL_1SIGMA
    v0_rel_err_pct = (v0_gev / V_EW_PDG_GEV - 1.0) * 100.0

    # 2. First-generation Yukawa hierarchy inversion (m_d > m_u > m_e)
    y_d0 = (2.0 ** (-3)) * (3.0 ** (-8))
    y_u0 = 3.0 * (2.0 ** (-6)) * (3.0 ** (-8))
    y_e0 = (2.0 ** (-6)) * (3.0 ** (-8))
    pdg_yu_mz = 7.29e-6
    yu_rel_err_pct = (y_u0 / pdg_yu_mz - 1.0) * 100.0

    # 3. Charged-lepton Koide and down-quark inverse-Koide duality
    k_leptons = koide_parameter(*LEPTON_MASSES_MEV)
    k_inv_down = koide_parameter(1.0 / 2.28, 1.0 / 45.1, 1.0 / 2440.0)

    # 4. Seesaw scale M_R = M̄_Pl exp(-[2]_1(S_1)) and coupled Weinberg-operator RGE integration
    m_r_gev = M_PL_REDUCED_GEV * math.exp(-scalar_mul_k(s1, 2, kappa=1.0))
    rg_res = integrate_weinberg_operator_rg(m_r_gev)
    r_w = rg_res["r_weinberg_mz_over_mr"]
    bare_seesaw_mev = ((V_EW_PDG_GEV / math.sqrt(2.0)) ** 2) / m_r_gev * 1.0e12

    # Cosmological vacuum-density fourth-root floor m_ν1 = m_Θ(h, Ω_Θ0) in meV
    m_nu1_mev = vacuum_mass_scale_ev(h=h_cosmo, omega_theta0=omega_theta0) * 1.0e3
    m_nu2_mev = math.sqrt((m_nu1_mev ** 2) + NUFIT6_DM21_EV2[0] * 1.0e6)

    # Branch A: Strictly bare Dirac seed y_ν3(M_R) == 1 (no domain-wall offset)
    m_nu3_bare_mev = r_w * bare_seesaw_mev
    dm31_bare_ev2 = ((m_nu3_bare_mev ** 2) - (m_nu1_mev ** 2)) * 1.0e-6
    sum_mnu_bare_ev = (m_nu1_mev + m_nu2_mev + m_nu3_bare_mev) * 1.0e-3

    # Branch B (Exploratory JUNO test candidate): ∂M_{3->4} domain-wall horizon offset y_ν3(M_R) = 1 + (1 - n_s)
    one_minus_ns = (2.0 / ds_7_5) + 1.5 / (ds_7_5 * ds_7_5)
    y_nu3_offset = 1.0 + one_minus_ns
    r_eff_offset = r_w * (y_nu3_offset ** 2)
    m_nu3_offset_mev = r_eff_offset * bare_seesaw_mev
    dm31_offset_ev2 = ((m_nu3_offset_mev ** 2) - (m_nu1_mev ** 2)) * 1.0e-6
    sum_mnu_offset_ev = (m_nu1_mev + m_nu2_mev + m_nu3_offset_mev) * 1.0e-3
    pull_dm31_offset = (dm31_offset_ev2 - NUFIT6_DM31_EV2[0]) / NUFIT6_DM31_EV2[1]

    return {
        "status": "exploratory_track_c1",
        "tunnel_scale_gev": tunnel_scale_gev,
        "v0_gev": v0_gev,
        "v0_1sigma_from_G_gev": v0_1sigma_gev,
        "v_pdg_gev": V_EW_PDG_GEV,
        "v0_rel_err_pct": v0_rel_err_pct,
        "y_d0": y_d0,
        "y_u0": y_u0,
        "y_e0": y_e0,
        "first_gen_inverted": bool(y_d0 > y_u0 > y_e0),
        "yu_rel_err_pct": yu_rel_err_pct,
        "koide_charged_leptons": k_leptons,
        "koide_leptons_abs_err": abs(k_leptons - (2.0 / 3.0)),
        "inverse_koide_down_quarks": k_inv_down,
        "seesaw_M_R_gev": m_r_gev,
        "r_weinberg_1loop_exact": r_w,
        "y_nu3_horizon_offset_candidate": y_nu3_offset,
        "r_eff_with_horizon_offset": r_eff_offset,
        "m_nu1_mev": m_nu1_mev,
        "m_nu2_mev": m_nu2_mev,
        "m_nu3_bare_y1_mev": m_nu3_bare_mev,
        "dm31_bare_y1_ev2": dm31_bare_ev2,
        "sum_mnu_bare_y1_ev": sum_mnu_bare_ev,
        "m_nu3_mev": m_nu3_offset_mev,
        "dm31_offset_candidate_ev2": dm31_offset_ev2,
        "dm31_offset_pull_nufit6": pull_dm31_offset,
        "sum_mnu_ev": sum_mnu_offset_ev,
    }
