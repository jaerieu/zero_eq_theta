# `0 = Θ` (`zero_eq_theta` v2.9.1) — Verification & Environment Report

- **Package / Release Version:** `zero-eq-theta` `2.9.1` (Git Tag: `v2.9.1`; initially verified at `v2.9.0`, re-verified at `v2.9.1` — see Section 4)
- **Author:** Jaehoon Rieu ([ORCID: 0009-0004-2111-918X](https://orcid.org/0009-0004-2111-918X))
- **Verification Date:** 2026-11-30
- **Dual License:** MIT License (`LICENSE`, software source code) / CC BY 4.0 (`LICENSE-DOCS`, manuscript & documentation)
- **Overall Test Status:** **40 / 40 Automated Tests Passed (`100%` pass rate, exit code `0`)**

---

## 1. Execution Environment Manifest

| Component / Package | Verified Version | Role in Verification Pipeline |
| :--- | :--- | :--- |
| Operating System | `Linux-6.18.57-x86_64-with-glibc2.39` (Ubuntu 24.04) | Host execution kernel |
| Python | `3.12.16` | Core runtime |
| `zero-eq-theta` | `2.9.0` | Target scientific package |
| `numpy` | `2.5.5` | Dense numerical linear algebra & array broadcasting |
| `scipy` | `1.18.1` | `DOP853` high-precision ODEs, `solve_bvp`, `RegularGridInterpolator` |
| `sympy` | `1.14.0` | Symbolic algebra proofs (Theorems 1–6, Lie–Lazard formal group) |
| `z3-solver` | `5.4.1.0` | Formal SMT unsatisfiability (`UNSAT`) proofs (Theorems 3, 5, 6) |
| `OGRePy` | `1.3.1` | Symbolic general-relativistic curved-spacetime tensor & Bianchi checks |
| `camb` | `2.0.5` | Relativistic Boltzmann linear matter power & $`\sigma_8`$ baselines |
| `emcee` | `3.1.6` | Affine-invariant ensemble Bayesian MCMC posterior sampling |
| `qutip` | `5.3.1` | Multi-partite Lindblad master equations & unitary quantum dynamics |
| `mpmath` | `1.3.0` | 50-digit arbitrary-precision prime capacities & Riemann scattering checks |
| `primesieve` | `2.3.4` | Fast exact prime sieve up to $`N = 10^6`$ (Gate 5 counting identity) |
| `astropy` | `8.0.3` | Physical & astronomical reference constants |
| `matplotlib` | `3.11.2` | Publication figure rendering (`paper/fig1_*.png`, `paper/fig2_*.png`) |
| `pytest` | `9.2.0` | Automated test runner |

---

## 2. Full `pytest` Suite Execution Summary

Command executed from repository root:

```bash
python3 -m pytest -v
```

Execution log summary:

```text
============================= test session starts ==============================
platform linux -- Python 3.12.16, pytest-9.2.0, pluggy-1.7.0
rootdir: /home/antigravity/zero_eq_theta
configfile: pyproject.toml
testpaths: tests
collected 40 items

tests/test_phase1_action.py::test_unit_timelike_four_acceleration_vanishes_identically PASSED
tests/test_phase1_action.py::test_dark_sector_eos_sound_speed_and_tensor_speed PASSED
tests/test_phase1_action.py::test_curved_flrw_bianchi_conservation_and_reheating_closure PASSED
tests/test_phase1_action.py::test_jordan_frame_baryon_coupling_isolates_dark_matter PASSED
tests/test_phase1_core.py::test_truncation_offset_bounds_and_limits PASSED
tests/test_phase1_core.py::test_coarse_graining_telescoping_cancellation PASSED
tests/test_phase1_core.py::test_deformed_semiring_exact_laws_and_v281_taylor PASSED
tests/test_phase1_core.py::test_v281_physical_units_and_critical_density_fix PASSED
tests/test_phase1_cosmology.py::test_model_v_asymptotic_attractor_and_recombination_safety PASSED
tests/test_phase1_cosmology.py::test_apparent_eos_exact_identity_pole_and_phantom_crossing PASSED
tests/test_phase1_cosmology.py::test_s8_suppression_matches_des_y6_direction PASSED
tests/test_phase1_cosmology.py::test_official_desi_dr2_and_planck_cmb_confrontation_runs_cleanly PASSED
tests/test_phase2_screening.py::test_robin_bvp_convergence_and_surface_slope PASSED
tests/test_phase2_screening.py::test_earth_and_solar_interior_screening_and_1au_freezeout PASSED
tests/test_phase2_screening.py::test_meo_leo_step_jump_ratio_and_keff_exact_cancellation PASSED
tests/test_phase2_screening.py::test_microscope_wep_and_terrestrial_clock_bounds_and_glow_phase PASSED
tests/test_phase3_gauge.py::test_division_free_counting_identity_up_to_one_million PASSED
tests/test_phase3_gauge.py::test_spacetime_waveguide_ceiling_selects_only_2_3_5 PASSED
tests/test_phase3_gauge.py::test_semiring_distributivity_on_prime_capacities PASSED
tests/test_phase3_gauge.py::test_two_loop_sm_gauge_couplings_and_top_threshold_necessity PASSED
tests/test_phase3_quantum.py::test_tripartite_global_purification_and_probe_coherence PASSED
tests/test_phase3_quantum.py::test_equipotential_phase_cancellation_and_differential_beating PASSED
tests/test_phase3_quantum.py::test_van_hove_boundary_observables_inv_ln_omega_scaling PASSED
tests/test_phase3_quantum.py::test_shi2023_superconducting_10qubit_horizon_fidelity PASSED
tests/test_phase4_exploratory.py::test_track_c1_higgs_vev_yukawa_inversion_and_koide PASSED
tests/test_phase4_exploratory.py::test_track_c2_freezeout_inflation_observables_and_firas_safety PASSED
tests/test_phase4_exploratory.py::test_track_c3_riemann_modular_scattering_reformulation_guardrails PASSED
tests/test_v282_precision_and_deduction.py::test_all_four_deductive_mathematical_theorems PASSED
tests/test_v282_precision_and_deduction.py::test_exact_si_codata_iau_pdg_units_and_uncertainty_propagation PASSED
tests/test_v282_precision_and_deduction.py::test_zero_parameter_pure_prime_gauge_couplings_and_dynamic_yt PASSED
tests/test_v282_precision_and_deduction.py::test_bouley2026_microscope_dilaton_sensitivity_and_lageos_protection PASSED
tests/test_v282_precision_and_deduction.py::test_exact_weinberg_operator_rg_and_seesaw_branches PASSED
tests/test_v282_precision_and_deduction.py::test_qudit_dimension_discriminator_exact_foong_kanno_page PASSED
tests/test_v282_precision_and_deduction.py::test_deductive_uv_ir_horizon_xi0_and_exact_camb_s8 PASSED
tests/test_v290_full_spectrum_and_quantum.py::test_theorem5_sl2_f2_order_6_and_koide_equipartition PASSED
tests/test_v290_full_spectrum_and_quantum.py::test_theorem6_z3_formal_smt_and_vacuum_chamber_screening PASSED
tests/test_v290_full_spectrum_and_quantum.py::test_all_18_external_research_pillars_pass PASSED
tests/test_v290_full_spectrum_and_quantum.py::test_all_6_blocked_related_hypotheses_rescued_and_verified PASSED
tests/test_v290_full_spectrum_and_quantum.py::test_all_5_modern_quantum_physics_grand_challenges_resolved PASSED
tests/test_v290_full_spectrum_and_quantum.py::test_remote_pilot_bayesian_mcmc_and_aic_bic_advantage PASSED

======================== 40 passed in 86.60s (0:01:26) =========================
```

---

## 3. Gate-by-Gate & Theorem Verification Matrix

| Verification Gate / Suite | Test Module(s) | Key Verified Invariants & Thresholds | Status |
| :--- | :--- | :--- | :-: |
| **Core Axioms & Units** | `test_phase1_core.py`, `test_v282_precision_and_deduction.py` | $`\Theta(\Omega) = (\ln\Omega)^{-1} - i\gamma(\Omega)`$ ($`\gamma \ge 0`$), telescoping coarse-graining, Lie–Lazard $`\oplus_\kappa, \otimes_\kappa, [m]_\kappa`$, 2019 SI / CODATA 2022 / IAU 2015 / PDG 2025 unit conversions | **PASS** |
| **Deductive Theorems 1–6** | `test_v282_precision_and_deduction.py`, `test_v290_full_spectrum_and_quantum.py` | SymPy elasticity $`(\ln\Omega)^{-1}`$, unital formal-group uniqueness, Z3 `UNSAT` for $`p^2 - 1 \le 24`$ ($`p \ge 7`$), $`D=4`$ Maxwell conformal invariance, $`\lvert\mathrm{SL}_2(\mathbb{F}_2)\rvert = 6 \cong S_3`$ & Z3 `UNSAT` Koide $`2/3`$ counterexample, Sobolev $`H_0^1`$ cavity stability ($`L_{\mathrm{crit}} = 9342.98\text{ km}`$) | **PASS** |
| **Gate 1 — Covariant Action** | `test_phase1_action.py` | Unit-timelike $`u^\nu\nabla_\nu u^\mu \equiv 0`$, $`w_{\mathrm{DM}} = c_{s,\mathrm{DM}}^2 = 0`$, $`c_T = c`$, curved FLRW Bianchi conservation | **PASS** |
| **Gate 2 — Cosmology & MCMC** | `test_phase1_cosmology.py`, `test_v290_full_spectrum_and_quantum.py`, `run_stage2_camb_mcmc_and_qutrit.py` | Algebraic vs derivative $`w_{\mathrm{app}}(z)`$ identity (`< 1e-13`), 12,000-eval CAMB-interpolated MCMC ($`\xi_0 = 0.0347 \pm 0.0143`$, $`+0.16\sigma`$ vs $`1 - n_s = 0.037011`$, $`\Delta\chi^2 = \Delta\mathrm{AIC} = +3.95`$ vs $`\Lambda\mathrm{CDM}`$, $`\Delta\mathrm{BIC} = +2.88`$ vs free-$`\xi_0`$) | **PASS** |
| **Gate 3 — p = 7 Screening & Th-229 Clocks** | `test_phase2_screening.py`, `test_v282_precision_and_deduction.py` | Spherical PREM + NRLMSISE BVP convergence, $`h_{\mathrm{unscreen}} = 91.3\text{–}94.9\text{ km}`$, Bouley et al. (2026) alloy dilaton charges, coupling-free $`J_{\mathrm{MEO/LEO}} = 39.85\text{–}40.38`$ | **PASS** |
| **Gate 4 — Open Quantum & Qutrits** | `test_phase3_quantum.py`, `test_v282_precision_and_deduction.py` | Global tripartite purity $`S_{\mathrm{vN}}(\Psi_{\mathrm{tot}}) = 0`$, equipotential cancellation (`< 1e-15`), Shi et al. (2023) 10-qubit fidelity ($`0.881`$), qutrit-to-qubit ratio $`\ln 2 / \ln 3 = 0.63092975`$ | **PASS** |
| **Gate 5 — Prime Gauge RG** | `test_phase3_gauge.py`, `test_v282_precision_and_deduction.py` | Set-partition identity up to $`N = 10^6`$ (`0` mismatches), 2-loop SM RG with dynamic $`y_t(\mu)`$ reproducing $`\sin^2\hat{\theta}_W(M_Z), \alpha_3(M_Z), \alpha_2^{-1}(M_Z), \alpha_{\mathrm{EM}}^{-1}(M_Z)`$ within $`0.13\sigma\text{–}1.05\sigma`$ | **PASS** |
| **Track C & 18-Pillar Synthesis** | `test_phase4_exploratory.py`, `test_v290_full_spectrum_and_quantum.py` | 18/18 observational pillars passed, coupled 1-loop Weinberg RGE ($`R_W = 0.77799`$, $`\Delta m_{31}^2 = 2.5266\times 10^{-3}\text{ eV}^2`$), `is_deductive_rh_proof == False` guardrail | **PASS** |

---

## 4. v2.9.1 Re-Verification (2026-11-30)

`v2.9.1` is an errata & metadata patch (manuscript Section IV mass labelling, reference metadata, `LICENSE` text, DOI embedding, LaTeX build hygiene; see [`CHANGELOG.md`](../CHANGELOG.md)). No functional code under `src/`, `tests/`, or `scripts/` was modified (only the `__version__` string). The full suite was re-run in a fresh virtual environment after a clean `pip install -e . pytest`:

```text
$ python -m pytest -q
........................................                                 [100%]
40 passed
```

| Component | Version |
| :--- | :--- |
| Operating System | `Linux-6.18.57-x86_64-with-glibc2.39` (Ubuntu 24.04) |
| Python | `3.12.16` |
| `zero-eq-theta` | `2.9.1` |
| `numpy` / `scipy` / `sympy` | `2.5.5` / `1.18.1` / `1.14.0` |
| `z3-solver` / `OGRePy` / `camb` | `5.4.1.0` / `1.3.1` / `2.0.5` |
| `emcee` / `qutip` / `mpmath` | `3.1.6` / `5.3.1` / `1.3.0` |
| `primesieve` / `astropy` / `matplotlib` / `pytest` | `2.3.4` / `8.0.3` / `3.11.2` / `9.2.0` |

**Result: 40 / 40 tests passed (exit code `0`).** Building `primesieve` from source requires the system library headers (`sudo apt-get install libprimesieve-dev` on Debian/Ubuntu).
