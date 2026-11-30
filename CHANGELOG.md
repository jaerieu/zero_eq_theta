# Changelog

All notable changes to `zero_eq_theta` are documented here.
Concept DOI (all versions, always resolves to the latest): [10.5281/zenodo.24689365](https://doi.org/10.5281/zenodo.24689365)

## [Unreleased]

- Added `scripts/make_social_figure.py` and `figures/social/ground_vs_orbit_prediction.png`: a one-panel summary figure (Earth symmetron BVP, ground vs. orbit Th-229 clock prediction) computed directly from `solve_earth_symmetron_bvp` / `compute_orbital_jump_invariant`. Reproduces the paper's values (h_unscreen ≈ 91–95 km, J = 39.85–40.38); no physics or test changes.

## [2.9.1] — 2026-11-30 (errata & metadata patch)

Version DOI: [10.5281/zenodo.24697977](https://doi.org/10.5281/zenodo.24697977). No numerical results, code paths, or test expectations changed relative to v2.9.0.

### Fixed
- **Manuscript, Section IV** (`paper/main.tex`, `paper/PAPER_PREPRINT_v2.9.0_OFFICIAL_EN.md`): the text called $`\mu_7 = \bar{M}_{\mathrm{Pl}}7^{-48} = 6.635150 \times 10^{-14}\text{ eV}`$ the "vacuum mass" while quoting $`\lambda_{\mathrm{vac}} = 2102.91\text{ km}`$. It now states that $`\mu_7`$ is the bare mass and that $`\lambda_{\mathrm{vac}} = \hbar c/m_{\mathrm{vac}}`$ with $`m_{\mathrm{vac}} = \sqrt{2}\mu_7 = 9.383519 \times 10^{-14}\text{ eV}`$, consistent with the abstract.
- **References**: qBOUNCE (Cronenberg et al.) page corrected to Nat. Phys. **14**, 1022 (2018); Tristram et al. (Planck PR4) and Wright et al. (KiDS-Legacy) titles aligned with the arXiv records.
- **LICENSE**: restored the verbatim MIT License text so that GitHub license detection works; the dual-license policy (MIT for code, CC BY 4.0 for manuscript/docs) remains documented in `README.md` and `LICENSE-DOCS`.
- **GitHub Markdown math**: all inline/display math converted to GitHub-safe `` $`…`$ `` / ```` ```math ```` syntax (709 expressions verified with MathJax 3).

### Changed
- Manuscript embeds the Zenodo Concept DOI in the Data Availability statement; `README.md` badge, BibTeX, and `CITATION.cff` now cite the Concept DOI.
- `paper/main.tex`: `\pdfoutput=1`, `lmodern`, and `xurl` added; verified clean `pdflatex` build (0 errors, 0 overfull boxes, 10 pages, all fonts embedded). `paper/PAPER_PREPRINT_v2.9.0_OFFICIAL_EN.pdf` regenerated from `main.tex`.
- `.zenodo.json`: Zenodo-compatible license identifier and related-identifier schema.
- Manuscript file names keep the `v2.9.0` suffix so that existing links remain stable.

## [2.9.0] — 2026-11-30

- Initial public release: deductive theorems (SymPy / OGRePy / Z3), CAMB-interpolated Stage-2 MCMC, $`p = 7`$ symmetron screening BVP and spaceborne $`^{229}\mathrm{Th}`$ clock predictions, open-quantum simulations, 2-loop gauge RG, 18-pillar confrontation matrix, 40 automated tests.
- Version DOI: [10.5281/zenodo.24689366](https://doi.org/10.5281/zenodo.24689366)
