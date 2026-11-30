"""Distributive deformed commutative semiring (⊕_κ, ⊗_κ) via formal-group logarithm φ_κ (v2.8.1).

Implements exact closed-form operations and verifies the corrected Taylor expansion:
    x ⊗_κ y = φ_κ⁻¹(φ_κ(x) · φ_κ(y)) = xy + (κ/2)(x²y² - x²y - xy²) + O(κ²).
"""

from __future__ import annotations

import math

import sympy as sp


def phi_k(x: float, kappa: float = 1.0) -> float:
    """Formal-group logarithm φ_κ(x) = κ⁻¹ ln(1 + κx)."""
    if kappa <= 0.0:
        raise ValueError("Deformation parameter κ must be > 0.")
    if 1.0 + kappa * x <= 0.0:
        raise ValueError("Domain violation: 1 + κx must be > 0.")
    return math.log1p(kappa * x) / kappa


def phi_k_inv(u: float, kappa: float = 1.0) -> float:
    """Inverse formal-group exponential φ_κ⁻¹(u) = (exp(κu) - 1) / κ."""
    if kappa <= 0.0:
        raise ValueError("Deformation parameter κ must be > 0.")
    return math.expm1(kappa * u) / kappa


def oplus_k(x: float, y: float, kappa: float = 1.0) -> float:
    """Co-level deformed addition (Δn = 0): x ⊕_κ y = x + y + κxy."""
    if kappa <= 0.0:
        raise ValueError("Deformation parameter κ must be > 0.")
    return x + y + kappa * x * y


def scalar_mul_k(x: float, m: int, kappa: float = 1.0) -> float:
    """Iterated m-fold co-level addition [m]_κ(x) = ((1 + κx)^m - 1) / κ."""
    if kappa <= 0.0:
        raise ValueError("Deformation parameter κ must be > 0.")
    return (math.pow(1.0 + kappa * x, m) - 1.0) / kappa


def otimes_k(x: float, y: float, kappa: float = 1.0) -> float:
    """Cross-level deformed multiplication: x ⊗_κ y = φ_κ⁻¹(φ_κ(x) · φ_κ(y)).

    Closed form: (exp(ln(1 + κx) * ln(1 + κy) / κ) - 1) / κ.
    Uses expm1 and log1p for machine-precision stability down to 1e-16.
    """
    if kappa <= 0.0:
        raise ValueError("Deformation parameter κ must be > 0.")
    u_prod = (math.log1p(kappa * x) * math.log1p(kappa * y)) / kappa
    return math.expm1(u_prod) / kappa


def conjugate_portal_square(x: float, kappa: float = 1.0) -> float:
    """Two-leg orthogonal stratum portal x ⊗_κ x = x² + (κ/2)(x⁴ - 2x³) + O(κ²).

    Across orthogonal strata (Δn = 1), gauge/phase invariance requires a conjugate pair (2 legs),
    eliminating linear O(x¹) couplings without ad hoc external Z₂ symmetries.
    """
    return otimes_k(x, x, kappa=kappa)


def symbolic_otimes_taylor_residual() -> sp.Expr:
    """Verify symbolically in SymPy that φ_κ⁻¹(φ_κ(x)φ_κ(y)) expands to xy + (κ/2)(x²y² - x²y - xy²) + O(κ²)."""
    x, y, k = sp.symbols("x y k", positive=True)
    closed = (sp.exp(sp.log(1 + k * x) * sp.log(1 + k * y) / k) - 1) / k
    truncated = sp.series(closed, k, 0, 2).removeO()
    target = x * y + (k / 2) * (x**2 * y**2 - x**2 * y - x * y**2)
    return sp.simplify(sp.expand(truncated - target))
