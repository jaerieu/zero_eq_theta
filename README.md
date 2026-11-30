# `0 = Θ` (`zero_eq_theta` v2.9.1)

[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--2111--918X-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0004-2111-918X)
[![Version](https://img.shields.io/badge/Release-v2.9.1-059669)](./pyproject.toml)
[![License: MIT (Code)](https://img.shields.io/badge/Code_License-MIT-2563EB)](./LICENSE)
[![License: CC BY 4.0 (Docs)](https://img.shields.io/badge/Docs_%26_Paper-CC_BY_4.0-7C3AED)](./LICENSE-DOCS)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24689365.svg)](https://doi.org/10.5281/zenodo.24689365)

**Finite-Window Modular Algebras, Prime Gauge Capacities, and Horizon Condensation: Deductive Foundations and Multi-Scale Observational Tests of the `0 = Θ` Framework**

**Author:** Jaehoon Rieu ([ORCID: 0009-0004-2111-918X](https://orcid.org/0009-0004-2111-918X))

---

## Overview

`zero_eq_theta` (`v2.9.1`) is the self-contained symbolic proof, numerical boundary-value solver, Bayesian MCMC, and open-quantum simulation suite accompanying the `0 = Θ` manuscript (`paper/main.tex`).

Starting from a globally pure tripartite Hilbert space $`\mathcal{H}_{\mathrm{total}} = \mathcal{H}_S \otimes \mathcal{H}_E \otimes \mathcal{H}_{\mathrm{hor}}`$ with vanishing direct system-horizon coupling ($`V_{S,\mathrm{hor}} \equiv 0`$), the framework replaces the observerless continuum zero with a causal finite-window complex offset

```math
\Theta(\Omega) \equiv \Theta_{\mathrm{Re}}(\Omega) - i\,\gamma(\Omega) = \frac{1}{\ln\Omega} - i\,\gamma(\Omega), \qquad \Omega \in \mathbb{N}_{\ge 2},\; \gamma(\Omega) \ge 0.
```

Every claim in the codebase and manuscript is stratified into three explicit epistemic tiers (**Track A / Tier I**: machine-verified mathematical theorems; **Track B / Tier II**: zero-extra-parameter physical bridge conjectures and 5-gate empirical confrontation; **Track C / Tier III**: effective field-theory environmental scales, exploratory extensions, and open analytical boundaries).

---

## Scientific Architecture

### Track A — Machine-Verified Mathematical Isomorphisms & PDE Theorems (Tier I)
Verified symbolically via `SymPy`, tensorially via `OGRePy`, by finite-field enumeration, and formally via `Microsoft Z3 SMT` (`src/zero_eq_theta/core/deductive_theorems.py`):
1. **Theorem 1 (Type $`\mathrm{III}_1 \to \mathrm{II}_1`$ Entropy Elasticity):** Under KMS observer-clock crossed-product reduction onto a finite-rank window of dimension $`\Omega \ge 2`$ ($`S_{\max}(\Omega) = \ln\Omega`$), $`d\ln S_{\max}/d\ln\Omega \equiv (\ln\Omega)^{-1} \equiv \Theta_{\mathrm{Re}}(\Omega)`$.
2. **Theorem 2 (Lie–Lazard Unital Semiring Uniqueness):** Invariant one-form integration on $`x \oplus_\kappa y = x + y + \kappa xy`$ uniquely determines $`\varphi_\kappa(x) = \kappa^{-1}\ln(1+\kappa x)`$, $`[m]_\kappa(x) = ((1+\kappa x)^m - 1)/\kappa`$, and distributive product $`x \otimes_\kappa y`$, with $`\frac{d}{dx}(x \otimes_\kappa x)\rvert_{x=0} \equiv 0`$.
3. **Theorem 3 (Prime Galois Lie Capacity & Integer Cutoff):** Exact cardinality $`\lvert\mathfrak{sl}_p(\mathbb{F}_p)\rvert = p^{p^2-1}`$ fixes $`S_{\mathrm{adj}}(p) = (p^2-1)\ln p`$; the rank bound $`p^2 - 1 \le 24`$ (`Z3 UNSAT` for $`p \ge 7`$) uniquely selects $`p \in \{2, 3, 5\}`$ and renders $`p_4 = 7`$ evanescent ($`\mu_7 = \bar{M}_{\mathrm{Pl}} 7^{-48} = 6.635150 \times 10^{-14}\text{ eV}`$).
4. **Theorem 4 ($`D = 4`$ Maxwell Conformal Uniqueness & Geodesic Clock Dust):** Tree-level conformal metric decoupling of the Maxwell density holds uniquely in $`D = 4`$ ($`d_e^{(2)}\rvert_{\mathrm{conf,tree}} \equiv 0`$), while proper-time Lagrange enforcement generates pressureless geodesic cold dark matter ($`w_{\mathrm{DM}} = c_{s,\mathrm{DM}}^2 = 0`$).
5. **Theorem 5 ($`\mathrm{SL}_2(\mathbb{F}_2) \cong S_3`$ Triality & Koide Equipartition):** $`\lvert\mathrm{SL}_2(\mathbb{F}_2)\rvert = 6`$ acts faithfully as $`S_3`$ on $`\mathbb{P}^1(\mathbb{F}_2)`$ and enforces $`Q \equiv 2/3`$ under singlet-doublet norm equipartition (`Z3 UNSAT` for any counterexample).
6. **Theorem 6 (Sobolev $`H_0^1`$ Vacuum-Chamber Screening):** Given planetary thin-shell screening at Earth's surface ($`\lambda_{\mathrm{eff,crust}} \approx 197.2\text{ m} \ll R_\oplus`$), Poincaré–Friedrichs coercivity ($`L_{\mathrm{crit}} = \pi\hbar c/\mu_7 = 9343.0\text{ km} \gg L_{\mathrm{lab}}`$) proves $`\chi(\mathbf{x}) \equiv 0`$ uniquely inside terrestrial laboratory vacuum cavities while thin spacecraft hulls ($`d_{\mathrm{hull}} \sim 1\text{ cm} \ll \lambda_{\mathrm{eff,wall}} \approx 115\text{–}153\text{ m}`$) remain transparent in orbit.

### Track B — Five Quantitative Physical Gates & 18-Pillar Confrontation (Tier II)
- **Gate 1 — Covariant Master Action (`macro/master_action.py`):** Exact Bianchi conservation $`\nabla^\mu(T_{\mu\nu}^{\mathrm{DM}} + T_{\mu\nu}^\Theta + T_{\mu\nu}^b) = 0`$, $`c_T = c`$, and geodesic transfer $`Q_\nu = Q u_\nu`$.
- **Gate 2 — Horizon-Condensation Cosmology & Stage-2 Bayesian MCMC (`macro/cosmo_model_v.py`, `macro/desi_confrontation.py`, `scripts/run_stage2_camb_mcmc_and_qutrit.py`):** Zero-extra-parameter anchor $`\xi_0 \equiv 1 - n_s = 0.03701147`$ tested across 18 joint observables (`DESI DR2` BAO, `Planck PR4`, `DES Year 6`, `ACT DR6 + Planck NPIPE` CMB lensing). Unconstrained 4-parameter MCMC yields $`\xi_0 = 0.0347 \pm 0.0143`$ ($`+0.16\sigma`$ agreement with $`1 - n_s`$; $`\Delta\chi^2 = \Delta\mathrm{AIC} = +3.95`$ over flat $`\Lambda\mathrm{CDM}`$; $`\Delta\mathrm{BIC} = +2.88`$ over free-$`\xi_0`$; blind `SDSS/eBOSS DR16` RSD $`\chi^2_{\mathrm{RSD}} = 6.29`$ vs $`6.20`$).
- **Gate 3 — Spaceborne $`^{229}\mathrm{Th}`$ Nuclear-Clock Screening (`local/screening_bvp.py`, `local/nuclear_clock.py`):** Spherical `PREM` + `NRLMSISE` boundary-value solver coupled to Bouley et al. (2026) alloy dilaton charges predicts an unscreening transition at $`h_{\mathrm{unscreen}} = 91.3\text{–}94.9\text{ km}`$ and a coupling-free orbital jump invariant $`J_{\mathrm{MEO/LEO}} = 39.85\text{–}40.38`$ (MEO shift $`\le 8.84 \times 10^{-19}`$).
- **Gate 4 — Open-Quantum Dynamics & Qutrit Hardware Discriminator (`micro/open_quantum.py`):** Reproduces the 10-qubit superconducting analog-horizon fidelity of Shi et al. (2023) and establishes the non-Markovian qutrit-to-qubit modular offset ratio $`\Theta_{\mathrm{Re}}(3^{N_E})/\Theta_{\mathrm{Re}}(2^{N_E}) = \ln 2 / \ln 3 = 0.63092975`$.
- **Gate 5 — Prime Gauge Anchors & 2-Loop SM RG (`particles/gauge_couplings.py`):** Parameter-free electroweak scale $`v_0 = 6\bar{M}_{\mathrm{Pl}} 5^{-24} = 245.147686\text{ GeV}`$ and $`\mu_{\mathrm{EW}}^{(0)} = 60\bar{M}_{\mathrm{Pl}} 5^{-24} = 2451.476863\text{ GeV}`$ reproduce $`\sin^2\hat{\theta}_W(M_Z)`$, $`\alpha_3(M_Z)`$, $`\alpha_2^{-1}(M_Z)`$, and $`\alpha_{\mathrm{EM}}^{-1}(M_Z)`$ within $`0.13\sigma\text{–}1.05\sigma`$.

### Track C — Exploratory Extensions & Explicit Open Boundaries (Tier III)
- **Neutrino Seesaw & Vacuum Floor (`particles/yukawa_matrix.py`):** Coupled 1-loop Weinberg-operator RGE ($`R_W = 0.77799`$) with $`m_{\nu 1} \equiv \rho_{\Theta 0}^{1/4} = 2.2557\text{ meV}`$ and $`y_{\nu 3}(M_R) = 1 + (1 - n_s)`$ yields $`\Delta m_{31}^2 = 2.5266 \times 10^{-3}\text{ eV}^2`$ ($`+0.65\sigma`$ vs NuFIT 6.0) and $`\sum m_\nu = 0.0615\text{ eV}`$.
- **Primordial Freeze-Out & Scattering Operator (`exploratory/extensions.py`):** Evaluates $`n_s = 0.962989`$, $`r = 0.00400`$ across $`\Delta S_{7\to 5}`$, and verifies Lax–Phillips modular scattering identities (`is_deductive_rh_proof = False` strictly enforced).
- **Explicit Open Analytical Boundaries:** Continuum QFT derivation of the gauge-threshold ordering from characteristic-$`p`$ capacities, Euclidean instanton determinant normalization of $`\lvert\mathrm{SL}_2(\mathbb{F}_2)\rvert = 6`$, full $`3\times 3`$ CKM/PMNS off-diagonal modular forms, and Stage-3 raw `clik` + `DES Y6 3x2pt` low-$`\ell`$ ISW Boltzmann likelihoods remain open problems documented in Section 7.2 of the manuscript.

---

## Repository Structure

```text
zero_eq_theta/
├── paper/                              # Official v2.9 LaTeX/Markdown manuscript (file names kept from v2.9.0), PDF, and English figures
│   ├── main.tex
│   ├── PAPER_PREPRINT_v2.9.0_OFFICIAL_EN.pdf
│   ├── PAPER_PREPRINT_v2.9.0_OFFICIAL_EN.md
│   ├── fig1_stage2_mcmc_qutrit.png
│   └── fig2_v290_synthesis_matrix.png
├── figures/social/                     # One-panel summary figure (ground vs. orbit Th-229 clock prediction)
├── docs/
│   └── VERIFICATION_REPORT_v2.9.md     # Environment manifest & full pytest verification log
├── src/zero_eq_theta/                  # Core Python package
│   ├── core/                           # Axioms, Lie-Lazard algebra, primes, SI/CODATA units, Theorems 1-6
│   ├── macro/                          # Master action, Model V ODEs, CAMB/DESI DR2 confrontation, MCMC
│   ├── local/                          # Spherical p=7 symmetron BVP & spaceborne Th-229 nuclear clock
│   ├── micro/                          # Tripartite Lindblad dynamics, qutrit ratio, & quantum toy models
│   ├── particles/                      # 2-loop SM gauge RG & Weinberg-operator neutrino seesaw
│   ├── exploratory/                    # Freeze-out inflation & modular scattering operator checks
│   └── audit/                          # 18-pillar observational confrontation matrix
├── tests/                              # Automated pytest verification suite
├── scripts/                            # Stage-2 MCMC & publication figure reproduction scripts
├── notebooks/                          # Clean English Jupyter reproducibility notebook
├── results/                            # Reference JSON outputs from the verification pipelines
├── .zenodo.json                        # CERN Zenodo automated DOI metadata
├── CHANGELOG.md                        # Version history (v2.9.0 → v2.9.1 errata)
├── CITATION.cff                        # GitHub Citation File Format (v1.2.0)
├── LICENSE                             # MIT License (software source code)
├── LICENSE-DOCS                        # CC BY 4.0 License (manuscript, documentation, figures)
└── pyproject.toml                      # Python build & dependency specification
```

---

## Quick-Start Reproducibility

Requires **Python >= 3.11**.

```bash
# 1. Install package and dependencies in editable mode
pip install -e .

# 2. Run the complete automated verification suite
pytest -v

# 3. Regenerate the 18-pillar synthesis JSON and Figure 2
python3 scripts/run_v290_grand_synthesis.py

# 4. Regenerate the 12,000-evaluation Stage-2 CAMB-MCMC JSON and Figure 1 (~40s)
python3 scripts/run_stage2_camb_mcmc_and_qutrit.py

# 5. Recompile the LaTeX manuscript (inside paper/)
pdflatex -interaction=nonstopmode -output-directory=paper paper/main.tex
pdflatex -interaction=nonstopmode -output-directory=paper paper/main.tex
```

See [`docs/VERIFICATION_REPORT_v2.9.md`](./docs/VERIFICATION_REPORT_v2.9.md) for exact package versions and full test execution logs.

---

## Dual-License Policy

- **Software Source Code** (`src/`, `tests/`, `scripts/`, `notebooks/`, `pyproject.toml`): Licensed under the **MIT License** — see [`LICENSE`](./LICENSE).
- **Academic Manuscript, Documentation & Figures** (`paper/`, `docs/`, `README.md`): Licensed under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)** — see [`LICENSE-DOCS`](./LICENSE-DOCS).

---

## Citation

Permanently archived on CERN Zenodo. Please cite the **Concept DOI** [`10.5281/zenodo.24689365`](https://doi.org/10.5281/zenodo.24689365), which always resolves to the latest version (version DOIs — v2.9.1: [`10.5281/zenodo.24697977`](https://doi.org/10.5281/zenodo.24697977), v2.9.0: [`10.5281/zenodo.24689366`](https://doi.org/10.5281/zenodo.24689366); see [`CHANGELOG.md`](./CHANGELOG.md) for version history):

```bibtex
@software{rieu_2026_zero_eq_theta,
  author       = {Rieu, Jaehoon},
  title        = {{0 = Theta (zero\_eq\_theta): Finite-Window Complex Offset Algebra, Covariant Horizon-Matter Cosmology, Spaceborne Th-229 Screening, and Prime Gauge Anchors}},
  year         = {2026},
  month        = nov,
  version      = {2.9.1},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24689365},
  url          = {https://doi.org/10.5281/zenodo.24689365},
  note         = {GitHub repository: https://github.com/Jaerieu/zero\_eq\_theta. ORCID: 0009-0004-2111-918X. Dual-licensed under MIT (code) and CC BY 4.0 (manuscript and documentation).}
}
```
