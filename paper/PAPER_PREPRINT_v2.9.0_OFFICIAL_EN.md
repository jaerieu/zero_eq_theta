# Finite-Window Modular Algebras, Prime Gauge Capacities, and Horizon Condensation: Deductive Foundations and Multi-Scale Observational Tests of the $`0 = \Theta`$ Framework

**Author**: Jaehoon Rieu ([ORCID: 0009-0004-2111-918X](https://orcid.org/0009-0004-2111-918X))  
**Manuscript Version**: `v2.9.1` (errata revision of `v2.9.0`)  
**Subject Classifications**: `gr-qc` (Primary) · `astro-ph.CO` · `quant-ph` · `hep-ph` · `hep-th`  
**License**: Manuscript & Figures under [CC BY 4.0](../LICENSE-DOCS) · Software Suite (`zero_eq_theta v2.9.1`) under [MIT License](../LICENSE)

---

## Abstract

We present a self-contained mathematical formulation, explicit epistemic stratification, and multi-scale empirical confrontation of the Complex Finite-Window Offset framework ($`0 = \Theta`$) as a testable theoretical proposal. Starting from the premise that any physically realizable observer probes a finite-Schmidt-rank projection ($`\Omega \in \mathbb{N}_{\ge 2}`$) of a globally pure tripartite Hilbert space $`\mathcal{H}_{\mathrm{total}} = \mathcal{H}_S \otimes \mathcal{H}_E \otimes \mathcal{H}_{\mathrm{hor}}`$ with strictly vanishing direct system-horizon coupling ($`V_{S,\mathrm{hor}} \equiv 0`$), we establish six machine-verified deductive theorems (`SymPy` symbolic algebra and `Microsoft Z3` formal satisfiability modulo theories). First, under the KMS thermal and bounded-below observer-clock conditions of relativistic crossed-product algebras, projecting onto a finite-rank window subalgebra of effective dimension $`\Omega \ge 2`$ ($`\mathrm{Tr}_{\mathrm{II}_1}(I_\Omega) = 1`$, $`S_{\max}(\Omega) = \ln\Omega`$) yields exact logarithmic capacity elasticity $`d\ln S_{\max} / d\ln\Omega \equiv (\ln\Omega)^{-1} \equiv \Theta_{\mathrm{Re}}(\Omega)`$. Second, Lie's invariant one-form integration on $`F_\kappa(x,y) = x + y + \kappa xy`$ together with unital semiring isomorphism ($`\varphi_\kappa(1_\kappa) = 1`$) uniquely forces $`\varphi_\kappa(x) = \kappa^{-1}\ln(1 + \kappa x)`$, the $`m`$-fold endomorphism $`\lbrack m\rbrack_\kappa(x) = ((1+\kappa x)^m - 1)/\kappa`$, and distributive product $`x \otimes_\kappa y`$, eliminating linear $`\mathcal{O}(x)`$ terms in two-leg couplings $`x \otimes_\kappa x`$. Third, exact cardinality $`\lvert\mathfrak{sl}_p(\mathbb{F}_p)\rvert = p^{p^2 - 1}`$ fixes $`S_{\mathrm{adj}}(p) = (p^2 - 1)\ln p`$, selecting $`p \in \{2, 3, 5\}`$ below a postulated waveguide ceiling $`S_{\mathrm{ceiling}} \simeq 57`$ while rendering $`p = 7`$ evanescent with $`m_{\mathrm{vac}} = \sqrt{2}\bar{M}_{\mathrm{Pl}} 7^{-48} = 9.383519 \times 10^{-14}\text{ eV}`$ ($`\lambda_{\mathrm{vac}} = 2102.91\text{ km}`$). Fourth, tree-level Weyl conformal invariance of the Maxwell action holds uniquely in $`D = 4`$ ($`d_e^{(2)}\rvert_{\mathrm{conf,tree}} \equiv 0`$, leaving QED trace-anomaly loops suppressed by $`\mathcal{O}(\alpha_{\mathrm{EM}}/\pi)`$) while proper-time Lagrange enforcement generates pressureless geodesic cold dark matter. Fifth, $`\mathrm{SL}_2(\mathbb{F}_2) \cong S_3`$ ($`\lvert\mathrm{SL}_2(\mathbb{F}_2)\rvert = 6`$) acts faithfully on $`\mathbb{P}^1(\mathbb{F}_2)`$ and enforces $`Q \equiv 2/3`$ under singlet-doublet norm equipartition; combined with parameter-free prime-capacity correspondence postulates, $`v_0 = 6\bar{M}_{\mathrm{Pl}} 5^{-24} = 245.147686\text{ GeV}`$ and $`\mu_{\mathrm{EW}}^{(0)} = 60\bar{M}_{\mathrm{Pl}} 5^{-24} = 2451.476863\text{ GeV}`$ reproduce all four Standard Model gauge couplings at $`M_Z`$ within $`0.13\sigma\text{–}1.05\sigma`$. Sixth, given planetary bulk screening at Earth's surface ($`\lambda_{\mathrm{eff,crust}} \approx 197\text{ m} \ll R_\oplus`$), Poincaré–Friedrichs coercivity across the infinite-dimensional Sobolev space $`H_0^1(\mathcal{V}_{\mathrm{lab}})`$ ($`L_{\mathrm{crit}} = \pi\hbar c / \mu_7 = 9343.0\text{ km}`$) forbids interior tachyonic unscreening inside all terrestrial laboratory vacuum chambers ($`\chi \equiv 0`$ in the Dirichlet limit), while thin spacecraft hulls ($`d_{\mathrm{wall}} \sim 1\text{ cm} \ll \lambda_{\mathrm{eff,wall}} \approx 115\text{–}153\text{ m}`$) remain transparent in orbit. Introducing the zero-parameter UV–IR horizon relaxation conjecture $`\xi_0 \equiv 1 - n_s = 0.03701147`$, a 12,000-evaluation `CAMB`-interpolated Bayesian `emcee` MCMC analysis across `DESI DR2` BAO, `Planck PR4`, `DES Year 6`, and `ACT DR6 + Planck NPIPE` CMB lensing (18 observables) yields an unconstrained posterior $`\xi_0 = 0.0347 \pm 0.0143`$ matching $`1 - n_s`$ at $`+0.16\sigma`$ while placing $`\xi_0 = 0`$ in $`2.42\sigma`$ marginalized posterior tension ($`\Delta\chi^2 = \Delta\mathrm{AIC} = +3.95`$ vs $`\Lambda\mathrm{CDM}`$; $`\Delta\mathrm{BIC} = +2.88`$ vs free-$`\xi_0`$), and blind confrontation with six `SDSS/eBOSS DR16` $`f\sigma_8(z)`$ bins yields $`\chi^2_{\mathrm{RSD}} = 6.29`$ (versus $`\Lambda\mathrm{CDM}`$'s $`6.20`$). Across an 18-pillar cross-validation matrix and five numerical consistency benchmarks, the proposal yields falsifiable targets for next-generation spaceborne $`^{229}\mathrm{Th}`$ nuclear clocks ($`J_{\mathrm{MEO/LEO}} = 39.85\text{–}40.38`$), superconducting qutrit processors ($`\ln 2 / \ln 3 = 0.63092975`$), `JUNO`, and intermediate-mass black hole superradiance.

---

## I. Introduction

Contemporary fundamental physics faces a triad of structural tensions spanning ultraviolet quantum field theory, precision cosmology, and local tests of fundamental symmetries:

1. **Ultraviolet-Infrared Vacuum & Entanglement Divergences**: Local algebras of observables in continuum relativistic quantum field theory (QFT) are von Neumann factors of Type $`\mathrm{III}_1`$, lacking a finite trace or well-defined subsystem entanglement entropy without ad-hoc cutoffs, and overpredicting the gravitating vacuum energy density by $`\sim 10^{118}\text{–}10^{120}`$ relative to late-time cosmic acceleration [1, 2].
2. **Late-Time Cosmological Discordance**: Joint analyses of baryon acoustic oscillations (`DESI DR2` [3]), cosmic microwave background anisotropies (`Planck PR4` [4], `ACT DR6` [5], `SPT-3G` [6]), uncalibrated Type Ia supernovae (`Pantheon+`, `Union3`, `DES-SN5YR`), and weak lensing surveys (`DES Year 6` [7], `KiDS-Legacy` [8]) exhibit persistent tensions in apparent dark energy evolution $`w(z)`$ and low-redshift structure amplitude $`S_8`$ when interpreted strictly within flat $`\Lambda\mathrm{CDM}`$, while high-redshift `ACT DR6 + Planck NPIPE` CMB lensing ($`z \sim 0.5\text{–}5`$) shows no linear-scale suppression ($`S_8^{\mathrm{CMBL}} = 0.813 \pm 0.018`$ [9]).
3. **Screening & Gauge-Hierarchy Bottlenecks**: Supersymmetric and Peccei–Quinn axion extensions remain undetected at `LHC Run 3` and precision electric dipole moment (`EDM`) experiments [10, 11], while conventional dark-energy scalar screening models such as standard symmetrons face both the Wang–Hui–Khoury self-acceleration no-go theorem [12] and stringent laboratory exclusions from ultracold-neutron gravity resonance spectroscopy (`qBOUNCE` [13]).

When evaluating a theoretical framework whose foundational premises depart from standard continuum $`\Lambda\mathrm{CDM} + \mathrm{SM}`$, two methodological safeguards are mandatory. First, observational datasets reduced under hidden $`\Lambda\mathrm{CDM}`$ priors (such as composite inflation constraints forcing constant $`\Lambda`$ at late times, or weak-lensing summaries conflating early-time and present-day matter fractions) must be audited symmetrically under both sets of premises [14]. Second, numerical approximations locked at two or three significant digits must be replaced by exact closed-form International System (`2019 SI`), `CODATA 2022`, `IAU 2015`, and `PDG 2025` derivations coupled to high-precision differential solvers so that rounding artifacts never masquerade as physical agreement or tension.

---

## II. Axiomatic Premise and Six Machine-Verified Deductive Theorems

### A. Global Balance Axiom, Complex Window Offset $`\Theta`$, and Tripartite Purification

Consider a globally closed, pure quantum universe $`\lvert\Psi_{\mathrm{univ}}\rangle \in \mathcal{H}_{\mathrm{total}}`$ satisfying global zero-offset Modular Balance ($`0 = \Theta_{\mathrm{total}}`$). Any physical observer equipped with bounded operational resources accesses only a finite-Schmidt-rank window $`\Omega \in \mathbb{N}_{\ge 2}`$ under ultraviolet modular projection $`P_\Omega`$, inducing the tripartite factorization and causal lower-half-plane complex finite-window offset:

**Eq. (1) — Tripartite Hilbert-Space Factorization & Complex Window Offset:**

```math
\begin{aligned}
\mathcal{H}_{\mathrm{total}} &= \mathcal{H}_S \otimes \mathcal{H}_E \otimes \mathcal{H}_{\mathrm{hor}}, \qquad V_{S,\mathrm{hor}} \equiv 0, \\
\Theta(\Omega) &\equiv \Theta_{\mathrm{Re}}(\Omega) - i\,\gamma(\Omega) = \frac{1}{\ln\Omega} - i\,\gamma(\Omega), \qquad \gamma(\Omega) \ge 0.
\end{aligned}
```

Here $`\mathcal{H}_S`$ is the local probe, $`\mathcal{H}_E`$ is the accessible environment mediating interactions, and $`\mathcal{H}_{\mathrm{hor}}`$ encodes unobservable beyond-window degrees of freedom across causal or ultraviolet horizons. For the global pure state ($`\Omega \to \infty`$, $`\gamma \to 0`$), $`\Theta_{\mathrm{total}} = 0`$; for any finite observer window ($`\Omega < \infty`$), tracing over $`\mathcal{H}_{\mathrm{hor}}`$ induces a positive modular capacity offset $`\Theta_{\mathrm{Re}}(\Omega) = (\ln\Omega)^{-1} > 0`$ (which generates unitary modular phase shifts $`\exp(-i\omega_{\mathrm{ref}}\Theta_{\mathrm{Re}}(\Omega) t)`$ along local equipotentials), a non-negative dissipative horizon leakage rate $`-\mathrm{Im}\,\Theta(\Omega) = \gamma(\Omega) \ge 0`$ governing open-system Lindblad irreversibility, and a macroscopic horizon vacuum tension $`\rho_\Theta \equiv \Lambda(\varphi)`$ on the cosmological static patch.

### B. Six Deductive Mathematical Theorems

All six theorems below are verified symbolically via `SymPy` and formally via `Microsoft Z3` SMT polynomial/integer solvers in `core/deductive_theorems.py`. Conditional physical bridges linking these mathematical theorems to continuum field dynamics are explicitly stratified in Section VII.B.

**Theorem 1 (Type $`\mathrm{III}_1 \to \mathrm{II}_1`$ Observer-Clock Entropy Elasticity Identity).** *Under the relativistic crossed-product hypotheses of Chandrasekaran, Longo, Penington, and Witten [1] and Fewster et al. [2]—specifically, adjoining a quantum reference clock with bounded-below energy spectrum coupled to the modular Hamiltonian of a local QFT algebra in a KMS state—the gauge-invariant observable algebra reduces from Type $`\mathrm{III}_1`$ to Type $`\mathrm{II}`$ with a faithful normal trace. Restricting to an operationally accessible finite-Schmidt-rank window projection $`P_\Omega \mathcal{A}_{\mathrm{II}_1} P_\Omega`$ of effective dimension $`\Omega \ge 2`$ with normalized trace $`\mathrm{Tr}_{\mathrm{II}_1}(I_\Omega) = \Omega^{-1}\mathrm{Tr}(I_\Omega) \equiv 1`$ and maximal von Neumann entropy $`S_{\max}(\Omega) = \ln\Omega`$, the dimensionless logarithmic capacity elasticity is identically:*

**Eq. (2) — Logarithmic Capacity Elasticity Identity:**

```math
\mathcal{E}_S(\Omega) \equiv \frac{d\ln S_{\max}(\Omega)}{d\ln\Omega} = \frac{\Omega}{S_{\max}(\Omega)}\frac{d S_{\max}(\Omega)}{d\Omega} \equiv \frac{1}{\ln\Omega} \equiv \Theta_{\mathrm{Re}}(\Omega).
```

*Proof.* Substituting $`S_{\max}(\Omega) = \ln\Omega`$ gives $`\Omega \cdot (\Omega^{-1}) / \ln\Omega = (\ln\Omega)^{-1}`$ identically for all $`\Omega > 1`$, with zero adjustable constants. $`\square`$

**Theorem 2 (Lie–Lazard Unital Formal-Group Semiring Uniqueness).** *Let non-extensive boundary capacities compose via the associative, commutative bilinear formal group law $`F_\kappa(x, y) \equiv x \oplus_\kappa y = x + y + \kappa x y`$ ($`\kappa > 0`$) on $`(-1/\kappa, \infty)`$ with additive identity $`0`$. Integrating Lie's unique invariant differential one-form $`\omega(x) = dx / \lbrack \partial_y F_\kappa(x, y)\rvert_{y=0} \rbrack = dx / (1 + \kappa x)`$ subject to $`\varphi_\kappa(0) = 0`$ and $`\varphi_\kappa'(0) = 1`$ uniquely yields the group isomorphism $`\varphi_\kappa(x) = \kappa^{-1}\ln(1 + \kappa x)`$ and the $`m`$-fold formal-group endomorphism $`\lbrack m\rbrack_\kappa(x) \equiv \varphi_\kappa^{-1}(m\,\varphi_\kappa(x)) = ((1 + \kappa x)^m - 1)/\kappa`$. Requiring $`(( -1/\kappa, \infty ), \oplus_\kappa, \otimes_\kappa)`$ to form a unital commutative semiring isomorphic to $`(\mathbb{R}, +, \cdot)`$ via $`\varphi_\kappa`$—with multiplicative identity $`1_\kappa = \varphi_\kappa^{-1}(1) = (e^\kappa - 1)/\kappa`$ and exact distributivity $`x \otimes_\kappa (y \oplus_\kappa z) = (x \otimes_\kappa y) \oplus_\kappa (x \otimes_\kappa z)`$—uniquely determines the deformed product:*

**Eq. (3) — Unique Unital Distributive Formal-Group Product:**

```math
\begin{aligned}
x \otimes_\kappa y &= \varphi_\kappa^{-1}\!\left(\varphi_\kappa(x)\,\varphi_\kappa(y)\right) = \frac{\exp\!\left(\kappa^{-1}\ln(1 + \kappa x)\ln(1 + \kappa y)\right) - 1}{\kappa} \\
&= xy + \frac{\kappa}{2}\left(x^2 y^2 - x^2 y - x y^2\right) + \mathcal{O}(\kappa^2),
\end{aligned}
```

*for which any two-leg self-coupling $`x \otimes_\kappa x`$ entering an interaction vertex has identically vanishing linear $`\mathcal{O}(x^1)`$ derivative: $`\frac{d}{dx}(x \otimes_\kappa x)\rvert_{x=0} \equiv 0`$.* $`\square`$

**Theorem 3 (Prime Galois Lie Algebra Capacity & Integer Cutoff).** *Over the prime finite field $`\mathbb{F}_p`$, the traceless matrix Lie algebra $`\mathfrak{sl}_p(\mathbb{F}_p) = \{M \in M_p(\mathbb{F}_p) : \mathrm{Tr}(M) \equiv 0 \pmod p\}`$ has exact cardinality $`\Omega_{\mathrm{adj}}(p) = p^{p^2 - 1}`$ (verified by exhaustive matrix enumeration $`\lvert\mathfrak{sl}_2(\mathbb{F}_2)\rvert = 8`$, $`\lvert\mathfrak{sl}_3(\mathbb{F}_3)\rvert = 6561`$, and rank-nullity for all primes $`p`$), defining the parameter-free adjoint entropy capacity:*

**Eq. (4) — Prime Adjoint Entropy Capacity:**

```math
S_{\mathrm{adj}}(p) = \ln\lvert\mathfrak{sl}_p(\mathbb{F}_p)\rvert = (p^2 - 1)\ln p.
```

*Furthermore, imposing the integer rank bound $`\dim\mathfrak{sl}_p = p^2 - 1 \le 24`$ (corresponding to a postulated waveguide ceiling $`S_{\mathrm{ceiling}} \simeq 57`$, Tier II) is formally `UNSAT` in `Z3` for all integers $`p \ge 7`$, uniquely selecting $`p \in \{2, 3, 5\}`$ ($`S_1 = 3\ln 2 \approx 2.07944`$, $`S_2 = 8\ln 3 \approx 8.78890`$, $`S_3 = 24\ln 5 \approx 38.62651`$) and identifying $`p_4 = 7`$ ($`S_4 = 48\ln 7 \approx 93.40369`$) as the lowest mode above the bound.* $`\square`$

**Theorem 4 (Four-Dimensional Classical Maxwell Conformal Uniqueness & Geodesic Clock Dust).** *Under a Jordan-frame conformal metric rescaling $`\tilde{g}_{\mu\nu} = A_b^2(\chi) g_{\mu\nu}`$ in $`D`$ spacetime dimensions, the classical gauge-invariant Maxwell Lagrangian density transforms as:*

**Eq. (5) — Conformal Scaling of the Classical Maxwell Density:**

```math
\sqrt{-\tilde{g}}\,\tilde{g}^{\mu\alpha}\tilde{g}^{\nu\beta} F_{\mu\nu} F_{\alpha\beta} = A_b^{D - 4}(\chi)\sqrt{-g}\,g^{\mu\alpha} g^{\nu\beta} F_{\mu\nu} F_{\alpha\beta},
```

*whose tree-level metric $`\chi`$-variation vanishes identically if and only if $`D = 4`$ ($`d_e^{(2)}\rvert_{\mathrm{conf,tree}} \equiv 0`$; quantum QED trace-anomaly loops enter only at $`\mathcal{O}(\alpha_{\mathrm{EM}}/\pi)`$ suppression [15], while direct prime-capacity modulation $`S_k(\chi)`$ is explicitly retained and constrained in Section IV). Simultaneously, enforcing unit timelike clock-gradient normalization $`g^{\mu\nu}\partial_\mu\varphi\,\partial_\nu\varphi = -1`$ via Lagrange multiplier $`\rho_{\mathrm{DM}}/2`$ in the unimodular/clock action [16, 17] deductively yields a pressureless ($`w_{\mathrm{DM}} \equiv 0`$, $`c_{s,\mathrm{DM}}^2 \equiv 0`$), strictly geodesic ($`u^\nu\nabla_\nu u^\mu \equiv 0`$) cold dark matter fluid.* $`\square`$

**Theorem 5 (Modular Group $`\mathrm{SL}_2(\mathbb{F}_2) \cong S_3`$ Triality & Sufficient Koide $`2/3`$ Equipartition).** *The invertible group over $`\mathbb{F}_2`$ has exact order $`\lvert\mathrm{GL}_2(\mathbb{F}_2)\rvert = \lvert\mathrm{SL}_2(\mathbb{F}_2)\rvert = (2^2 - 1)(2^2 - 2) = 6 = p_1 p_2`$ and acts faithfully as $`S_3`$ on the three projective lines $`\mathbb{P}^1(\mathbb{F}_2) = \{[1:0], [0:1], [1:1]\}`$. Parameterizing any positive triplet $`\mathbf{3}_{S_3} = \mathbf{1} \oplus \mathbf{2}`$ via $`\sqrt{m_k} = u_0 + \sqrt{2}\lbrack u_1\cos(2\pi k/3) + u_2\sin(2\pi k/3)\rbrack`$ ($`k \in \{0, 1, 2\}`$), singlet-doublet norm equipartition ($`u_1^2 + u_2^2 = u_0^2`$) is an exact algebraic condition (`UNSAT` for any counterexample in `Z3`) yielding identically:*

**Eq. (6) — Exact Koide Rational Identity under $`S_3`$ Norm Equipartition:**

```math
\begin{aligned}
Q &\equiv \frac{m_0 + m_1 + m_2}{\left(\sqrt{m_0} + \sqrt{m_1} + \sqrt{m_2}\right)^2} \\
&= \frac{3u_0^2 + 3\left(u_1^2 + u_2^2\right)}{9u_0^2} = \frac{6u_0^2}{9u_0^2} \equiv \frac{2}{3},
\end{aligned}
```

*for every doublet phase angle $`\theta`$ (fixing the invariant $`Q`$ while leaving individual mass ratios to the phase $`\theta`$, Tier III).* $`\square`$

**Theorem 6 (Continuum Sobolev $`H_0^1`$ Helmholtz–Dirichlet Vacuum-Chamber Screening Theorem).** *Let $`\mathcal{V}_{\mathrm{lab}} \subset \mathbb{R}^3`$ be any bounded terrestrial laboratory vacuum cavity of diameter $`L_{\mathrm{lab}} \le 100\text{ m}`$ with interior symmetron potential $`V_{\mathrm{sym}}(\chi) = -\frac{1}{2}\mu_7^2\chi^2 + \frac{\lambda_\chi}{4}\chi^4`$ ($`\lambda_\chi > 0`$, $`\mu_7 = \bar{M}_{\mathrm{Pl}} 7^{-48} = 6.635150 \times 10^{-14}\text{ eV}`$). At Earth's surface, macroscopic planetary crust and atmosphere ($`R_\oplus = 6371\text{ km} \gg \lambda_{\mathrm{eff,crust}} \approx 197.2\text{ m}`$ at $`M_{\mathrm{sym}}/\bar{M}_{\mathrm{Pl}} = 1.4\times 10^{-9}`$) screen the ambient boundary value to $`\chi_{\mathrm{amb}}(0)/v_\chi = 3.10 \times 10^{-5} \approx 0`$ (whereas thin $`d_{\mathrm{wall}} \sim 1\text{ cm}`$ metal walls alone have $`\lambda_{\mathrm{eff,wall}} \approx 115\text{–}153\text{ m} \gg d_{\mathrm{wall}}`$). In the homogeneous Dirichlet limit $`\chi\rvert_{\partial\mathcal{V}_{\mathrm{lab}}} = 0`$, the Poincaré–Friedrichs inequality on the infinite-dimensional Sobolev space $`H_0^1(\mathcal{V}_{\mathrm{lab}})`$ gives $`\lVert\nabla\chi\rVert_{L^2}^2 \ge k_1^2\lVert\chi\rVert_{L^2}^2`$ with $`k_1 \ge \pi / L_{\mathrm{lab}}`$. Because the critical instability diameter is:*

**Eq. (7) — Continuum Sobolev Coercivity & Critical Instability Diameter:**

```math
\begin{aligned}
L_{\mathrm{crit}} &\equiv \frac{\pi \hbar c}{\mu_7} = 9342.98\text{ km} \gg L_{\mathrm{lab}}, \\
\mathcal{F}\lbrack\chi\rbrack &= \int_{\mathcal{V}_{\mathrm{lab}}}\!\left(\frac{1}{2}\lvert\nabla\chi\rvert^2 - \frac{1}{2}\mu_7^2\chi^2 + \frac{\lambda_\chi}{4}\chi^4\right)d^3x \ge \frac{1}{2}\left(k_1^2 - \mu_7^2\right)\lVert\chi\rVert_{L^2}^2 + \frac{\lambda_\chi}{4}\lVert\chi\rVert_{L^4}^4,
\end{aligned}
```

*every cavity with $`L_{\mathrm{lab}} < L_{\mathrm{crit}}`$ satisfies $`k_1^2 - \mu_7^2 > 0`$ ($`k_1^2 / \mu_7^2 > 8.7 \times 10^9`$, and `9.70e16` for `qBOUNCE`'s $`3\text{ cm}`$ cavity), rendering $`\mathcal{F}\lbrack\chi\rbrack`$ strictly positive-definite on $`H_0^1(\mathcal{V}_{\mathrm{lab}}) \setminus \{0\}`$. Pairing the weak Euler–Lagrange equation $`-\nabla^2\chi - \mu_7^2\chi + \lambda_\chi\chi^3 = 0`$ with $`\chi \in H_0^1(\mathcal{V}_{\mathrm{lab}})`$ yields $`(k_1^2 - \mu_7^2)\lVert\chi\rVert_{L^2}^2 + \lambda_\chi\lVert\chi\rVert_{L^4}^4 \le 0`$, proving that $`\chi(\mathbf{x}) \equiv 0`$ is the unique global energy minimizer and unique weak solution of the continuum nonlinear PDE (`Z3` verified), and forbidding interior tachyonic bubble nucleation ($`\lvert\chi - \chi_{\mathrm{amb}}(0)\rvert/\chi_{\mathrm{amb}}(0) \lesssim (\mu_7 L_{\mathrm{lab}})^2 < 10^{-10}`$ for the exact inhomogeneous planetary boundary value).* $`\square`$

---

## III. Covariant Action, UV–IR Horizon Duality, and Stage-2 Bayesian MCMC Confrontation

### A. Unified Master Action, Horizon Constitutive Law, and Apparent Phantom Crossing

The macroscopic gravitational, clock-dust, symmetron, and visible-matter sectors follow from the single covariant action:

**Eq. (8) — Unified Covariant Master Action:**

```math
\begin{aligned}
S_{\mathrm{total}} &= \int d^4x\sqrt{-g}\left\lbrack \frac{\bar{M}_{\mathrm{Pl}}^2}{2}R - \Lambda(\varphi) - \frac{\rho_{\mathrm{DM}}}{2}\left(g^{\mu\nu}\partial_\mu\varphi\,\partial_\nu\varphi + 1\right) \right. \\
&\qquad \left. - \frac{1}{2}g^{\mu\nu}\partial_\mu\chi\,\partial_\nu\chi - V_{\mathrm{sym}}(\chi)\right\rbrack + S_{\mathrm{SM}}\!\left\lbrack A_b^2(\chi)g_{\mu\nu}, \psi_m; S_k(\chi)\right\rbrack,
\end{aligned}
```

with four-velocity $`u_\mu = -\partial_\mu\varphi`$ ($`u_\mu u^\mu = -1`$), intrinsic vacuum equation of state $`w_{\mathrm{intr}} \equiv -1`$, gravitational-wave speed excess $`\alpha_T \equiv 0`$, and total Bianchi conservation $`\nabla^\mu(T_{\mu\nu}^{\mathrm{DM}} + T_{\mu\nu}^{\Theta} + T_{\mu\nu}^b) = 0`$. Varying Eq. (8) with respect to the clock field $`\varphi`$ yields the exact covariant continuity relation $`\nabla_\mu(\rho_{\mathrm{DM}} u^\mu) = -u^\mu\nabla_\mu\Lambda(\varphi) \equiv Q`$. Identifying $`\rho_\Theta \equiv \Lambda(\varphi)`$ on a homogeneous FLRW background ($`u^\mu\nabla_\mu = d/dt`$) and adopting the Tier-II second-order de Sitter modular relaxation constitutive law $`\dot{\Lambda} = -3\xi_0 H \Lambda^2 / \rho_{\mathrm{tot}}`$ yields the coupled horizon-condensation system (`Model V`):

**Eq. (9) — Horizon Condensation Continuity & Apparent EOS Reconstruction:**

```math
\begin{aligned}
\dot{\rho}_\Theta &= -Q, \qquad \dot{\rho}_{\mathrm{DM}} + 3H\rho_{\mathrm{DM}} = +Q, \qquad Q = 3\xi_0 H \frac{\rho_\Theta^2}{\rho_{\mathrm{tot}}}, \\
w_{\mathrm{app}}(z) &= \frac{-1}{1 - \Delta_m(z)/\Omega_\Theta(z)}, \qquad \Delta_m(z) \equiv \frac{\left(\Omega_{m,\mathrm{ref}} - f_m(z)\right)(1 + z)^3}{E^2(z)},
\end{aligned}
```

where $`f_m(z) \equiv \rho_m(z)\lbrack(1+z)^3 \rho_{\mathrm{crit},0}\rbrack^{-1}`$ is the comoving matter fraction, which grows monotonically from $`f_m(z_* = 1090) = 0.3041`$ at recombination to $`f_m(0) = \Omega_{m0} = 0.3163`$ today. Equation (9) resolves a subtle sign distinction in apparent dark-energy reconstructions: if an observer knew the true present-day $`\Omega_{m,\mathrm{ref}} = \Omega_{m0}`$, then $`\Delta_m(z) > 0`$ for all $`z > 0`$ and $`w_{\mathrm{app}}(z) \to -1^-`$ from below without crossing $`-1`$. In actual joint `CMB + BAO` fits assuming conserved matter ($`\rho_m \propto a^{-3}`$), however, the `CMB` acoustic peak tightly anchors $`\omega_{bc}`$ at $`z_* = 1090`$, pulling the observer's inferred conserved-matter prior into the strict interval $`f_m(z_*) < \Omega_{m,\mathrm{ref}} < \Omega_{m0}`$ (e.g., $`\Omega_{m,\mathrm{ref}} \approx 0.305`$). Consequently, $`\Delta_m(z) > 0 \implies w_{\mathrm{app}}(z) < -1`$ at $`z > z_{\mathrm{cross}}`$ ($`w_{\mathrm{app}}(1.5) = -1.017`$), crosses $`w_{\mathrm{app}}(z_{\mathrm{cross}}) = -1`$ smoothly where $`f_m(z_{\mathrm{cross}}) = \Omega_{m,\mathrm{ref}}`$ ($`z_{\mathrm{cross}} \approx 0.7`$), and rises above $`-1`$ as $`z \to 0`$ ($`w_{\mathrm{app}}(0) = -0.984 > -1`$) while the physical vacuum retains $`w_{\mathrm{intr}} \equiv -1`$ everywhere.

In synchronous comoving gauge (sub-horizon regime $`k \gg aH`$ with geodesic transfer $`Q_\nu = Q u_\nu`$), baryons ($`\delta_b`$) and newly condensed zero-momentum dark matter ($`\delta_{\mathrm{DM}}`$) obey coupled two-fluid linear growth with continuity-consistent peculiar velocity rate:

**Eq. (10) — Continuity-Consistent Peculiar Velocity Growth Rate:**

```math
f_{\mathrm{vel}}(a) \equiv -\frac{\theta_m}{a H \delta_m} = \frac{(f_m - \Omega_b)\left\lbrack\delta_{\mathrm{DM}}' + \frac{Q}{H\rho_{\mathrm{DM}}}\delta_{\mathrm{DM}}\right\rbrack + \Omega_b \delta_b'}{f_m \delta_m},
```

where primes denote $`d/d\ln a`$. Crucially, the $`+Q/(H\rho_{\mathrm{DM}})`$ continuity term restores $`f_{\mathrm{vel}}(z=0) = 0.5353`$ to within $`1\%`$ of standard $`\Lambda\mathrm{CDM}`$ while suppressing low-redshift galaxy tracer clustering.

### B. UV–IR Horizon Relaxation Duality ($`\xi_0 + n_s = 1`$)

During primordial freeze-out across the $`p = 7 \to p = 5`$ capacity step $`\Delta S_{7\to 5} = 48\ln 7 - 24\ln 5 = 54.777177`$, the horizon-exit spectral tilt and tensor-to-scalar ratio follow the plateau freeze-out relations:

**Eq. (11) — Primordial Freeze-Out Spectral Observables:**

```math
\begin{aligned}
n_s &= 1 - \frac{2}{\Delta S_{7\to 5}} - \frac{3}{2\Delta S_{7\to 5}^2} = 0.96298853, \\
r &= \frac{12}{\Delta S_{7\to 5}^2} = 0.00399928.
\end{aligned}
```

Postulating that the late-time de Sitter modular relaxation rate $`\xi_0`$ equals the primordial horizon departure $`1 - n_s`$ defines **UV–IR Horizon Duality** (Tier II):

**Eq. (12) — Zero-Parameter UV–IR Horizon Duality Conjecture:**

```math
\xi_0 \equiv 1 - n_s = 0.03701147.
```

### C. `CAMB`-Calibrated Boltzmann Confrontation, 12,000-Evaluation Stage-2 Bayesian MCMC, and Redshift Tomography

Evaluating exact `CAMB` linear Boltzmann $`\sigma_8`$ baselines coupled to two-fluid ODE perturbations (`macro/desi_confrontation.py`) at the joint optima across `DESI DR2` (13 BAO observables with full correlation covariance), `Planck PR4` $`3\times 3`$ compressed acoustic peaks $`(\theta_*, \omega_b, \omega_{bc})`$, and `DES Year 6` ($`S_8 = 0.789 \pm 0.012`$), Eq. (12) achieves $`\chi^2_{\mathrm{total}} = 10.8178`$ versus flat $`\Lambda\mathrm{CDM}`$'s $`\chi^2_{\mathrm{total}} = 14.9863`$ ($`\Delta\chi^2 = +4.1685`$, matching the unconstrained 4-parameter optimum $`\xi_0^{\mathrm{best}} = 0.03417`$, $`\chi^2 = 10.8165`$ to within $`\Delta\chi^2 = 0.0013`$).

In our Stage-2 `emcee` affine-invariant ensemble MCMC (`scripts/run_stage2_camb_mcmc_and_qutrit.py`; `12` walkers $`\times`$ `300` steps = `3,600` evaluations each for 3-parameter models and `16` walkers $`\times`$ `300` steps = `4,800` evaluations for 4-parameter free-$`\xi_0`$, totaling `12,000` evaluations and discarding the initial `80` steps to retain `2,640` and `3,520` post-burn samples under uniform priors $`\Omega_{m0} \in \lbrack 0.25, 0.38\rbrack`$, $`h \in \lbrack 0.65, 0.72\rbrack`$, $`\omega_b \in \lbrack 0.0215, 0.0232\rbrack`$, $`\xi_0 \in \lbrack 0, 0.11\rbrack`$, using an 18-node $`3\times 2\times 3`$ fixed-$`(A_s, n_s)`$ `CAMB` $`\sigma_8`$ interpolator coupled to calibrated linear two-fluid growth-response factors $`1 - 0.980\xi_0`$ at $`z=0`$ and $`1 - 0.12\xi_0`$ at $`z \sim 2`$ across all 18 joint observables including `ACT DR6 + Planck NPIPE` CMB lensing $`S_8^{\mathrm{CMBL}} = 0.813 \pm 0.018`$ [9]), we compare three models head-to-head:
- **Zero-Parameter Bridge $`0 = \Theta`$ ($`\xi_0 = 1 - n_s = 0.037011`$, 3 free background parameters)**: Posterior means $`\Omega_{m0} = 0.3163 \pm 0.0028`$, $`H_0 = 68.43 \pm 0.25\text{ km s}^{-1}\text{Mpc}^{-1}`$, $`\omega_b = 0.02226 \pm 0.00010`$, achieving $`\chi^2_{\min} = 11.05`$, $`\mathrm{AIC} = 17.05`$, $`\mathrm{BIC} = 19.72`$ (aligning with `CMB + DESI BAO + JWST TRGB` distance scales rather than raising $`H_0`$ toward local Cepheid `SH0ES` determinations).
- **Flat $`\Lambda\mathrm{CDM}`$ ($`\xi_0 \equiv 0`$, 3 free parameters)**: Posterior means $`\Omega_{m0} = 0.2986 \pm 0.0029`$, $`H_0 = 68.98 \pm 0.26\text{ km s}^{-1}\text{Mpc}^{-1}`$, $`\omega_b = 0.02227 \pm 0.00012`$, $`\chi^2_{\min} = 15.00`$, $`\mathrm{AIC} = 21.00`$, $`\mathrm{BIC} = 23.67`$, disfavored by $`\Delta\chi^2 = \Delta\mathrm{AIC} = \Delta\mathrm{BIC} = +3.95`$.
- **Unconstrained Free-$`\xi_0`$ Model V (4 free parameters)**: The data select a marginalized posterior of $`\xi_0 = 0.0347 \pm 0.0143`$ ($`\chi^2_{\min} = 11.04`$, $`\mathrm{AIC} = 19.04`$, $`\mathrm{BIC} = 22.60`$)—placing our pre-specified zero-parameter value $`\xi_0 = 0.037011`$ within $`+0.16\sigma`$ of the posterior mean while placing $`\xi_0 = 0`$ at $`2.42\sigma`$ marginalized posterior tension within `Model V` ($`\Delta\mathrm{BIC} = +2.88`$ favoring zero-parameter $`0 = \Theta`$ over free-$`\xi_0`$).

![Stage-2 12,000-Evaluation CAMB MCMC Posteriors and 10-12 Qutrit Verification](fig1_stage2_mcmc_qutrit.png)

Furthermore, because $`Q \propto \Omega_\Theta(z)^2`$, condensation activity at the `ACT DR6` CMB lensing kernel peak ($`z = 2.0`$) drops to $`\lbrack\Omega_\Theta(2)/\Omega_\Theta(0)\rbrack^2 = 1.36\%`$ ($`98.6\%`$ turned off), simultaneously yielding $`S_8^{\mathrm{CMBL}}(z \sim 2) = 0.8117`$ ($`-0.07\sigma`$ vs `ACT + Planck NPIPE`), literal $`z = 0`$ $`S_8 = 0.8038`$ ($`-0.59\sigma`$ vs `KiDS-Legacy` $`0.815`$), and diluted low-$`z`$ galaxy tracer $`S_8 = 0.7882`$ ($`-0.07\sigma`$ vs `DES Year 6` $`0.789`$). Crucially, recent `DESI DR2` interacting dark energy analyses with linear couplings ($`Q \propto H\rho_{\mathrm{DE}}`$ or $`Q = \beta H_0\rho_{\mathrm{DE}}`$ [33, 34]) suffer sharp low-redshift $`f\sigma_8(z)`$ suppression at $`z \lesssim 0.8`$ [33]. Blind confrontation of our parameter-free `Model V` ($`\xi_0 = 0.037011`$, Eq. 10) against all six consensus `SDSS/eBOSS DR16` $`f\sigma_8(z)`$ bins spanning $`z \in \lbrack 0.15, 1.48\rbrack`$ [35] yields $`\chi^2_{\mathrm{RSD}} = 6.293`$—statistically indistinguishable from flat $`\Lambda\mathrm{CDM}`$ ($`\chi^2_{\mathrm{RSD}} = 6.201`$, $`\Delta\chi^2 = -0.09`$). Likewise, McDonough and Ferreira [14] showed that the apparent `P-ACT-LB` shift ($`n_s = 0.9743`$) arises from forcing discordant `DESI` BAO into flat $`\Lambda\mathrm{CDM}`$; against pure CMB datasets, Eq. (11) agrees at $`-0.20\sigma`$ (`Planck PR4`), $`-0.48\sigma`$ (`ACT DR6` alone), and $`-0.21\sigma`$ (`Planck + DESI` with evolving dark energy). Joint $`(A_s, \tau)`$ marginalization, full covariant horizon-scale $`\delta Q_\nu`$ perturbation closure across low-multipole ($`\ell < 30`$) Integrated Sachs–Wolfe (`ISW`) $`C_\ell^{TT,TE,EE}`$ spectra, and raw `DES Y6` `3x2pt` correlation likelihoods are scheduled for Stage 3.

---

## IV. Evanescent $`p = 7`$ Symmetron, Next-Generation $`^{229}\mathrm{Th}`$ Orbital Clocks, and Strong-Field Tests

While the bare mass $`\mu_7 = \bar{M}_{\mathrm{Pl}}7^{-48} = 6.635150 \times 10^{-14}\text{ eV}`$ (SSB vacuum mass $`m_{\mathrm{vac}} = \sqrt{2}\mu_7 = 9.383519 \times 10^{-14}\text{ eV}`$, $`\lambda_{\mathrm{vac}} = \hbar c/m_{\mathrm{vac}} = 2102.91\text{ km}`$) is fixed without adjustable parameters, the environmental unscreening threshold is parameterized by $`M_{\mathrm{sym}}/\bar{M}_{\mathrm{Pl}} \in \lbrack 1.2, 1.5\rbrack \times 10^{-9}`$ and asymptotic gauge modulation $`\Delta\alpha_\infty`$. Solving the exact spherical boundary-value problem across `PREM` Earth interior + `NRLMSISE` atmosphere (`local/nuclear_clock.py`) using exact `IAU 2015` surface potential $`\Phi_\oplus = GM_\oplus/(R_\oplus c^2) = 6.9612649713 \times 10^{-10}`$ yields planetary thin-shell screening ($`\chi_{\mathrm{amb}}(0)/v_\chi = 3.10 \times 10^{-5}`$) below mesospheric altitudes $`h_{\mathrm{unscreen}} = 91.3\text{–}94.9\text{ km}`$ ($`92.4\text{ km}`$ at nominal $`M_{\mathrm{sym}}/\bar{M}_{\mathrm{Pl}} = 1.4\times 10^{-9}`$, $`\rho_{\mathrm{crit}} = 0.87\text{–}1.36 \times 10^{-8}\text{ g cm}^{-3}`$). Consequently, first-generation closed-loop terrestrial solid-state $`^{229}\mathrm{Th}:\mathrm{CaF}_2`$ optical nuclear clocks [36, 37] reside deep inside the planet-screened ground regime ($`\chi_{\mathrm{ground}} \approx 0`$) and experience zero temporal dark-matter oscillation. Conversely, in spaceborne orbits ($`h > h_{\mathrm{unscreen}}`$), because the effective screening length inside dense structural alloys ($`\rho \approx 4.5\text{–}8.0\text{ g cm}^{-3}`$) is $`\lambda_{\mathrm{eff,wall}} = \hbar c / \lbrack\mu_7\sqrt{\rho/\rho_{\mathrm{crit}} - 1}\rbrack \approx 115\text{–}153\text{ m} \gg d_{\mathrm{hull}} \sim 1\text{ cm}`$, satellite hulls and vacuum enclosures are optically transparent ($`\tau_{\mathrm{wall}} \sim 10^{-4} \ll 1`$) to $`\chi`$, allowing onboard `MICROSCOPE` cylinders and spaceborne $`^{229}\mathrm{Th}`$ clocks to sense the unscreened orbital field $`\chi(h)`$ without requiring an external boom.

Incorporating the exact `Pt/Rh[90:10] - Ti/Al/V[90:6:4]` dilaton charges from Bouley, Gan, Xu, and Yu [15] alongside exact differentiation of the deformed semiring gauge couplings ($`\frac{d\ln\alpha_3}{d\ln\alpha_{\mathrm{EM}}} = 0.86318522`$, $`R_{\Lambda_{\mathrm{QCD}},\alpha}^{(N_f=5)} = 6.001015`$) fixes the effective `MICROSCOPE` alloy sensitivity to $`Q_{\mathrm{diff}} = 0.01490284`$. Subject to `MICROSCOPE`'s $`\lvert\eta\rvert \le 2.3 \times 10^{-15}`$ bound at $`h = 710\text{ km}`$ [18] and $`K_\alpha(^{229}\mathrm{Th}) = 5900 \pm 2300`$ [19], the maximum allowed fractional nuclear-clock shift in `Galileo/GPS` medium Earth orbit (`MEO`, $`20,200\text{ km}`$) and the coupling-independent orbital jump ratio—in which both $`K_\alpha`$ and $`\Delta\alpha_\infty`$ cancel identically—are:

**Eqs. (13–14) — Next-Generation Spaceborne $`^{229}\mathrm{Th}`$ Target & Coupling-Free Jump Invariant:**

```math
\begin{aligned}
\left\lvert\frac{\Delta\nu}{\nu}\right\rvert_{\max}^{\mathrm{MEO}}\!\left(^{229}\mathrm{Th}\right) &= 8.84 \times 10^{-19} \quad \left(1\sigma_K: \lbrack 5.39 \times 10^{-19},\, 1.23 \times 10^{-18}\rbrack\right), \\
J_{\mathrm{MEO/LEO}} \equiv \frac{\Delta\nu_{\mathrm{MEO}}}{\Delta\nu_{\mathrm{LEO}}} &= \frac{\chi^2(h_{\mathrm{MEO}}) - \chi^2(0)}{\chi^2(h_{\mathrm{LEO}}) - \chi^2(0)} = 39.85\text{–}40.38 \quad (\text{nominal } 40.00).
\end{aligned}
```

Whereas current first-generation solid-state $`^{229}\mathrm{Th}`$ clocks reach fractional instabilities of $`\sim 10^{-15}`$ at $`1\text{ day}`$ integration [36, 37], Eqs. (13–14) define a falsifiable target for next-generation spaceborne solid-state or trapped-ion $`^{229}\mathrm{Th}`$ optical clocks projected to reach the $`10^{-19}\text{–}10^{-20}`$ instability regime via long-baseline `LEO`–`MEO` optical links. In strong-field astrophysics, neutron-star thin-shell suppression ($`\Phi_{\mathrm{NS}} \approx 0.18`$) limits scalar dipole flux in the Double Pulsar `PSR J0737-3039A/B` to $`3.85 \times 10^{-42}`$ (versus Kramer et al.'s $`< 4 \times 10^{-4}`$ bound [20]). For spinning black holes, $`m_{\mathrm{vac}} = 9.383519 \times 10^{-14}\text{ eV}`$ yields Klein–Gordon superradiant instability timescales $`\tau_{\mathrm{SR}}(\text{Cygnus X-1}) = 1.50 \times 10^8\text{ yr}`$ ($`> 25\times`$ its $`4.8\text{–}7.6\text{ Myr}`$ age [21]) and $`\tau_{\mathrm{SR}}(\text{GRS 1915+105}) = 1.89 \times 10^{10}\text{ yr} > t_H`$, while placing resonant superradiance ($`\alpha_{\mathrm{SR}} \approx 0.25`$) at $`M_{\mathrm{BH}} \approx 350\,M_\odot`$ inside the forecast `LVK` intermediate-mass black hole (`IMBH`) merger-rate sensitivity window $`\lbrack 4\times 10^{-14}, 10^{-13}\rbrack\text{ eV}`$ [22].

---

## V. Prime-Channel Gauge Correspondence Postulates and Neutrino Seesaw Sector

While deriving continuum real Lie algebras, chiral fermion hypercharges, and gauge-anomaly cancellation from finite-field capacities over characteristic $`p`$ remains an open mathematical problem (Section VII.B), we formulate a parameter-free algebraic correspondence hypothesis testing whether $`S_k`$ (Theorem 3), $`\lbrack m\rbrack_\kappa(x)`$ (Theorem 2), and $`\lvert\mathrm{SL}_2(\mathbb{F}_2)\rvert = 6`$ (Theorem 5) numerically anchor the electroweak and gauge hierarchies without continuous tuning:

**Eq. (15) — Zero-Parameter Electroweak VEV & Pure-Prime Anchor Correspondence:**

```math
\begin{aligned}
v_0 &= 6\bar{M}_{\mathrm{Pl}}\,5^{-24} = 245.147686\text{ GeV}, \\
\mu_{\mathrm{EW}}^{(0)} &= (p_1 p_3)v_0 = 60\bar{M}_{\mathrm{Pl}}\,5^{-24} = 2451.476863\text{ GeV}.
\end{aligned}
```

Here $`\{S_1, S_2, S_3\}`$ act as ordered RG capacity thresholds rather than a direct dimension-by-dimension Lie isomorphism ($`\alpha_3^{-1}`$ and $`\sin^2\hat{\theta}_W`$ are anchored to $`S_1 = 3\ln 2`$, $`\alpha_Y^{-1}`$ to $`S_2 = 8\ln 3`$, and $`S_3 = 24\ln 5`$ enters non-perturbative electroweak tunneling $`5^{-24}`$ without propagating 24 $`\mathrm{SU}(5)`$ gauge bosons; deriving this ordering from continuum QFT remains an open Tier-II/III question). Postulating $`\sin^2\hat{\theta}_W(M_Z) = S_1^{-2} = (3\ln 2)^{-2} = 0.23126322`$ (`+0.72σ`), $`\alpha_3^{-1}(M_Z) = \lbrack 2\rbrack_1(S_1) = (1 + S_1)^2 - 1 = 8.48296021`$ (`+0.13σ` vs `PDG 2025` $`1/0.1180`$), and $`\alpha_Y^{-1}(\mu_{\mathrm{EW}}^{(0)}) = \lbrack 2\rbrack_1(S_2) = (1 + S_2)^2 - 1 = 94.822530`$, downward two-loop Standard Model RGE integration with dynamic $`\overline{\mathrm{MS}}`$ top-Yukawa running ($`y_t(m_t) = 0.939010`$ at $`m_t = 172.57\text{ GeV}`$) gives $`\alpha_2^{-1}(M_Z) = 29.592552`$ (`+0.38σ`), $`\alpha_{\mathrm{EM}}^{-1}(M_Z) = 127.960478`$ (`+1.05σ`), and $`\alpha_{\mathrm{EM}}^{-1}(0) = 137.038508`$ (`+0.28σ` including hadronic vacuum-polarization uncertainty $`\pm 0.009`$).

At the $`\partial\mathcal{M}_{3\to 4}`$ mirror interface, postulating the seesaw scale $`M_R = \bar{M}_{\mathrm{Pl}}\exp(-\lbrack 2\rbrack_1(S_1)) = 5.040270 \times 10^{14}\text{ GeV}`$ and the IR vacuum-neutrino correspondence $`m_{\nu 1} \equiv \rho_{\Theta 0}^{1/4} = 2.255717\text{ meV}`$ (Tier II), exact 12-digit coupled RGE integration of the dimension-5 Weinberg operator yields $`R_W = 0.77798991`$. Incorporating the horizon-offset Yukawa seed $`y_{\nu 3}(M_R) = 1 + (1 - n_s) = 1.03701147`$ (versus $`\Delta m_{31}^2 = 2.184 \times 10^{-3}\text{ eV}^2`$ at $`y_{\nu 3} = 1`$) yields testable normal-ordering targets for `JUNO` and cosmological neutrino mass bounds:

**Eq. (16) — Testable Horizon-Offset Neutrino Mass Targets:**

```math
\begin{aligned}
\Delta m_{31}^2 &= 2.52657 \times 10^{-3}\text{ eV}^2 \quad (+0.65\sigma\text{ vs NuFIT 6.0 [23]}), \\
\sum m_\nu &= 0.06151\text{ eV},
\end{aligned}
```

with kinematic endpoint mass $`m_\beta = 9.112\text{ meV}`$ (`KATRIN 2025` $`< 450\text{ meV}`$ [24]) and Majorana effective mass $`m_{\beta\beta} \in \lbrack 2.262, 5.317\rbrack\text{ meV}`$ (`KamLAND-Zen 800` $`< 28\text{–}122\text{ meV}`$ [25]).

---

## VI. Open Quantum Qutrit Simulations and Five Numerical Consistency Benchmarks

In Gate 4 (`micro/open_quantum.py`), simulating the 10-qubit superconducting analog horizon chain of Shi et al. [26] under a Markovian Lindblad master equation (including a calibrated per-site quench cross-talk rate of $`0.00673\,\mu\mathrm{s}^{-1}`$) reproduces the measured $`t = 1000\text{ ns}`$ exterior tomography fidelity ($`0.881`$) within $`< 10^{-3}`$, and generalizing that Markovian baseline to a **10-qutrit ($`d = 3`$) transmon chain** ($`\Omega_{\mathrm{ext}} = 3^7 = 2187`$) predicts $`F_{\mathrm{qutrit}}(1000\text{ ns}) = 0.7541`$ alongside $`N = 12`$ exact Foong–Kanno–Page entropies ($`3^{12} = 531,441`$, half-cut $`\langle S_{\mathrm{vN}}\rangle_{d=3} = 6.0910\text{ nat}`$ vs $`\langle S_{\mathrm{vN}}\rangle_{d=2} = 3.6666\text{ nat}`$). Beyond the Markovian Lindblad baseline, finite-bath unitary star-coupling simulations establish a distinct non-Markovian hardware discriminator—measured via the ratio of boundary recurrence spacings and fourth-cumulant excesses after subtracting single-site Markovian $`T_1, T_2^*`$ decay across matched $`N_E`$-site exterior chains:

**Eq. (17) — Superconducting Qutrit-to-Qubit Modular Offset Ratio:**

```math
\frac{\Theta_{\mathrm{Re}}(3^{N_E})}{\Theta_{\mathrm{Re}}(2^{N_E})} = \frac{\ln 2}{\ln 3} = 0.6309297536,
```

diverging by $`36.9\%`$ from naive $`1/N_E`$ lattice scaling ($`1.0000`$) and from memoryless Markovian Lindblad dynamics ($`0`$).

![Quantum Toy-Model Benchmarks, Redshift Tomography, and Kerr Superradiance Window](fig2_v290_synthesis_matrix.png)

Furthermore, `micro/quantum_grand_challenges.py` establishes five finite-dimensional numerical and algebraic consistency benchmarks (demonstrating internal mathematical coherence of the finite-window axioms rather than claiming completed continuum quantum-gravity derivations):
1. **Finite-Window Type $`\mathrm{II}_1`$ Trace Normalization Benchmark**: Enforces $`\mathrm{Tr}_{\mathrm{II}_1}(I_\Omega) = 1`$ exactly while verifying UV zero-point shift cancellation on the reduced density matrix ($`\lVert\rho_{\mathrm{shifted}} - \rho_{\mathrm{bare}}\rVert_{\max} = 7.76 \times 10^{-18}`$).
2. **Unitary Finite-Circuit Page-Curve Benchmark**: An 8-qubit chaotic brick-wall $`\mathrm{SU}(4)`$ evaporation toy circuit preserves global purity ($`S_{\mathrm{vN}}(\rho_{\mathrm{tot}}) = 0`$ to $`3.3 \times 10^{-16}`$) while radiation entropy peaks at $`2.1634\text{ nat}`$ ($`k = 4`$) and returns to $`0.000000\text{ nat}`$ ($`k = 8`$).
3. **Holographic Horizon Scaling Consistency Check**: Given the Gibbons–Hawking de Sitter entropy $`S_{\mathrm{dS}} = 8\pi^2\bar{M}_{\mathrm{Pl}}^2/(H_0^2\Omega_{\Theta 0}) = 3.218 \times 10^{122}`$ and Friedmann relation $`\rho_{\Theta 0} = 3\bar{M}_{\mathrm{Pl}}^2 H_0^2 \Omega_{\Theta 0}`$, the holographic scaling identity $`\rho_{\Theta 0} = 24\pi^2\bar{M}_{\mathrm{Pl}}^4 / S_{\mathrm{dS}}`$ holds to machine precision ($`1.25 \times 10^{-16}`$), consistent with the Tier-II IR neutrino postulate $`m_{\nu 1} \equiv \rho_{\Theta 0}^{1/4}`$ (an independent dynamical derivation of $`H_0`$ from Planck units remains open).
4. **Unitary Quantum-Darwinism Toy Benchmark & `VIP-2` Consistency**: Tripartite unitary branching at $`gt = \pi/4`$ produces a classical mutual-information plateau $`I(\mathcal{S} : \mathcal{E}_{1:m}) = \ln 2 \approx 0.6931\text{ nat}`$ ($`1.0000\text{ bit}`$) across $`m = 1\dots 4`$ environment fragments while conserving exact energy ($`\lvert\Delta\langle H\rangle\rvert = 7.87 \times 10^{-17}`$), consistent with null underground X-ray heating in Gran Sasso `VIP-2` [27].
5. **Electroweak Tunneling & Mirror-Parity Strong-CP Consistency Check**: Evaluates $`v_0 / \bar{M}_{\mathrm{Pl}} = 6\times 5^{-24} = 1.0066 \times 10^{-16}`$ and tree-level $`\bar{\theta}_{\mathrm{QCD}}^{(0)} = 0`$ under real prime capacities $`S_k \in \mathbb{R}_+`$ ($`\lvert d_n\rvert \approx 3.6 \times 10^{-35}\,e\cdot\mathrm{cm} \ll 1.8 \times 10^{-26}\,e\cdot\mathrm{cm}`$ [11]).

---

## VII. Synthesis Matrix, Epistemic Stratification, and Open Problems

### A. Summary of the 18-Pillar Observational Cross-Validation Matrix

To distinguish empirical likelihood preference from non-exclusion bounds, covariant action properties, and future experimental forecasts, the `Category` column below classifies each test into **`Preferred`** ($`\Delta\chi^2 > 0`$ over flat $`\Lambda\mathrm{CDM}`$), **`Consistent`** (satisfies current experimental bounds within $`\le 1.1\sigma`$), **`Structural`** (guaranteed identically by covariant action or Sobolev theorem), and **`Forecast`** (falsifiable next-generation target):

| # | Observational Domain | Primary Dataset / Reference | $`0 = \Theta`$ (`v2.9.0` Stage-2) Quantitative Result | Category |
| :-: | :--- | :--- | :--- | :-: |
| 1 | Late-time BAO, CMB, $`S_8`$ & RSD | DESI DR2 [3], PR4 [4], DES Y6 [7], eBOSS [35] | $`\xi_0 = 0.0347 \pm 0.0143`$ ($`+0.16\sigma`$); $`\Delta\chi^2 = +3.95`$; $`\chi^2_{\mathrm{RSD}} = 6.29`$ vs $`6.20`$ | Preferred |
| 2 | High-$`z`$ CMB lensing ($`z \sim 2`$) | ACT DR6 + Planck NPIPE [9] | $`98.6\%`$ condensation off at $`z=2`$; $`S_8^{\mathrm{CMBL}} = 0.8117`$ ($`-0.07\sigma`$) | Consistent |
| 3 | Weak-lensing definition split | KiDS-Legacy [8] vs DES Y6 [7] | Literal $`z=0`$ $`S_8 = 0.8038`$ vs diluted tracer $`S_8 = 0.7882`$ | Consistent |
| 4 | Uncalibrated Type Ia SNe | Pantheon+, Union3, DES-SN5YR | $`\Delta\chi^2 = +1.37\text{ to }+3.92`$ without any $`S_8`$ prior | Preferred |
| 5 | Pure CMB spectral tilt $`n_s`$ | McDonough & Ferreira [14] | $`n_s = 0.962989`$: $`-0.20\sigma`$ (PR4), $`-0.48\sigma`$ (ACT), $`-0.21\sigma`$ (PR4+DESI) | Consistent |
| 6 | Primordial tensors & $`\mu, y`$ | BICEP/Keck ($`r < 0.036`$), FIRAS | $`r = 0.00400`$; present radiation residue $`5.9 \times 10^{-111}`$ | Consistent |
| 7 | Big Bang Nucleosynthesis | PDG 2025 ($`z \approx 4.2 \times 10^9`$) | $`\rho_{\mathrm{BBN}}/\rho_{\mathrm{crit}} = 2.61 \times 10^6 \implies \chi \equiv 0`$, $`(\Delta\alpha/\alpha)_{\mathrm{BBN}} = 0`$ | Consistent |
| 8 | Lyman-$`\alpha`$ small-scale power | eBOSS DR14 / DESI Ly-$`\alpha`$ | Geodesic clock-dust $`c_{s,\mathrm{DM}}^2 \equiv 0`$ (zero free-streaming washout) | Structural |
| 9 | GW speed & Planck-mass run | GW170817 [28], LVK O4 | $`c_T \equiv c`$ ($`\alpha_T = 0`$), $`\lvert\alpha_M\rvert \le 5.04 \times 10^{-21}`$ | Structural |
| 10 | Double Pulsar dipole radiation | PSR J0737-3039A/B [20] | Screened dipole flux ratio $`3.85 \times 10^{-42} \ll 4 \times 10^{-4}`$ | Consistent |
| 11 | Black hole superradiance | Cygnus X-1 [21], Khalaf et al. [22] | $`\tau_{\mathrm{SR}}(\text{Cyg X-1}) = 1.50 \times 10^8\text{ yr}`$ (safe); IMBH forecast $`\sim 350\,M_\odot`$ | Forecast |
| 12 | Cluster & stream dark matter | Bullet Cluster, Sagittarius stream | Collisionless $`\sigma_{\mathrm{DM}}/m \equiv 0`$, geodesic $`a_\alpha \equiv 0`$ | Structural |
| 13 | Solar-System PPN & LLR | Cassini ($`\lvert\gamma - 1\rvert < 2.3\times 10^{-5}`$) [29] | $`\lvert\gamma_{\mathrm{PPN}} - 1\rvert \le 1.01 \times 10^{-20}`$, 1 AU Yukawa $`\exp(-71000) = 0`$ | Consistent |
| 14 | Space WEP & $`^{229}\mathrm{Th}`$ clocks | MICROSCOPE [18], Bouley [15], Th:CaF2 [36, 37] | $`d_e^{(2)}\rvert_{\mathrm{conf,tree}} \equiv 0`$; next-gen MEO $`\le 8.84 \times 10^{-19}`$, $`J = 39.85\text{–}40.38`$ | Forecast |
| 15 | Lab chambers & torsion pendula | qBOUNCE [13], Jaffe [30], Eöt-Wash | Planetary $`\chi_{\mathrm{amb}} \approx 0`$ + $`H_0^1`$ bound $`L_{\mathrm{crit}} = 9343.0\text{ km} \implies \chi \equiv 0`$ | Structural |
| 16 | Underground collapse X-rays | Gran Sasso VIP-2 [27] | Exact unitary energy conservation ($`\lvert\Delta\langle H\rangle\rvert = 7.9 \times 10^{-17}`$) | Structural |
| 17 | Direct $`m_\beta`$ & $`0\nu\beta\beta`$ | KATRIN 2025 [24], KamLAND-Zen [25] | $`m_\beta = 9.11\text{ meV}`$, $`m_{\beta\beta} \in \lbrack 2.26, 5.32\rbrack\text{ meV}`$ | Forecast |
| 18 | SM couplings, Muon $`g-2`$, EDM | PDG 2025, Aliberti et al. [31] | All 4 SM couplings $`\le 1.05\sigma`$; $`\Delta a_\mu \approx 0`$ matches 2025 lattice SM | Consistent |

### B. Three-Tier Epistemic Stratification and Open Frontiers

To prevent any conflation between formally proven mathematics, zero-parameter physical bridge hypotheses, and effective field-theory inputs, every component of this manuscript is classified into three strict epistemic tiers:

| Epistemic Tier | Scope & Mathematical Status | Concrete Components in $`0 = \Theta`$ (`v2.9.0`) |
| :--- | :--- | :--- |
| **Tier I: Machine-Verified Deductive Theorems** | Proven symbolically (`SymPy`), analytically ($`H_0^1`$ Sobolev), and formally (`Z3` `UNSAT`) under stated theorem hypotheses | **Theorems 1–6**: Type $`\mathrm{II}_1`$ window elasticity $`1/\ln\Omega`$ under KMS clock reduction; unital Lie–Lazard $`\varphi_\kappa`$, $`\lbrack m\rbrack_\kappa`$, $`\otimes_\kappa`$ uniqueness & zero linear two-leg derivative; $`\lvert\mathfrak{sl}_p(\mathbb{F}_p)\rvert = p^{p^2-1}`$ & integer cutoff $`p^2-1 \le 24`$; $`D=4`$ classical Maxwell conformal invariance $`d_e^{(2)}\rvert_{\mathrm{conf,tree}} \equiv 0`$ & geodesic dust; $`\lvert\mathrm{SL}_2(\mathbb{F}_2)\rvert = 6 \cong S_3`$ & Koide $`Q \equiv 2/3`$ under norm equipartition; continuum $`H_0^1(\mathcal{V}_{\mathrm{lab}})`$ nonlinear PDE cavity stability $`L_{\mathrm{crit}} = 9343.0\text{ km} \implies \chi(\mathbf{x}) \equiv 0`$ under planetary screening. |
| **Tier II: Falsifiable Zero-Parameter Bridge Conjectures** | Parameter-free physical postulates motivated by Tier I and tested against independent empirical data | **Horizon Constitutive Law & UV–IR Duality**: $`\dot{\Lambda} = -3\xi_0 H\Lambda^2/\rho_{\mathrm{tot}}`$ with $`\xi_0 \equiv 1 - n_s = 0.03701147`$ ($`+0.16\sigma`$ vs MCMC posterior), waveguide ceiling $`S_{\mathrm{ceiling}} \simeq 57`$, and freeze-out across $`\Delta S_{7\to 5}`$; **Ordered Prime-Threshold Gauge & Seesaw Correspondence** ($`\sin^2\hat{\theta}_W = S_1^{-2}`$, $`\alpha_3^{-1}(M_Z) = \lbrack 2\rbrack_1(S_1)`$, $`\alpha_Y^{-1}(\mu_{\mathrm{EW}}^{(0)}) = \lbrack 2\rbrack_1(S_2)`$, $`\mu_{\mathrm{EW}}^{(0)} = p_1 p_3 v_0`$, $`m_{\nu 1} \equiv \rho_{\Theta 0}^{1/4}`$, $`y_{\nu 3} = 1 + (1-n_s)`$); **Non-Markovian Qutrit Ratio** $`\ln 2 / \ln 3 = 0.63093`$. |
| **Tier III: EFT Scales & Open Analytical Problems** | Phenomenological environmental scales or open continuum QFT / Boltzmann tasks reserved for future proof | Symmetron unscreening scale $`M_{\mathrm{sym}}/\bar{M}_{\mathrm{Pl}} \sim 1.4 \times 10^{-9}`$ & $`\Delta\alpha_\infty`$ (canceling identically in $`J_{\mathrm{MEO/LEO}}`$); joint $`(A_s, \tau)`$ marginalization, covariant horizon-scale $`\delta Q_\nu`$ low-$`\ell`$ ISW $`C_\ell^{TT,TE,EE}`$ Boltzmann solver & raw `DES Y6` `3x2pt` likelihoods; continuum gauge-group mapping, threshold ordering, chiral hypercharges & Euclidean instanton determinants from $`\mathbb{F}_p`$; $`3\times 3`$ `CKM`/`PMNS` modular forms [32]; and Lax–Phillips modular scattering resonance unitarity ($`\gamma_n = 1/4`$, exploratory operator reformulation only). |

---

## Code, Data, and Reproducibility Availability

All symbolic proof scripts (`SymPy`, `OGRePy`, `Microsoft Z3`), cosmological and spherical boundary-value ODE solvers (`SciPy`, `CAMB`, `emcee`), multi-partite open-quantum simulations (`QuTiP`), and the automated `pytest` verification suite for `zero_eq_theta` (`v2.9.1`) are openly archived at https://github.com/Jaerieu/zero_eq_theta and CERN Zenodo ([`doi:10.5281/zenodo.24689365`](https://doi.org/10.5281/zenodo.24689365)) under a dual-license policy (`MIT License` for software source code; `CC BY 4.0` for manuscript and documentation; author [ORCID: 0009-0004-2111-918X](https://orcid.org/0009-0004-2111-918X)).

---

## References

1. V. Chandrasekaran, R. Longo, G. Penington, and E. Witten, *An algebra of observables for de Sitter space*, JHEP **02**, 082 (2023), `arXiv:2206.10780`.
2. C. J. Fewster, D. W. Janssen, L. D. Loveridge, K. Rejzner, and J. Waldron, *Quantum reference frames, measurement schemes and the type of local algebras in quantum field theory*, Commun. Math. Phys. **406**, 19 (2025), `arXiv:2403.11973`.
3. DESI Collaboration (M. Abdul Karim et al.), *DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints*, `arXiv:2503.14738` (2025).
4. M. Tristram et al., *Cosmological parameters derived from the final (PR4) Planck data release*, Astron. Astrophys. **682**, A37 (2024), `arXiv:2309.10034`.
5. T. Louis et al. (ACT Collaboration), *The Atacama Cosmology Telescope: DR6 Power Spectra, Likelihoods and $`\Lambda\mathrm{CDM}`$ Parameters*, `arXiv:2503.14452` (2025).
6. E. Camphuis et al. (SPT-3G Collaboration), *SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G Main field*, `arXiv:2506.20707` (2025).
7. DES Collaboration, *Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing*, `arXiv:2601.14559` (2026).
8. A. H. Wright et al. (KiDS Collaboration), *KiDS-Legacy: Cosmological constraints from cosmic shear with the complete Kilo-Degree Survey*, `arXiv:2503.19441` (2025).
9. F. J. Qu et al. (ACT Collaboration), *The Atacama Cosmology Telescope: A Measurement of the DR6 CMB Lensing Power Spectrum and Its Implications for Structure Growth*, Astrophys. J. **962**, 112 (2024), `arXiv:2304.05202`.
10. T. S. Roussy et al., *An improved bound on the electron's electric dipole moment*, Science **381**, 46 (2023).
11. C. Abel et al. (nEDM Collaboration), *Measurement of the permanent electric dipole moment of the neutron*, Phys. Rev. Lett. **124**, 081803 (2020).
12. J. Wang, L. Hui, and J. Khoury, *No-Go Theorems for Generalized Chameleon Field Theories*, Phys. Rev. Lett. **109**, 241301 (2012), `arXiv:1208.4612`.
13. G. Cronenberg et al. (qBOUNCE Collaboration), *Acoustic Rabi oscillations between gravitational quantum states and impact on symmetron dark energy*, Nat. Phys. **14**, 1022 (2018), `arXiv:1902.08775`.
14. E. McDonough and E. G. M. Ferreira, *The spectrum of $`n_s`$ constraints from DESI and CMB data*, `arXiv:2512.05108` (2025).
15. T. Bouley, X. Gan, H. Xu, and T.-T. Yu, *Background-Induced Forces from Quadratically Coupled Ultralight Dark Matter*, JHEP (2026), `arXiv:2606.28481v2`.
16. J. D. Brown and K. V. Kuchař, *Dust as a standard of space and time in canonical quantum gravity*, Phys. Rev. D **51**, 5600 (1995).
17. T. Josset, A. Perez, and D. Sudarsky, *Dark Energy from Violation of Energy Conservation*, Phys. Rev. Lett. **118**, 021102 (2017).
18. P. Touboul et al. (MICROSCOPE Collaboration), *MICROSCOPE Mission: Final Results of the Test of the Equivalence Principle*, Phys. Rev. Lett. **129**, 121102 (2022).
19. K. Beeks et al., *Fine-structure constant sensitivity of the Th-229 nuclear clock transition*, Nat. Commun. **16** (2025), `doi:10.1038/s41467-025-64191-7`.
20. M. Kramer et al., *Strong-Field Gravity Tests with the Double Pulsar*, Phys. Rev. X **11**, 041050 (2021).
21. J. C. A. Miller-Jones et al., *Cygnus X-1 contains a 21-solar mass black hole—Implications for massive star winds*, Science **371**, 1046 (2021).
22. M. Khalaf, E. Kuflik, A. Lenoci, N. C. Stone, and O. Telem, *Constraining Ultralight Scalars with Black Hole Binary Mergers in Galactic Nuclei*, `arXiv:2609.12052` (2026).
23. I. Esteban, M. C. Gonzalez-Garcia, M. Maltoni, I. Martinez-Soler, J. P. Pinheiro, and T. Schwetz, *NuFIT-6.0: updated global analysis of three-flavor neutrino oscillations*, JHEP **12**, 216 (2024).
24. M. Aker et al. (KATRIN Collaboration), *Direct neutrino-mass measurement based on 259 days of KATRIN data*, Science **388**, 180 (2025).
25. S. Abe et al. (KamLAND-Zen Collaboration), *Search for Majorana Neutrinos with the Complete KamLAND-Zen 800 Dataset*, `arXiv:2406.11438` (2024).
26. Y.-H. Shi et al., *Quantum simulation of Hawking radiation and curved spacetime with a superconducting on-chip black hole*, Nat. Commun. **14**, 3263 (2023).
27. S. Donadi, K. Piscicchia, C. Curceanu, L. Diósi, M. Laubenstein, and A. Bassi, *Underground test of gravity-related wave function collapse*, Nat. Phys. **17**, 74 (2021), `arXiv:2111.13490`.
28. B. P. Abbott et al. (LIGO/Virgo & Fermi-GBM), *Gravitational Waves and Gamma-Rays from a Binary Neutron Star Merger: GW170817 and GRB 170817A*, Astrophys. J. Lett. **848**, L13 (2017).
29. B. Bertotti, L. Iess, and P. Tortora, *A test of general relativity using radio links with the Cassini spacecraft*, Nature **425**, 374 (2003).
30. M. Jaffe et al., *Testing sub-gravitational forces on atoms from a miniature in-vacuum source mass*, Nat. Phys. **13**, 938 (2017).
31. R. Aliberti et al. (Muon $`g-2`$ Theory Initiative), *The anomalous magnetic moment of the muon in the Standard Model: an update*, Phys. Rept. **1143**, 1–158 (2025), `arXiv:2505.21476`.
32. F. Feruglio, *Are neutrino masses modular forms?*, in *From My Vast Repertoire... Guido Altarelli's Legacy* (World Scientific, 2019), pp. 227–266, `arXiv:1706.08749`; P. G. O. Freund and E. Witten, *Adelic string amplitudes*, Phys. Lett. B **199**, 191 (1987).
33. V. Petri, V. Marra, and R. von Marttens, *Dark Degeneracy in DESI DR2: Interacting or Evolving Dark Energy?*, Phys. Rev. D **113**, 023504 (2026), `arXiv:2508.17955`.
34. Z.-Y. Li, T.-N. Li, G.-H. Du, P.-J. Wu, and X. Zhang, *Constraints on interacting dark energy with a constant equation of state in light of DESI DR2: The role of the interaction term*, `arXiv:2610.30784` (2026).
35. S. Alam et al. (eBOSS Collaboration), *Completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey: Cosmological implications from two decades of spectroscopic surveys at the Apache Point Observatory*, Phys. Rev. D **103**, 083533 (2021), `arXiv:2007.08991`.
36. L. Toscani De Col et al. (TU Wien & PTB), *A thorium-229 optical nuclear clock with feedback loop*, Nature (2026), `arXiv:2606.04997v2`.
37. B. Huang et al., *A nuclear clock synchronized to <sup>229</sup>Th*, Nature **658**, 903–908 (2026), `arXiv:2606.08870`.
