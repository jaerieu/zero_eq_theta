"""Social-media summary figure: ground-screened vs orbital-unscreened p = 7 symmetron field.

Reproduces the Section IV prediction of the manuscript directly from the package solver:
planetary thin-shell screening keeps chi ~ 0 in ground laboratories, while the field
unscreens above h_unscreen = 91.3-94.9 km and the coupling-free MEO/LEO clock ratio is
J = 39.85-40.38 for M_sym / M_Pl in [1.2, 1.5] x 1e-9.

Usage:
    python scripts/make_social_figure.py
Output:
    figures/social/ground_vs_orbit_prediction.png (1600 x 900 px)
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from zero_eq_theta.local.nuclear_clock import compute_orbital_jump_invariant
from zero_eq_theta.local.screening_bvp import H_LEO_KM, H_MEO_KM, solve_earth_symmetron_bvp

OUT = Path(__file__).resolve().parents[1] / "figures" / "social" / "ground_vs_orbit_prediction.png"
M_SYM_RANGE = (1.2e-9, 1.4e-9, 1.5e-9)


def main() -> None:
    h = np.logspace(-1, np.log10(40000.0), 1200)
    profiles = {m: solve_earth_symmetron_bvp(m_sym_over_mpl=m) for m in M_SYM_RANGE}
    assert all(p.converged for p in profiles.values())
    jumps = {m: compute_orbital_jump_invariant(p)["J_meo_leo"] for m, p in profiles.items()}
    h_un = sorted(p.unscreen_altitude_km for p in profiles.values())
    nominal = profiles[1.4e-9]

    fig, ax = plt.subplots(figsize=(16, 9), dpi=100)
    ax.axvspan(h[0], h_un[0], color="#64748b", alpha=0.12, lw=0)
    ax.axvspan(h_un[0], h_un[-1], color="#f59e0b", alpha=0.35, lw=0)

    styles = {1.2e-9: ("#93c5fd", "--"), 1.4e-9: ("#1d4ed8", "-"), 1.5e-9: ("#93c5fd", ":")}
    for m, prof in profiles.items():
        chi = np.array([prof.chi_at_altitude_km(x) for x in h])
        color, ls = styles[m]
        ax.plot(h, chi, color=color, ls=ls, lw=3.2 if m == 1.4e-9 else 2.0,
                label=rf"$M_{{\rm sym}}/\bar M_{{\rm Pl}} = {m * 1e9:.1f}\times10^{{-9}}$")

    chi0 = nominal.surface_chi
    ax.plot([h[0]], [chi0], "o", ms=13, color="#dc2626", zorder=6, clip_on=False)
    ax.annotate("Ground labs & clocks (h = 0)\n"
                rf"$\chi/v_\chi = {chi0 * 1e5:.1f}\times10^{{-5}}$ → screened," + "\nno dark-matter oscillation",
                (h[0], chi0), xytext=(0.55, 1.25e-5), fontsize=16, color="#111827",
                arrowprops=dict(arrowstyle="->", color="#dc2626", lw=2))
    for x, text, xytext in [(H_LEO_KM, f"LEO {H_LEO_KM:.0f} km", (900, 0.035)),
                            (H_MEO_KM, f"MEO {H_MEO_KM:,.0f} km (GNSS)", (2500, 0.25))]:
        y = nominal.chi_at_altitude_km(x)
        ax.plot([x], [y], "o", ms=12, color="#dc2626", zorder=5)
        ax.annotate(text, (x, y), xytext=xytext, fontsize=17, color="#111827",
                    arrowprops=dict(arrowstyle="->", color="#dc2626", lw=2))
    ax.text(12.0, 1.0, "SCREENED", ha="center", va="center", fontsize=22, color="#475569", fontweight="bold", alpha=0.8)
    ax.text(350, 1.0, "UNSCREENED", ha="center", va="center", fontsize=22, color="#1d4ed8", fontweight="bold", alpha=0.8)

    ax.text(np.sqrt(h_un[0] * h_un[-1]), 1.6e-5,
            f"unscreening\n{h_un[0]:.1f}–{h_un[-1]:.1f} km", ha="center", va="bottom",
            fontsize=15, color="#92400e", fontweight="bold")

    j_lo, j_hi = min(jumps.values()), max(jumps.values())
    ax.text(0.985, 0.04,
            "Coupling-free clock test:\n"
            rf"$J_{{\rm MEO/LEO}} = {j_lo:.2f}$–${j_hi:.2f}$" + "\n"
            "Falsified if ground clocks oscillate\nor space clocks see nothing.",
            transform=ax.transAxes, ha="right", va="bottom", fontsize=17,
            bbox=dict(boxstyle="round,pad=0.6", fc="white", ec="#1d4ed8", lw=2))

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(h[0], h[-1])
    ax.set_ylim(1e-5, 2.5)
    ax.set_xlabel("Altitude above Earth's surface  h  (km)", fontsize=19)
    ax.set_ylabel(r"Dark-matter scalar field  $\chi(h)/v_\chi$", fontsize=19)
    ax.tick_params(labelsize=15)
    ax.grid(True, which="major", alpha=0.3)
    ax.legend(loc="upper left", fontsize=15, framealpha=0.95)
    ax.set_title(r"$0=\Theta$ prediction for $^{229}$Th nuclear clocks: screened on the ground, unscreened in orbit",
                 fontsize=21, fontweight="bold", pad=16)
    fig.text(0.5, 0.012,
             "J. Rieu · github.com/jaerieu/zero_eq_theta · DOI 10.5281/zenodo.24689365 · "
             "spherical p = 7 symmetron BVP (scripts/make_social_figure.py) · not yet peer reviewed",
             ha="center", fontsize=13, color="#475569")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=100)
    print(f"saved {OUT}  h_unscreen={h_un}  J={jumps}")


if __name__ == "__main__":
    main()
