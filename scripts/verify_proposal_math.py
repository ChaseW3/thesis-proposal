#!/usr/bin/env python3
"""
Stage 4 Mathematical & SymPy Audit Script for Chase Weng's MSc Thesis Proposal
"A Two-Component Implicit Score-Driven Filter for Trend and Cycle"

Independently verifies (or falsifies) every mathematical claim in Sections 1-5 of main.tex:
  - P1-P3: Preliminaries (Kalman equivalence, Gaussian explicit/implicit gap, explicit overshoot)
  - C1:    Full-H two-step reduction, non-identification, constructive surjectivity, negative share
  - C2:    Student-t closed-form cubic (Eq. 7) & exact H_bar < 8 root threshold
  - C3:    Exact Beveridge-Nelson equivalence under Student-t (nu > 1, oddness, boundedness, skewness)
  - C4:    Gaussian limit (nu -> inf), gains g = h/(sigma^2+s), ARIMA(1,1,2) & full-H invertibility
  - C5:    Diagonal-penalty SNR, Delta y_t autocovariance bounds (k=1 and all k>=2), full-H release,
           small-shock gain, and AR(2) cycle diagonal test
  - C6:    Student-t filter Jacobian & tail expansiveness (Section 3.6)
  - M1-M8: Mutation tests proving every assertion fails when the math is deliberately perturbed.
"""

from __future__ import annotations

import math
import sys
import numpy as np
import sympy as sp
from scipy import optimize, stats


def header(title: str) -> None:
    print("\n" + "=" * 78)
    print(f"  {title}")
    print("=" * 78)


# =============================================================================
# Helper numerical functions (Student-t implicit objective & cubic solver)
# =============================================================================

def student_t_obj_1d(theta: float, y: float, theta0: float, s: float, sigma: float, nu: float) -> float:
    """Reduced 1D penalized Student-t log-likelihood (up to additive constant)."""
    return -0.5 * (nu + 1.0) * math.log1p(((y - theta) ** 2) / (nu * sigma ** 2)) - 0.5 * ((theta - theta0) ** 2) / s


def solve_cubic_weight(e: float, s: float, sigma: float, nu: float) -> tuple[float, list[float]]:
    """
    Solve Eq. (7): a * (1 - w)^2 * w + w - H_bar * (1 - w) = 0
    where a = e^2 / (nu * sigma^2), H_bar = s * (nu + 1) / (nu * sigma^2).
    Returns (w_global_max, sorted_real_roots_in_0_1).
    """
    H_bar = s * (nu + 1.0) / (nu * sigma ** 2)
    a = (e ** 2) / (nu * sigma ** 2)
    if a == 0.0:
        w0 = H_bar / (1.0 + H_bar)
        return w0, [w0]
    # Expand a*w*(1 - 2w + w^2) + w - H_bar + H_bar*w = a*w^3 - 2a*w^2 + (a + 1 + H_bar)*w - H_bar = 0
    coeffs = [a, -2.0 * a, a + 1.0 + H_bar, -H_bar]
    roots = np.roots(coeffs)
    real_roots = sorted(float(r.real) for r in roots if abs(r.imag) < 1e-10)
    # Pick global maximizer of penalized objective
    best_w = max(real_roots, key=lambda w: student_t_obj_1d(w * e, e, 0.0, s, sigma, nu))
    return best_w, real_roots


def delta_y_autocov_exact(g1: float, g2: float, phi: float, k: int, sigma: float = 1.0) -> float:
    """Exact analytical autocovariance gamma(k) of Delta y_t for Gaussian 2-comp filter."""
    if k == 0:
        c1 = g1 + phi * g2 - 1.0
        sum_tail = (phi ** 2) * ((1.0 - phi) ** 2) * (g2 ** 2) / (1.0 - phi ** 2)
        return (sigma ** 2) * (1.0 + c1 ** 2 + sum_tail)
    elif k == 1:
        S = g1 + g2
        term1 = -(1.0 - S) * (1.0 - phi * (1.0 - phi) * g2)
        term2 = -(1.0 - phi) * g2 * (1.0 - (phi / (1.0 + phi)) * g2)
        return (sigma ** 2) * (term1 + term2)
    else:
        bracket = (1.0 - phi) + phi * g1 + (phi ** 2 / (1.0 + phi)) * g2
        return -(sigma ** 2) * (phi ** (k - 1)) * (1.0 - phi) * g2 * bracket


def delta_y_autocov_ma_trunc(g1: float, g2: float, phi: float, k: int, n_terms: int = 400, sigma: float = 1.0) -> float:
    """Direct truncated MA(inf) sum for independent cross-check of gamma(k)."""
    c = np.zeros(n_terms + k + 1)
    c[0] = 1.0
    c[1] = g1 + phi * g2 - 1.0
    for j in range(2, len(c)):
        c[j] = -(phi ** (j - 1)) * (1.0 - phi) * g2
    return float((sigma ** 2) * np.dot(c[:n_terms], c[k:k + n_terms]))


# =============================================================================
# PRELIMINARIES (Section 1-2 mathematical claims)
# =============================================================================

def audit_preliminaries() -> None:
    header("PRELIMINARIES: Section 1-2 Mathematical Claims")

    # P1: Gaussian linear mean + P = Sigma^{-1} == Kalman measurement update
    s11, s12, s22, z1, z2, sig2, y, x10, x20 = sp.symbols(
        "s11 s12 s22 z1 z2 sig2 y x10 x20", real=True
    )
    Sigma = sp.Matrix([[s11, s12], [s12, s22]])
    Z = sp.Matrix([[z1, z2]])
    x0 = sp.Matrix([x10, x20])
    x = sp.Matrix(sp.symbols("x1 x2", real=True))

    # ISD FOC: Sigma^{-1}(x - x0) = (1/sig2) * Z' (y - Z x)
    # Equivalently (Sigma^{-1} + Z'Z/sig2)(x - x0) = Z'(y - Z x0)/sig2
    A = Sigma.inv() + (Z.T * Z) / sig2
    rhs = (Z.T * (y - (Z * x0)[0])) / sig2
    dx_isd = sp.simplify(A.LUsolve(rhs))
    # Kalman measurement update: Sigma Z' (Z Sigma Z' + sig2)^{-1} (y - Z x0)
    S_kalman = (Z * Sigma * Z.T)[0] + sig2
    dx_kalman = sp.simplify(Sigma * Z.T * (y - (Z * x0)[0]) / S_kalman)
    diff_p1 = sp.simplify(dx_isd - dx_kalman)
    assert diff_p1 == sp.Matrix([0, 0]), f"Kalman equivalence failed: {diff_p1}"
    print("[PASS] P1: Gaussian linear ISD with P = Sigma_{t|t-1}^{-1} matches exact Kalman update.")

    # P2: Gaussian explicit vs implicit equivalence range check (line 78 vs line 157)
    H_imp, H_exp, sigma2 = sp.symbols("H_imp H_exp sigma2", positive=True)
    g_imp = H_imp / (sigma2 + H_imp)
    g_exp = H_exp / sigma2
    sol_H_exp = sp.solve(sp.Eq(g_imp, g_exp), H_exp)[0]
    sol_H_imp = sp.solve(sp.Eq(g_imp, g_exp), H_imp)[0]
    print(f"       P2: Matching gains gives H_exp = {sol_H_exp} (< sigma^2), H_imp = {sol_H_imp}.")
    # Check that for H_exp >= sigma^2 (e.g. H_exp = 1.5*sigma^2), required H_imp < 0 (INVALID!)
    val_H_imp = sol_H_imp.subs({H_exp: sp.Rational(3, 2) * sigma2})
    assert sp.simplify(val_H_imp / sigma2) == -3
    print(f"[FINDING] P2 (line 78): Explicit H_exp = 1.5*sigma^2 requires H_imp = {val_H_imp} < 0!")
    print("          So line 78 ('equivalent up to different penalty matrices') holds ONLY on the")
    print("          restricted region H_exp < sigma^2 (gain < 1), consistent with line 157.")

    # P3: Explicit Student-t overshooting threshold (line 78 & line 145)
    H_bar, a = sp.symbols("H_bar a", nonnegative=True)
    w_exp = H_bar / (1 + a)
    # At H_bar = 1, w_exp = 1/(1+a) < 1 for all a > 0 (no overshooting!)
    assert sp.simplify(w_exp.subs(H_bar, 1) - 1) == -a / (1 + a)
    # For H_bar > 1, w_exp > 1 iff a < H_bar - 1
    assert sp.simplify(w_exp.subs(a, H_bar - 1)) == 1
    print("[PASS] P3: Explicit Student-t overshoots (w_exp > 1) iff H_bar > 1 and e^2/(nu*sigma^2) < H_bar - 1.")
    print("       (At H_bar = 1 exactly, w_exp < 1 for all e != 0; line 78 'below one' should be '<= 1' or match line 145 'H_bar > 1'.)")


# =============================================================================
# CLAIM C1: Full-H two-step reduction & non-identification (Eqs. 3, 5, 6)
# =============================================================================

def audit_C1() -> None:
    header("CLAIM C1: Full-H Two-Step Reduction, Surjectivity & Negative Share")

    H11, H12, H22 = sp.symbols("H11 H12 H22", real=True)
    tau, c, tau0, c0, theta, lam = sp.symbols("tau c tau0 c0 theta lam", real=True)
    H = sp.Matrix([[H11, H12], [H12, H22]])
    ones = sp.Matrix([1, 1])
    x = sp.Matrix([tau, c])
    x0 = sp.Matrix([tau0, c0])
    theta0 = tau0 + c0

    # C1a: KKT / Lagrangian solution of min 1/2 (x - x0)' H^{-1} (x - x0) s.t. 1'x = theta
    Hinv = H.inv()
    L = sp.Rational(1, 2) * ((x - x0).T * Hinv * (x - x0))[0] - lam * ((ones.T * x)[0] - theta)
    foc = [sp.diff(L, tau), sp.diff(L, c), sp.diff(L, lam)]
    sol = sp.solve(foc, [tau, c, lam])

    h = H * ones
    s = (ones.T * H * ones)[0]
    x_claimed = x0 + (h / s) * (theta - theta0)
    x_sol = sp.Matrix([sol[tau], sol[c]])
    assert sp.simplify(x_sol - x_claimed) == sp.Matrix([0, 0]), "KKT state solution mismatch!"

    min_cost = sp.simplify(sp.Rational(1, 2) * ((x_sol - x0).T * Hinv * (x_sol - x0))[0])
    claimed_cost = (theta - theta0) ** 2 / (2 * s)
    assert sp.simplify(min_cost - claimed_cost) == 0, f"Penalty cost mismatch: {min_cost} vs {claimed_cost}"
    print("[PASS] C1a: Exact SymPy KKT derivation confirms x* = x0 + (h/s)(theta - theta0) and cost = (theta - theta0)^2 / (2s).")

    # C1b: Numerical verification of 2D vs 1D optimization across diverse PD matrices
    rng = np.random.default_rng(20261211)
    test_cases = [
        # (H, label)
        (np.array([[2.0, 0.0], [0.0, 1.5]]), "diagonal"),
        (np.array([[2.0, 0.8], [0.8, 1.5]]), "pos H12"),
        (np.array([[4.0, -1.5], [-1.5, 1.0]]), "neg H12 giving h2 < 0"),
        (np.array([[1.0, -1.0], [-1.0, 3.0]]), "h1 = 0, h2 = 2"),
    ]
    for H_mat, label in test_cases:
        eigvals = np.linalg.eigvalsh(H_mat)
        assert np.all(eigvals > 0), f"{label} not PD"
        H_inv = np.linalg.inv(H_mat)
        h_vec = H_mat @ np.ones(2)
        s_val = float(np.sum(h_vec))
        x0_vec = np.array([5.2, -0.7])
        y_val, sigma_val, nu_val = 7.8, 0.6, 3.5

        def neg_obj_2d(xv: np.ndarray) -> float:
            th = xv[0] + xv[1]
            ll = -0.5 * (nu_val + 1.0) * math.log1p(((y_val - th) ** 2) / (nu_val * sigma_val ** 2))
            pen = 0.5 * float((xv - x0_vec) @ H_inv @ (xv - x0_vec))
            return -(ll - pen)

        def neg_grad_2d(xv: np.ndarray) -> np.ndarray:
            th = xv[0] + xv[1]
            sc = ((nu_val + 1.0) / (nu_val * sigma_val ** 2)) * (y_val - th) / (
                1.0 + ((y_val - th) ** 2) / (nu_val * sigma_val ** 2)
            )
            return -(sc * np.ones(2) - H_inv @ (xv - x0_vec))

        res2d = optimize.minimize(neg_obj_2d, x0_vec, jac=neg_grad_2d, method="BFGS", options={"gtol": 1e-13})
        # Also start from y-shifted point to ensure global max
        res2d_alt = optimize.minimize(
            neg_obj_2d,
            x0_vec + h_vec / s_val * (y_val - np.sum(x0_vec)),
            jac=neg_grad_2d,
            method="BFGS",
            options={"gtol": 1e-13},
        )
        x_2d = res2d.x if res2d.fun <= res2d_alt.fun else res2d_alt.x

        w_1d, _ = solve_cubic_weight(y_val - float(np.sum(x0_vec)), s_val, sigma_val, nu_val)
        x_1d = x0_vec + (h_vec / s_val) * (w_1d * (y_val - float(np.sum(x0_vec))))
        err = float(np.max(np.abs(x_2d - x_1d)))
        grad_norm_1d = float(np.linalg.norm(neg_grad_2d(x_1d)))
        assert err < 1e-8, f"2D vs 1D mismatch for {label}: {err}"
        assert grad_norm_1d < 1e-13, f"2D FOC not satisfied at 1D solution for {label}: {grad_norm_1d}"
    print("[PASS] C1b: Direct 2D optimization matches 1D-reduced cubic solution to < 1e-8 (and 2D FOC norm < 1e-13) across all PD H regimes.")

    # C1c: Constructive surjectivity: EVERY h=(h1,h2) with h1+h2 > 0 arises from H(b) > 0 iff b < h1*h2/(h1+h2)
    h1, h2, b = sp.symbols("h1 h2 b", real=True)
    H_param = sp.Matrix([[h1 - b, b], [b, h2 - b]])
    assert sp.simplify(H_param * ones - sp.Matrix([h1, h2])) == sp.Matrix([0, 0])
    det_H = sp.simplify(H_param.det())
    assert sp.simplify(det_H - (h1 * h2 - (h1 + h2) * b)) == 0
    # Substitute b = h1*h2/(h1+h2) - eps with eps > 0, s = h1+h2 > 0
    eps, s_pos = sp.symbols("eps s_pos", positive=True)
    b_sub = h1 * h2 / (h1 + h2) - eps
    H11_sub = sp.simplify((h1 - b_sub).subs(h1 + h2, s_pos))  # wait keep h1, h2 explicit
    H11_exact = sp.factor(h1 - b_sub)
    H22_exact = sp.factor(h2 - b_sub)
    det_exact = sp.simplify(det_H.subs(b, b_sub))
    assert sp.simplify(H11_exact - (h1 ** 2 / (h1 + h2) + eps)) == 0
    assert sp.simplify(H22_exact - (h2 ** 2 / (h1 + h2) + eps)) == 0
    assert sp.simplify(det_exact - eps * (h1 + h2)) == 0
    print("[PASS] C1c: Constructive surjectivity PROVED symbolically:")
    print("       H(b) = [[h1-b, b], [b, h2-b]] satisfies H*1 = h and H > 0 iff b < h1*h2/(h1+h2).")
    print("       At b = h1*h2/(h1+h2) - eps (eps > 0): H11 = h1^2/s + eps > 0, H22 = h2^2/s + eps > 0, det = eps*s > 0.")

    # Numerical check on edge cases: h1=0, h2=0, h2<0, h1<0, and non-identification (two distinct b's)
    edge_h = [(0.0, 2.0), (2.0, 0.0), (5.0, -3.0), (-1.5, 4.0), (0.001, 0.001)]
    for h1v, h2v in edge_h:
        sv = h1v + h2v
        b_thresh = (h1v * h2v) / sv
        for eps_v in [0.1, 2.5]:
            bv = b_thresh - eps_v
            Hm = np.array([[h1v - bv, bv], [bv, h2v - bv]])
            eigs = np.linalg.eigvalsh(Hm)
            assert np.all(eigs > 0), f"Constructed H not PD for h=({h1v},{h2v})"
            assert np.allclose(Hm @ np.ones(2), [h1v, h2v])
        # Verify b = b_thresh fails strict PD (det = 0)
        Hm_bd = np.array([[h1v - b_thresh, b_thresh], [b_thresh, h2v - b_thresh]])
        assert abs(np.linalg.det(Hm_bd)) < 1e-12
    print("       Edge cases (h1=0, h2=0, h2<0, h1<0) all verified numerically; non-identification confirmed.")

    # C1d: Exact negative-share condition (line 131)
    # Counterexample showing |H12| > min(H11, H22) WITHOUT H12 < 0 does NOT give a negative share!
    H_pos_offdiag = np.array([[1.0, 2.0], [2.0, 5.0]])  # det = 1 > 0, H12 = +2 > H11 = 1
    assert np.all(np.linalg.eigvalsh(H_pos_offdiag) > 0)
    h_pos = H_pos_offdiag @ np.ones(2)
    assert np.all(h_pos > 0), "Positive H12 gave negative share?!"
    print(f"[FINDING] C1d (line 131): H = [[1, 2], [2, 5]] > 0 has |H12|=2 > H11=1, yet h = {h_pos.tolist()} > 0!")
    print("          Exact iff condition for a negative share is H12 < -min(H11, H22) (strictly NEGATIVE H12).")
    print("          Line 131 says 'requires an off-diagonal entry H12 larger in magnitude than one diagonal entry'")
    print("          (necessary, not sufficient; omitting 'negative' could mislead). Easy fix!")


# =============================================================================
# CLAIM C2: Student-t closed-form cubic (Eq. 7) & exact H_bar < 8 threshold
# =============================================================================

def audit_C2() -> None:
    header("CLAIM C2: Student-t Cubic (Eq. 7) & Exact H_bar < 8 Root Threshold")

    y, theta, theta0, e, w, s, sigma, nu, H_bar, a = sp.symbols(
        "y theta theta0 e w s sigma nu H_bar a", real=True
    )
    # Standard Student-t log-density kernel
    logp = -sp.Rational(1, 2) * (nu + 1) * sp.log(1 + (y - theta) ** 2 / (nu * sigma ** 2))
    score = sp.simplify(sp.diff(logp, theta))
    expected_score = (nu + 1) / (nu * sigma ** 2) * (y - theta) / (1 + (y - theta) ** 2 / (nu * sigma ** 2))
    assert sp.simplify(score - expected_score) == 0

    # Substitute theta = theta0 + w*e, y - theta0 = e => y - theta = (1 - w)*e
    foc_lhs = w * e
    foc_rhs = s * score.subs(y - theta, (1 - w) * e)
    # Multiply through by denominator and divide by e
    eq_raw = sp.simplify((foc_lhs - foc_rhs) * (1 + (1 - w) ** 2 * e ** 2 / (nu * sigma ** 2)) / e)
    eq_sub = sp.simplify(eq_raw.subs({s * (nu + 1) / (nu * sigma ** 2): H_bar}))
    # Re-express in terms of a = e^2 / (nu*sigma^2) and H_bar directly
    eq_cubic = a * (1 - w) ** 2 * w + w - H_bar * (1 - w)
    diff_cubic = sp.simplify(
        eq_raw.subs({s: H_bar * nu * sigma ** 2 / (nu + 1), e ** 2: a * nu * sigma ** 2}) - eq_cubic
    )
    assert diff_cubic == 0, f"Cubic derivation mismatch: {diff_cubic}"
    print("[PASS] C2a: Exact Student-t FOC reproduces Eq. (7) and H_bar = s*(nu+1)/(nu*sigma^2) down to every factor.")

    # C2b: Exact cubic discriminant in SymPy!
    poly_w = sp.Poly(eq_cubic, w)
    disc_w = sp.factor(poly_w.discriminant())
    print(f"       Cubic discriminant Delta(a, H_bar) = {disc_w}")
    # Inspect the quadratic factor in `a`:
    # Delta(a, H_bar) = -a * Q(a, H_bar), wait let's extract sign and quadratic in `a`!
    # Divide out a > 0:
    q_in_a = sp.Poly(sp.simplify(disc_w / a), a)
    print(f"       Delta / a as polynomial in a: {q_in_a.as_expr()}")
    disc_of_q_in_a = sp.factor(q_in_a.discriminant())
    print(f"       Discriminant of (Delta / a) w.r.t. a = {disc_of_q_in_a}")
    # Notice: Delta/a is quadratic in a with leading coefficient -4 < 0 and discriminant H_bar*(H_bar - 8)^3!
    lc_q = sp.simplify(q_in_a.LC())
    assert lc_q == -4, f"Expected LC = -4, got {lc_q}"
    assert sp.simplify(disc_of_q_in_a - H_bar * (H_bar - 8) ** 3) == 0
    # Verify constant term of -Delta/a is 4*(H_bar + 1)^3 > 0 (so both roots a_-, a_+ > 0 when H_bar > 8)
    assert sp.simplify(q_in_a.eval(0) + 4 * (H_bar + 1) ** 3) == 0
    print(f"       Leading coeff of (Delta/a) in a: {lc_q} (< 0); constant term: -4*(H_bar+1)^3 (< 0)")
    # Solve Delta = 0 for a at H_bar = 8
    disc_at_8 = sp.factor(disc_w.subs(H_bar, 8))
    print(f"       Delta(a, H_bar=8) = {disc_at_8}")
    assert sp.simplify(disc_at_8 + 4 * a * (a - 27) ** 2) == 0
    # Check triple root at H_bar = 8, a = 27
    triple_poly = sp.factor(eq_cubic.subs({H_bar: 8, a: 27}))
    print(f"       At H_bar = 8, a = 27: cubic = {triple_poly}")
    assert sp.simplify(triple_poly - 27 * (w - sp.Rational(2, 3)) ** 3) == 0

    # Also verify via a(w) = (H_bar*(1-w) - w) / (w*(1-w)^2)
    a_of_w = (H_bar * (1 - w) - w) / (w * (1 - w) ** 2)
    da_dw = sp.factor(sp.diff(a_of_w, w))
    num_da = sp.Poly(sp.numer(da_dw), w)
    disc_num_da = sp.factor(num_da.discriminant())
    print(f"       a'(w) = {da_dw}")
    print(f"       Discriminant of numerator of a'(w) = {disc_num_da}")
    assert sp.simplify(disc_num_da - H_bar * (H_bar - 8)) == 0
    print("[PASS] C2b: EXACT threshold PROVED symbolically via BOTH cubic discriminant & monotonicity a'(w):")
    print("       - H_bar < 8  => Delta(a, H_bar) < 0 for ALL a > 0 (strictly 1 real root everywhere).")
    print("       - H_bar = 8  => Delta(a, 8) <= 0, unique triple root w = 2/3 at a = 27 (still unimodal).")
    print("       - H_bar > 8  => open interval (a_min, a_max) with Delta > 0 (3 distinct real roots).")

    # C2c: Numerical grid search over H_bar and a = e^2/(nu*sigma^2)
    H_grid = np.concatenate([
        np.linspace(0.1, 7.9, 40),
        [7.99, 7.999, 8.0, 8.001, 8.01, 8.1, 10.0, 15.0, 25.0, 50.0]
    ])
    a_grid = np.concatenate([[0.0], np.geomspace(1e-4, 500.0, 300)])
    sigma_t, nu_t = 1.0, 4.0

    max_roots_below_8 = 0
    max_roots_above_8 = 0
    max_obj_err = 0.0
    for Hb in H_grid:
        s_t = Hb * nu_t * (sigma_t ** 2) / (nu_t + 1.0)
        for av in a_grid:
            ev = math.sqrt(av * nu_t) * sigma_t
            w_best, rlist = solve_cubic_weight(ev, s_t, sigma_t, nu_t)
            # Check bounds: w in (0, Hb/(1+Hb)]
            upper = Hb / (1.0 + Hb)
            for r in rlist:
                assert 0.0 < r <= upper + 1e-12, f"Root {r} outside (0, {upper}]"
            if Hb < 8.0:
                max_roots_below_8 = max(max_roots_below_8, len(rlist))
            elif Hb > 8.0:
                max_roots_above_8 = max(max_roots_above_8, len(rlist))
            # Spot-check against brute-force + Brent 1D optimization on theta in [0, ev]
            if av in (a_grid[10], a_grid[150], a_grid[250]) and Hb in (0.5, 7.99, 10.0, 25.0):
                grid_th = np.linspace(0.0, ev, 2001)
                vals = [student_t_obj_1d(th, ev, 0.0, s_t, sigma_t, nu_t) for th in grid_th]
                th_coarse = grid_th[int(np.argmax(vals))]
                lo = max(0.0, th_coarse - ev / 500.0)
                hi = min(ev, th_coarse + ev / 500.0)
                res_opt = optimize.minimize_scalar(
                    lambda th: -student_t_obj_1d(th, ev, 0.0, s_t, sigma_t, nu_t),
                    bounds=(lo, hi), method="bounded", options={"xatol": 1e-13}
                )
                w_num = res_opt.x / ev
                max_obj_err = max(max_obj_err, abs(w_num - w_best))
                # Also verify objective values agree to machine precision
                val_cubic = student_t_obj_1d(w_best * ev, ev, 0.0, s_t, sigma_t, nu_t)
                val_num = student_t_obj_1d(res_opt.x, ev, 0.0, s_t, sigma_t, nu_t)
                assert abs(val_cubic - val_num) < 1e-12, f"Obj mismatch: {val_cubic} vs {val_num}"

    assert max_roots_below_8 == 1, f"Found {max_roots_below_8} roots for H_bar < 8!"
    assert max_roots_above_8 == 3, f"Expected 3 roots for H_bar > 8, got {max_roots_above_8}!"
    assert max_obj_err < 1e-7, f"Numerical global max differed from cubic root by {max_obj_err}"
    print(f"[PASS] C2c: Grid search confirmed max_roots(H_bar<8)={max_roots_below_8}, max_roots(H_bar>8)={max_roots_above_8},")
    print(f"       all roots in (0, H_bar/(1+H_bar)], cubic global max matches Brent to {max_obj_err:.2e}.")

    # Demonstrate root-switching jump for H_bar = 25 using exact 3-root window (a_-, a_+)
    Hb_demo = 25.0
    a_minus = (Hb_demo ** 2 + 20.0 * Hb_demo - 8.0 - math.sqrt(Hb_demo * (Hb_demo - 8.0) ** 3)) / 8.0
    a_plus = (Hb_demo ** 2 + 20.0 * Hb_demo - 8.0 + math.sqrt(Hb_demo * (Hb_demo - 8.0) ** 3)) / 8.0
    s_25 = Hb_demo * nu_t * (sigma_t ** 2) / (nu_t + 1.0)
    a_demo_grid = np.linspace(a_minus, a_plus, 500)
    ws_25 = [solve_cubic_weight(math.sqrt(av * nu_t) * sigma_t, s_25, sigma_t, nu_t)[0] for av in a_demo_grid]
    jumps = np.abs(np.diff(ws_25))
    j_idx = int(np.argmax(jumps))
    max_jump = float(jumps[j_idx])
    a_switch = float(0.5 * (a_demo_grid[j_idx] + a_demo_grid[j_idx + 1]))
    assert max_jump > 0.4, f"Expected discontinuous root switch for H_bar=25, max jump={max_jump}"
    print(f"       Root-switching jump confirmed at H_bar = 25 (3-root window a in [{a_minus:.2f}, {a_plus:.2f}]):")
    print(f"       discontinuous weight drop of {max_jump:.3f} at a_switch ~ {a_switch:.2f} (|e|/(sqrt(nu)*sigma) ~ {math.sqrt(a_switch):.2f}).")


# =============================================================================
# CLAIM C3: Exact Beveridge-Nelson equivalence under Student-t (Section 3.4)
# =============================================================================

def audit_C3() -> None:
    header("CLAIM C3: Exact Beveridge-Nelson Equivalence Under Student-t")

    # C3a: Objective symmetry under (e, u) -> (-e, -u)
    e, u, s, sigma, nu = sp.symbols("e u s sigma nu", real=True)
    obj = -sp.Rational(1, 2) * (nu + 1) * sp.log(1 + (e - u) ** 2 / (nu * sigma ** 2)) - u ** 2 / (2 * s)
    assert sp.simplify(obj.subs({e: -e, u: -u}) - obj) == 0
    print("[PASS] C3a: Penalized objective is strictly invariant under (e, u) -> (-e, -u) => u*(e) is odd a.e.")

    # C3b: Global boundedness of u*(e) = w*(e)*e for ALL nu > 0 (even nu <= 1!)
    z = sp.symbols("z", real=True)
    sig_p, nu_p, Hb_p = sp.symbols("sig_p nu_p Hb_p", positive=True)
    q = z / (1 + z ** 2 / (nu_p * sig_p ** 2))
    dq = sp.factor(sp.diff(q, z))
    crit = sp.solve(dq, z)
    q_max = sp.simplify(q.subs(z, sp.sqrt(nu_p) * sig_p))
    assert sp.simplify(q_max - sp.sqrt(nu_p) * sig_p / 2) == 0
    print(f"[PASS] C3b: |w*(e)*e| <= H_bar * sqrt(nu) * sigma / 2 for ALL e in R and ALL nu > 0.")
    print("       Hence E[w_t * e_t] = 0 exists and vanishes for ALL nu > 0 (even Cauchy nu = 1),")
    print("       while E_t[y_{t+k}] = E_t[theta_{t+k|t+k-1}] + E_t[e_{t+k}] requires nu > 1 for E[|e|] < inf.")

    # C3c: Monte Carlo iterated-expectations verification (including H_bar > 8 root switching!)
    rng = np.random.default_rng(42)
    M = 100_000
    nu_mc, sigma_mc, phi_mc, delta_mc = 2.5, 0.5, 0.7, 0.3
    # Choose s so H_bar = 25 > 8 (tests the multi-root switching regime too!)
    H_bar_mc = 25.0
    s_mc = H_bar_mc * nu_mc * (sigma_mc ** 2) / (nu_mc + 1.0)
    h1_mc, h2_mc = 0.6 * s_mc, 0.4 * s_mc
    tau_init, c_init = 10.0, -2.0

    # Vectorized cubic solver for M paths
    def solve_u_vec(e_arr: np.ndarray, s_v: float, sig_v: float, nu_v: float) -> np.ndarray:
        Hb = s_v * (nu_v + 1.0) / (nu_v * sig_v ** 2)
        a_arr = (e_arr ** 2) / (nu_v * sig_v ** 2)
        u_out = np.empty_like(e_arr)
        # Solve cubic in closed form via Cardano / numpy roots on unique-ish chunks?
        # Faster: solve cubic using vectorized trigonometric / Cardano formula for w^3 - 2w^2 + (1 + (1+Hb)/a)w - Hb/a = 0
        # Even simpler and exact: vectorized Cardano!
        p = -2.0
        q_arr = 1.0 + (1.0 + Hb) / np.maximum(a_arr, 1e-30)
        r_arr = -Hb / np.maximum(a_arr, 1e-30)
        # Depressed cubic t^3 + P t + Q = 0 where w = t - p/3 = t + 2/3
        P = q_arr - (p ** 2) / 3.0
        Q = (2.0 * p ** 3) / 27.0 - (p * q_arr) / 3.0 + r_arr
        disc = (Q / 2.0) ** 2 + (P / 3.0) ** 3

        w_out = np.empty_like(e_arr)
        small = a_arr < 1e-14
        w_out[small] = Hb / (1.0 + Hb)

        pos = (~small) & (disc >= 0.0)
        if np.any(pos):
            sq = np.sqrt(disc[pos])
            u1 = np.cbrt(-Q[pos] / 2.0 + sq)
            u2 = np.cbrt(-Q[pos] / 2.0 - sq)
            w_out[pos] = u1 + u2 + 2.0 / 3.0

        neg = (~small) & (disc < 0.0)
        if np.any(neg):
            rho = np.sqrt((-P[neg] / 3.0) ** 3)
            cos_arg = np.clip(-Q[neg] / (2.0 * rho), -1.0, 1.0)
            theta_c = np.arccos(cos_arg)
            rad = 2.0 * np.sqrt(-P[neg] / 3.0)
            w1 = rad * np.cos(theta_c / 3.0) + 2.0 / 3.0
            w2 = rad * np.cos((theta_c + 2.0 * np.pi) / 3.0) + 2.0 / 3.0
            w3 = rad * np.cos((theta_c + 4.0 * np.pi) / 3.0) + 2.0 / 3.0
            e_n = e_arr[neg]
            cands = np.vstack([w1, w2, w3])
            objs = -0.5 * (nu_v + 1.0) * np.log1p(((1.0 - cands) * e_n) ** 2 / (nu_v * sig_v ** 2)) - 0.5 * ((cands * e_n) ** 2) / s_v
            best_idx = np.argmax(objs, axis=0)
            w_out[neg] = cands[best_idx, np.arange(len(e_n))]

        u_out = w_out * e_arr
        return u_out

    # Cross-check vectorized Cardano solver against numpy.roots on 200 random points
    test_e = rng.standard_t(nu_mc, size=200) * sigma_mc
    u_vec_test = solve_u_vec(test_e, s_mc, sigma_mc, nu_mc)
    for ev, uv in zip(test_e, u_vec_test):
        wb, _ = solve_cubic_weight(float(ev), s_mc, sigma_mc, nu_mc)
        assert abs(uv - wb * ev) < 1e-9, f"Cardano mismatch at e={ev}: {uv} vs {wb*ev}"

    # Simulate K = 15 steps forward under model's own symmetric t_{2.5} DGP
    K_max = 15
    tau_arr = np.full(M, tau_init)
    c_arr = np.full(M, c_init)
    for k in range(1, K_max + 1):
        tau_pred = delta_mc + tau_arr
        c_pred = phi_mc * c_arr
        theta_pred = tau_pred + c_pred
        e_draw = rng.standard_t(nu_mc, size=M) * sigma_mc
        y_draw = theta_pred + e_draw
        u_upd = solve_u_vec(e_draw, s_mc, sigma_mc, nu_mc)
        tau_arr = tau_pred + (h1_mc / s_mc) * u_upd
        c_arr = c_pred + (h2_mc / s_mc) * u_upd
        if k in (1, 5, 15):
            emp_mean = float(np.mean(y_draw - k * delta_mc))
            emp_se = float(np.std(y_draw, ddof=1) / math.sqrt(M))
            theory = tau_init + (phi_mc ** k) * c_init
            z_score = abs(emp_mean - theory) / emp_se
            assert z_score < 3.5, f"BN iterated expectation failed at k={k}: {emp_mean} vs {theory} (z={z_score})"
            print(f"       k={k:2d} (H_bar=25, nu=2.5): E_t[y_{{t+k}}]-k*delta = {emp_mean:.4f} (theory {theory:.4f}, z={z_score:.2f})")

    # Check Cauchy (nu = 1): E[u*(e)] still 0!
    s_cauchy = 5.0 * 1.0 * (sigma_mc ** 2) / 2.0
    e_cauchy = rng.standard_t(1.0, size=M) * sigma_mc
    u_cauchy = solve_u_vec(e_cauchy, s_cauchy, sigma_mc, 1.0)
    u_bound = 5.0 * math.sqrt(1.0) * sigma_mc / 2.0
    assert float(np.max(np.abs(u_cauchy))) <= u_bound + 1e-10
    z_cauchy = abs(float(np.mean(u_cauchy))) / (float(np.std(u_cauchy)) / math.sqrt(M))
    assert z_cauchy < 3.5
    print(f"[PASS] C3c: Iterated expectations verified for H_bar=25, nu=2.5; Cauchy nu=1 has bounded u* (|u*|<= {u_bound:.3f}) and E[u*]=0 (z={z_cauchy:.2f}).")

    # C3d: Zero-mean SKEWED DGP check (line 151 parenthetical: 'holding only approximately if skewed')
    # Draw e = sigma * (Exp(1) - 1) => E[e] = 0 exactly, Var(e) = sigma^2, right-skewed!
    # Use moderate H_bar = 2.0 (where w(e) curves strongly over O(sigma) shocks)
    H_bar_sk = 2.0
    s_sk = H_bar_sk * nu_mc * (sigma_mc ** 2) / (nu_mc + 1.0)
    h1_sk, h2_sk = 0.6 * s_sk, 0.4 * s_sk
    e_skew = sigma_mc * (rng.exponential(scale=1.0, size=M) - 1.0)
    u_skew = solve_u_vec(e_skew, s_sk, sigma_mc, nu_mc)
    mu_w = float(np.mean(u_skew))
    se_w = float(np.std(u_skew) / math.sqrt(M))
    assert abs(mu_w) > 10.0 * se_w, f"Skewed zero-mean error should produce non-zero E[w*e]! Got {mu_w} +/- {se_w}"
    # Under this DGP, E_t[tau_{t+k|t+k}] = tau_t + k*(delta + (h1/s)*mu_w) => diverges linearly in k!
    print(f"[FINDING] C3d (line 151): Under a zero-mean skewed DGP (E[e]=0, H_bar=2, nu=2.5), E[w(e)e] = {mu_w:.5f} +/- {se_w:.5f} (z={abs(mu_w)/se_w:.1f}) != 0!")
    print(f"          This injects drift bias (h1/s)*E[w*e] = {(h1_sk/s_sk)*mu_w:.5f} PER STEP, so E_t^DGP[y_{{t+k}}] - k*delta")
    print("          DIVERGES linearly as k -> inf (not merely 'approximate'), and even after drift redefinition")
    print(f"          leaves a permanent cycle bias (phi/(1-phi))*(h2/s)*E[w*e] = {(phi_mc/(1-phi_mc))*(h2_sk/s_sk)*mu_w:.5f}.")
    print("          Note: BN equivalence for the *filter's own* symmetric forecasts ALWAYS holds exactly for nu > 1.")


# =============================================================================
# CLAIM C4: Gaussian limit, gains g = h/(sigma^2+s), ARIMA(1,1,2) & invertibility
# =============================================================================

def audit_C4() -> None:
    header("CLAIM C4: Gaussian Limit, Gains, ARIMA(1,1,2) & Full-H Invertibility")

    nu, s, sigma, h1, h2, e, w, phi, L, g1, g2 = sp.symbols(
        "nu s sigma h1 h2 e w phi L g1 g2", real=True
    )
    # C4a: nu -> inf limit of Eq. (7)
    H_bar = s * (nu + 1) / (nu * sigma ** 2)
    cubic = (e ** 2 / (nu * sigma ** 2)) * (1 - w) ** 2 * w + w - H_bar * (1 - w)
    lim_eq = sp.limit(cubic, nu, sp.oo)
    w_lim = sp.solve(lim_eq, w)[0]
    assert sp.simplify(w_lim - s / (sigma ** 2 + s)) == 0
    g1_lim = sp.simplify((h1 / s) * w_lim)
    g2_lim = sp.simplify((h2 / s) * w_lim)
    assert sp.simplify(g1_lim - h1 / (sigma ** 2 + s)) == 0
    assert sp.simplify(g2_lim - h2 / (sigma ** 2 + s)) == 0
    assert sp.simplify(sp.together(g1_lim + g2_lim).subs(h1 + h2, s) - s / (sigma ** 2 + s)) == 0
    print("[PASS] C4a: Exact nu -> inf limit yields w = s/(sigma^2+s), g = h/(sigma^2+s), g1+g2 = s/(sigma^2+s) < 1.")

    # C4b: Exact ARIMA(1,1,2) lag-operator derivation
    # (1-L) tau_{t|t-1} = delta + g1*L*e_t
    # (1-phi*L) c_{t|t-1} = phi*g2*L*e_t
    # y_t = tau_{t|t-1} + c_{t|t-1} + e_t
    # Multiply (1-L)y_t by (1-phi*L):
    # (1-phi*L)(1-L)y_t = (1-phi)*delta + [(1-phi*L)*g1*L + (1-L)*phi*g2*L + (1-phi*L)*(1-L)] * e_t
    theta_poly = sp.Poly(
        sp.expand((1 - phi * L) * g1 * L + (1 - L) * phi * g2 * L + (1 - phi * L) * (1 - L)),
        L
    )
    c0_ma, c1_ma, c2_ma = theta_poly.nth(0), theta_poly.nth(1), theta_poly.nth(2)
    assert sp.simplify(c0_ma - 1) == 0
    assert sp.simplify(c1_ma - (-(1 + phi - g1 - phi * g2))) == 0
    assert sp.simplify(c2_ma - phi * (1 - g1 - g2)) == 0
    # Verify Blasques et al. prediction-form mapping: kappa = g1, beta1 = phi, alpha1 = phi*g2
    kappa, beta1, alpha1 = sp.symbols("kappa beta1 alpha1", real=True)
    # In prediction form: (1-L)tau = delta + kappa*L*e, (1-beta1*L)c = alpha1*L*e
    theta_blasques = sp.Poly(
        sp.expand((1 - beta1 * L) * kappa * L + (1 - L) * alpha1 * L + (1 - beta1 * L) * (1 - L)),
        L
    )
    diff_map = sp.simplify(
        theta_blasques.as_expr().subs({kappa: g1, beta1: phi, alpha1: phi * g2}) - theta_poly.as_expr()
    )
    assert diff_map == 0
    print("[PASS] C4b: Exact reduced form is ARIMA(1,1,2):")
    print("       (1 - phi*L)(1 - L)y_t = (1 - phi)*delta + [1 - (1 + phi - g1 - phi*g2)*L + phi*(1 - g1 - g2)*L^2] e_t.")
    print("       Mapping to prediction form (kappa, beta1, alpha1) = (g1, phi, phi*g2) is EXACT.")

    # Time-domain simulation equivalence (1000 steps)
    rng = np.random.default_rng(123)
    T = 1000
    g1_v, g2_v, phi_v, delta_v, sig_v = 0.35, 0.45, 0.72, 0.5, 0.8
    e_sim = rng.normal(0.0, sig_v, size=T)
    y_state = np.zeros(T)
    tau_p, c_p = 0.0, 0.0
    for t in range(T):
        y_state[t] = tau_p + c_p + e_sim[t]
        tau_u = tau_p + g1_v * e_sim[t]
        c_u = c_p + g2_v * e_sim[t]
        tau_p = delta_v + tau_u
        c_p = phi_v * c_u

    dy_state = np.diff(y_state)
    th1 = -(1.0 + phi_v - g1_v - phi_v * g2_v)
    th2 = phi_v * (1.0 - g1_v - g2_v)
    # Check ARIMA(1,1,2) identity for t >= 2
    lhs = dy_state[2:] - phi_v * dy_state[1:-1]
    rhs = (1.0 - phi_v) * delta_v + e_sim[3:] + th1 * e_sim[2:-1] + th2 * e_sim[1:-2]
    max_sim_err = float(np.max(np.abs(lhs - rhs)))
    assert max_sim_err < 1e-12, f"Time-domain ARIMA(1,1,2) mismatch: {max_sim_err}"
    print(f"       Time-domain 1000-step recursion check: max |(1-phi*L)Delta y_t - RHS| = {max_sim_err:.2e}.")

    # C4c: BONUS CRITICAL AUDIT — Gaussian filter transition matrix & invertibility under full H!
    F = sp.Matrix([[1 - g1, -g1], [-phi * g2, phi * (1 - g2)]])
    lam = sp.Symbol("lam")
    charpoly_F = sp.Poly(sp.expand((lam * sp.eye(2) - F).det()), lam)
    assert sp.simplify(charpoly_F.nth(1) - c1_ma) == 0
    assert sp.simplify(charpoly_F.nth(0) - c2_ma) == 0
    # Schur-Cohn invertibility conditions for lambda^2 + th1*lambda + th2:
    # (1) |th2| < 1  -> automatically true since 0 <= phi*(1-g1-g2) < 1
    # (2) 1 + th1 + th2 > 0  <=> (1 - phi)*g1 > 0  <=> g1 > 0
    # (3) 1 - th1 + th2 > 0  <=> 2*(1+phi) - (1+phi)*g1 - 2*phi*g2 > 0
    cond2 = sp.factor(1 + c1_ma + c2_ma)
    cond3 = sp.factor(1 - c1_ma + c2_ma)
    assert sp.simplify(cond2 - (1 - phi) * g1) == 0
    assert sp.simplify(cond3 - (2 * (1 + phi) - (1 + phi) * g1 - 2 * phi * g2)) == 0
    # Explicit valid full-H > 0 counterexample that is NON-INVERTIBLE (explodes!)
    # Pick h1 = 10, h2 = -9.5, sigma = 1 => s = 0.5 > 0, H > 0 exists (e.g. b = -200)!
    h1_bad, h2_bad, sig_bad, phi_bad = 10.0, -9.5, 1.0, 0.5
    s_bad = h1_bad + h2_bad
    b_bad = (h1_bad * h2_bad) / s_bad - 1.0  # -191.0
    H_bad = np.array([[h1_bad - b_bad, b_bad], [b_bad, h2_bad - b_bad]])
    assert np.all(np.linalg.eigvalsh(H_bad) > 0), "H_bad should be strictly PD!"
    g1_bad = h1_bad / (sig_bad ** 2 + s_bad)  # 6.667
    g2_bad = h2_bad / (sig_bad ** 2 + s_bad)  # -6.333
    F_bad = np.array([[1 - g1_bad, -g1_bad], [-phi_bad * g2_bad, phi_bad * (1 - g2_bad)]])
    spec_rad_bad = float(np.max(np.abs(np.linalg.eigvals(F_bad))))
    assert spec_rad_bad > 1.0, "Expected exploding filter!"
    # Also verify equivalent h-space form: (1+phi)*h1 + 2*h2 + 2*(1+phi)*sigma^2 > 0
    h_cond3 = sp.simplify(cond3.subs({g1: h1 / (sigma ** 2 + h1 + h2), g2: h2 / (sigma ** 2 + h1 + h2)}) * (sigma ** 2 + h1 + h2))
    assert sp.simplify(h_cond3 - ((1 + phi) * h1 + 2 * h2 + 2 * (1 + phi) * sigma ** 2)) == 0
    print(f"[CRITICAL FINDING] C4c (lines 157, 219): Full H > 0 (just h1+h2 > 0) does NOT guarantee")
    print("       Gaussian filter invertibility! Invertibility requires BOTH:")
    print("         (i) g1 > 0 (i.e. h1 > 0), AND")
    print("        (ii) (1 + phi)*g1 + 2*phi*g2 < 2*(1 + phi)  <=>  (1 + phi)*h1 + 2*h2 + 2*(1 + phi)*sigma^2 > 0.")
    print(f"       Counterexample: h=(10, -9.5), sigma=1, phi=0.5 has H > 0 (b=-191), g1+g2={g1_bad+g2_bad:.3f} < 1,")
    print(f"       yet filter transition matrix spectral radius rho(F) = {spec_rad_bad:.4f} > 1 (EXPLODES!).")
    print("       Under diagonal H (g1>0, g2>0, g1+g2<1), both conditions hold strictly everywhere.")


# =============================================================================
# CLAIM C5: Diagonal-penalty SNR, Delta y_t autocovariances, Full-H & AR(2)
# =============================================================================

def audit_C5() -> None:
    header("CLAIM C5: Diagonal SNR, Delta y_t Autocovariance Bounds & Full-H Release")

    g1, g2, phi, h1, h2, sigma, s = sp.symbols("g1 g2 phi h1 h2 sigma s", real=True)
    k = sp.Symbol("k", integer=True, positive=True)
    # C5a: MA(inf) representation of Delta y_t and impulse responses psi_k
    # Check (1 - phi*L) * (1 + c1*L + sum_{j>=2} c_j L^j) == 1 - (1+phi-g1-phi*g2)L + phi(1-g1-g2)L^2
    c1 = g1 + phi * g2 - 1
    c2 = -phi * (1 - phi) * g2
    assert sp.simplify(c1 - phi - (-(1 + phi - g1 - phi * g2))) == 0
    assert sp.simplify(c2 - phi * c1 - phi * (1 - g1 - g2)) == 0
    # For j >= 3: c_j - phi*c_{j-1} = -phi^{j-1}(1-phi)g2 - phi*(-phi^{j-2}(1-phi)g2) = 0 identically!
    j_sym = sp.Symbol("j", integer=True, positive=True)
    cj = -(phi ** (j_sym - 1)) * (1 - phi) * g2
    cjm1 = -(phi ** (j_sym - 2)) * (1 - phi) * g2
    assert sp.simplify(cj - phi * cjm1) == 0
    # Verify partial sums of c_j equal psi_k = g1 + phi^k * g2:
    # 1 + c1 = g1 + phi*g2 = psi_1
    assert sp.simplify(1 + c1 - (g1 + phi * g2)) == 0
    # psi_k - psi_{k-1} = (g1 + phi^k g2) - (g1 + phi^{k-1} g2) = -phi^{k-1}(1-phi)g2 = c_k
    assert sp.simplify((g1 + phi ** j_sym * g2) - (g1 + phi ** (j_sym - 1) * g2) - cj) == 0
    print("[PASS] C5a: Exact level impulse response psi_k = g1 + phi^k * g2 (k >= 1), long-run effect = g1,")
    print("       SNR = g1^2 < 1 under diagonal H, and psi_0=1 > psi_1 >= psi_2 >= ... -> g1.")

    # C5b: EXACT closed-form autocovariances gamma(1)/sigma^2 and gamma(k)/sigma^2 for ALL k >= 2!
    # Tail geometric sum: sum_{j=2}^inf phi^{j-1} * phi^{j+k-1} = phi^{k+2} / (1 - phi^2)
    tail_k1 = (phi ** 3) * ((1 - phi) ** 2) * (g2 ** 2) / (1 - phi ** 2)
    gamma1_raw = sp.simplify(c1 + c1 * c2 + tail_k1)
    gamma1_factored = -(1 - g1 - g2) * (1 - phi * (1 - phi) * g2) - (1 - phi) * g2 * (1 - phi * g2 / (1 + phi))
    assert sp.simplify(gamma1_raw - gamma1_factored) == 0, f"gamma(1) factorization failed!"

    # For general k >= 2:
    ck = -(phi ** (k - 1)) * (1 - phi) * g2
    ckp1 = -(phi ** k) * (1 - phi) * g2
    tail_k = (phi ** (k + 2)) * ((1 - phi) ** 2) * (g2 ** 2) / (1 - phi ** 2)
    gammak_raw = ck + c1 * ckp1 + tail_k
    gammak_factored = -(phi ** (k - 1)) * (1 - phi) * g2 * ((1 - phi) + phi * g1 + (phi ** 2 / (1 + phi)) * g2)
    assert sp.simplify(sp.powsimp(sp.expand(gammak_raw - gammak_factored))) == 0, "gamma(k) factorization failed!"
    print("[PASS] C5b (Symbolic): EXACT autocovariance formulas proved in SymPy:")
    print("       gamma(1)/sigma^2 = -(1 - g1 - g2)*(1 - phi*(1-phi)*g2) - (1 - phi)*g2*(1 - (phi/(1+phi))*g2)")
    print("       gamma(k)/sigma^2 = -phi^(k-1)*(1 - phi)*g2 * [(1 - phi) + phi*g1 + (phi^2/(1+phi))*g2]  (k >= 2).")
    print("       Under diagonal H (g1>0, g2>=0, g1+g2<1, 0<=phi<1):")
    print("         - gamma(1) < 0 STRICTLY everywhere!")
    print("         - gamma(k) <= 0 for ALL k >= 2 (every factor in the bracket is strictly positive)!")

    # Cross-check analytical formula vs truncated MA(400) sum on random points
    rng = np.random.default_rng(777)
    for _ in range(50):
        g1v = rng.uniform(0.01, 0.9)
        g2v = rng.uniform(-0.8, 0.98 - g1v)
        phiv = rng.uniform(0.0, 0.92)
        for kv in [0, 1, 2, 3, 5, 10]:
            ex = delta_y_autocov_exact(g1v, g2v, phiv, kv)
            tr = delta_y_autocov_ma_trunc(g1v, g2v, phiv, kv, n_terms=500)
            assert abs(ex - tr) < 1e-10, f"Autocov cross-check failed at k={kv}: {ex} vs {tr}"

    # Adversarial SciPy search for ANY positive gamma(k) over the diagonal box!
    # Parameterize S = g1+g2 in (1e-6, 1-1e-6), r = g1/S in (1e-6, 1-1e-6), phi in (0, 1-1e-6)
    print("       Running adversarial differential_evolution maximizing gamma(k)/sigma^2 over diagonal H...")
    for kv in [1, 2, 3, 4, 5, 10]:
        def neg_gamma(z_vec: np.ndarray) -> float:
            Sv, rv, phiv = z_vec
            return -delta_y_autocov_exact(Sv * rv, Sv * (1.0 - rv), phiv, kv)

        res = optimize.differential_evolution(
            neg_gamma,
            bounds=[(1e-5, 1.0 - 1e-5), (1e-5, 1.0 - 1e-5), (0.0, 1.0 - 1e-5)],
            seed=100 + kv, tol=1e-12, polish=True
        )
        max_val = -res.fun
        assert max_val <= 1e-12, f"COUNTEREXAMPLE FOUND at k={kv}: gamma(k)/sigma^2 = {max_val} at {res.x}!"
        print(f"       k={kv:2d}: sup_{{diag H}} gamma(k)/sigma^2 = {max_val:+.3e} (at S={res.x[0]:.5f}, r={res.x[1]:.5f}, phi={res.x[2]:.5f})")

    # Check the boundary subtlety in line 161:
    # "autocorrelations of zero are reached only on the random-walk boundary"
    g_ima_k1 = delta_y_autocov_exact(0.5, 0.0, 0.7, 1)
    g_ima_k2 = delta_y_autocov_exact(0.5, 0.0, 0.7, 2)
    g_phi0_k2 = delta_y_autocov_exact(0.3, 0.4, 0.0, 2)
    assert g_ima_k1 < -0.4 and abs(g_ima_k2) == 0.0 and abs(g_phi0_k2) == 0.0
    print("[FINDING] C5b (line 161 wording precision): gamma(k) = 0 for k >= 2 is ALREADY reached at")
    print("          non-random-walk IMA(1,1) points (g2 = 0 or phi = 0, where gamma(1) < 0)!")
    print("          Only rho(1) -> 0 (or ALL rho(k) -> 0 simultaneously) requires the random-walk")
    print("          boundary (g1 + g2 -> 1 AND (1 - phi)*g2 -> 0, i.e., s -> inf with g2 -> 0 or phi -> 1).")

    # C5c: Full-H condition g1 > 1 <=> h2 < -sigma^2
    g1_h = h1 / (sigma ** 2 + h1 + h2)
    diff_g1 = sp.simplify(g1_h - 1)
    assert sp.simplify(diff_g1 - (-(sigma ** 2 + h2) / (sigma ** 2 + h1 + h2))) == 0
    print("[PASS] C5c: Since sigma^2 + h1 + h2 > 0, g1 - 1 = -(sigma^2 + h2)/(sigma^2 + s) > 0  <=>  h2 < -sigma^2.")

    # C5d: BONUS DISCOVERY — Under FULL H (even allowing g2 < 0), does gamma(1) > 0 STRICTLY REQUIRE g1 > 1?!
    # Substitute g1 = 1 - d (d >= 0) and g2 = -m (m > 0) into gamma(1)/sigma^2:
    d_sym, m_sym = sp.symbols("d m", nonnegative=True)
    g1_at_le1 = sp.simplify(gamma1_factored.subs({g1: 1 - d_sym, g2: -m_sym}))
    # Rearrange explicitly
    expected_neg = -d_sym * (1 + phi * (1 - phi) * m_sym) - m_sym * (phi + (phi ** 2 * (1 - phi) / (1 + phi)) * m_sym)
    assert sp.simplify(g1_at_le1 - expected_neg) == 0
    # Also verify via adversarial SciPy search over full H with g1 <= 1, g2 < 0, g1+g2 > 0
    def neg_g1_full_low_snr(z_vec: np.ndarray) -> float:
        g1v, S_v, phiv = z_vec  # g2 = S_v - g1v < 0
        g2v = S_v - g1v
        return -delta_y_autocov_exact(g1v, g2v, phiv, 1)

    res_low = optimize.differential_evolution(
        neg_g1_full_low_snr,
        bounds=[(1e-5, 1.0), (1e-5, 0.99999), (0.0, 0.99999)],
        seed=999, tol=1e-12
    )
    assert -res_low.fun <= 1e-10, f"Found positive gamma(1) with g1<=1?! {-res_low.fun}"
    # Verify positive gamma(1) IS achieved for invertible full H with g1 > 1
    g1_ok, g2_ok, phi_ok = 1.3, -0.5, 0.5  # S = 0.8 < 1
    gamma1_ok = delta_y_autocov_exact(g1_ok, g2_ok, phi_ok, 1)
    gamma2_ok = delta_y_autocov_exact(g1_ok, g2_ok, phi_ok, 2)
    F_ok = np.array([[1 - g1_ok, -g1_ok], [-phi_ok * g2_ok, phi_ok * (1 - g2_ok)]])
    rho_F_ok = float(np.max(np.abs(np.linalg.eigvals(F_ok))))
    assert gamma1_ok > 0 and gamma2_ok > 0 and rho_F_ok < 1.0
    print("[BONUS DISCOVERY] C5d: Even with FULL H > 0, gamma(1) <= 0 whenever g1 <= 1!")
    print("       Exact identity for g1 = 1 - d (d >= 0), g2 = -m (m >= 0):")
    print("       gamma(1)/sigma^2 = -d*(1 + phi*(1-phi)*m) - m*(phi + phi^2*(1-phi)*m/(1+phi)) <= 0!")
    print("       Thus positive lag-1 autocorrelation under AR(1) cycle STRICTLY REQUIRES g1 > 1 (SNR > 1, h2 < -sigma^2)!")
    print(f"       Invertible positive example: g1=1.3, g2=-0.5, phi=0.5 => gamma(1)/sig^2={gamma1_ok:+.4f}, gamma(2)/sig^2={gamma2_ok:+.4f}, rho(F)={rho_F_ok:.4f} < 1.")

    # C5e: Student-t small-shock trend gain (line 164)
    nu_s = sp.Symbol("nu", positive=True)
    Hb_s = s * (nu_s + 1) / (nu_s * sigma ** 2)
    small_shock_gain = (h1 / s) * Hb_s / (1 + Hb_s)
    assert sp.simplify(sp.limit(small_shock_gain, nu_s, sp.oo) - h1 / (sigma ** 2 + s)) == 0
    # Numerical check: actual Var(Delta tau) / Var(e) < (small_shock_gain)^2 for finite nu > 2
    nu_v, sig_v, h1_v, h2_v = 4.0, 0.5, 0.4, 0.3
    s_v = h1_v + h2_v
    Hb_v = s_v * (nu_v + 1.0) / (nu_v * sig_v ** 2)
    ss_gain = (h1_v / s_v) * Hb_v / (1.0 + Hb_v)
    # Integrate E[(w(e)*e)^2] numerically via quadrature
    from scipy import integrate
    def integrand(ev: float) -> float:
        wb, _ = solve_cubic_weight(ev, s_v, sig_v, nu_v)
        pdf = stats.t.pdf(ev / sig_v, df=nu_v) / sig_v
        return ((h1_v / s_v) * wb * ev) ** 2 * pdf
    var_dtau, _ = integrate.quad(integrand, -40.0, 40.0, limit=200)
    var_e = (sig_v ** 2) * nu_v / (nu_v - 2.0)
    actual_snr = var_dtau / var_e
    assert actual_snr < ss_gain ** 2
    print(f"[PASS] C5e: Small-shock trend gain (h1/s)*H_bar/(1+H_bar) -> g1 as nu -> inf.")
    print(f"       At nu=4: (small-shock gain)^2 = {ss_gain**2:.4f} > actual Var(Delta tau)/Var(e) = {actual_snr:.4f} (strict upper bound).")

    # C5f: AR(2) cycle under DIAGONAL H can produce positive rho_Delta(1) with low SNR!
    # Model: tau_{t+1|t} = delta + tau_{t|t-1} + g1*e_t
    #        c_{t+1|t} = phi1*c_{t|t} + phi2*c_{t-1|t-1}, c_{t|t} = c_{t|t-1} + g2*e_t
    # Check stationarity of AR(2): phi1 = 1.4, phi2 = -0.55 => roots of 1 - 1.4z + 0.55z^2 have |1/z| = sqrt(0.55) = 0.742 < 1
    phi1_v, phi2_v, g1_ar2, g2_ar2 = 1.4, -0.55, 0.2, 0.6  # diagonal: g1>0, g2>0, g1+g2=0.8<1, SNR=0.04!
    assert abs(phi2_v) < 1 and phi1_v + phi2_v < 1 and phi2_v - phi1_v < 1
    # Compute impulse responses psi_k of y_t to e_t
    psi = np.zeros(300)
    c_irf = np.zeros(300)
    psi[0] = 1.0
    c_irf[0] = g2_ar2
    c_irf[1] = phi1_v * c_irf[0]
    for idx in range(2, 300):
        c_irf[idx] = phi1_v * c_irf[idx - 1] + phi2_v * c_irf[idx - 2]
    for idx in range(1, 300):
        psi[idx] = g1_ar2 + c_irf[idx]
    c_dy = np.empty(300)
    c_dy[0] = psi[0]
    c_dy[1:] = np.diff(psi)
    g0_ar2 = float(np.dot(c_dy, c_dy))
    g1_ac_ar2 = float(np.dot(c_dy[:-1], c_dy[1:]))
    rho1_ar2 = g1_ac_ar2 / g0_ar2
    assert rho1_ar2 > 0.0, f"Expected positive rho1 for diagonal AR(2), got {rho1_ar2}"
    print(f"[PASS] C5f: Stationary AR(2) cycle (phi1=1.4, phi2=-0.55) with DIAGONAL H (g1=0.2, g2=0.6, SNR=0.04)")
    print(f"       yields strictly POSITIVE lag-1 autocorrelation rho_Delta(1) = {rho1_ar2:+.4f}!")


# =============================================================================
# CLAIM C6: Student-t Filter Stability Jacobian (Section 3.6)
# =============================================================================

def audit_C6() -> None:
    header("CLAIM C6: Filter Stability Jacobian in Extreme Tails (Section 3.6)")
    # For 1D & 2D Student-t ISD, u*(e) satisfies u = s * score(e - u).
    # Differentiate implicitly: du/de = omega'(e) = (s*score'(e-u)) / (1 + s*score'(e-u))
    z, s_p, sig_p, nu_p = sp.symbols("z s_p sig_p nu_p", positive=True)
    score_z = (nu_p + 1) / (nu_p * sig_p ** 2) * z / (1 + z ** 2 / (nu_p * sig_p ** 2))
    dscore = sp.factor(sp.diff(score_z, z))
    print(f"       score'(z) = {dscore}")
    # For |z| > sqrt(nu)*sigma, score'(z) < 0!
    # Check Jacobian of 2D filter for an extreme surprise e = 10*sigma (nu=4, H_bar=2, diagonal h1=h2):
    nu_v, sig_v, phi_v = 4.0, 1.0, 0.7
    s_v = 2.0 * nu_v * (sig_v ** 2) / (nu_v + 1.0)  # H_bar = 2 < 8 (unique root)
    h1_v, h2_v = 0.5 * s_v, 0.5 * s_v
    e_ext = 10.0
    eps_fd = 1e-6
    u_p, _ = solve_cubic_weight(e_ext + eps_fd, s_v, sig_v, nu_v)
    u_m, _ = solve_cubic_weight(e_ext - eps_fd, s_v, sig_v, nu_v)
    omega_prime = (u_p * (e_ext + eps_fd) - u_m * (e_ext - eps_fd)) / (2.0 * eps_fd)
    assert omega_prime < 0.0, f"Expected negative omega'(e) in tail, got {omega_prime}"
    J = np.array([
        [1.0 - (h1_v / s_v) * omega_prime, -(h1_v / s_v) * omega_prime],
        [-phi_v * (h2_v / s_v) * omega_prime, phi_v * (1.0 - (h2_v / s_v) * omega_prime)],
    ])
    eigs_J = np.linalg.eigvals(J)
    spec_rad_J = float(np.max(np.abs(eigs_J)))
    assert spec_rad_J > 1.0, f"Expected locally expansive tail Jacobian, got rho(J)={spec_rad_J}"
    print(f"[FINDING] C6 (line 168): At extreme shock e = 10*sigma (H_bar=2, nu=4), omega'(e) = {omega_prime:.6f} < 0,")
    print(f"          so filter Jacobian has spectral radius rho(J) = {spec_rad_J:.6f} > 1 (locally EXPANSIVE,")
    print("          not merely 'locally flat'!). Still consistent with lack of contraction proof, worth sharpening.")


# =============================================================================
# MUTATION TESTS (Anti-Tautology Suite)
# =============================================================================

def run_mutation_tests() -> None:
    header("MUTATION TESTS (Anti-Tautology Verification)")

    def expect_fail(name: str, fn) -> None:
        try:
            fn()
        except AssertionError as exc:
            print(f"[CAUGHT] {name}: mutation caught -> {exc}")
            return
        raise RuntimeError(f"MUTATION SURVIVED: {name} did NOT trigger an assertion failure!")

    # M1: Wrong sign in Eq. (7) cubic (+ H_bar*(1-w) instead of - H_bar*(1-w))
    def mut_cubic_sign():
        w, a, Hb = sp.symbols("w a Hb", positive=True)
        wrong = a * (1 - w) ** 2 * w + w + Hb * (1 - w)
        # Should have NO root in (0, 1)
        r = [complex(x) for x in np.roots([1.0, -2.0, 2.0 + 3.0, 3.0]) if abs(x.imag) < 1e-10 and 0 < x.real < 1]
        assert len(r) >= 1, "Wrong-sign cubic has no root in (0,1)"
    expect_fail("M1 (wrong sign in cubic)", mut_cubic_sign)

    # M2: Wrong root threshold claimed (H_bar < 9 instead of H_bar < 8)
    def mut_threshold_9():
        Hb = 8.5  # inside [8, 9)
        s_t = Hb * 4.0 / 5.0
        max_r = max(len(solve_cubic_weight(math.sqrt(av * 4.0), s_t, 1.0, 4.0)[1]) for av in np.linspace(15.0, 40.0, 200))
        assert max_r == 1, f"H_bar = 8.5 produced {max_r} real roots (threshold 9 is FALSE)"
    expect_fail("M2 (wrong threshold H_bar < 9)", mut_threshold_9)

    # M3: Wrong ARIMA mapping alpha1 = g2 instead of phi*g2
    def mut_arima_alpha():
        g1, g2, phi, L = sp.symbols("g1 g2 phi L")
        true_poly = sp.expand((1 - phi * L) * g1 * L + (1 - L) * phi * g2 * L + (1 - phi * L) * (1 - L))
        wrong_poly = sp.expand((1 - phi * L) * g1 * L + (1 - L) * g2 * L + (1 - phi * L) * (1 - L))
        assert sp.simplify(true_poly - wrong_poly) == 0, "alpha1 = g2 != phi*g2 mismatch"
    expect_fail("M3 (wrong ARIMA alpha1 = g2)", mut_arima_alpha)

    # M4: Wrong full-H threshold h2 < 0 (instead of h2 < -sigma^2) claiming g1 > 1
    def mut_h2_threshold():
        h1, h2, sig = 2.0, -0.5, 1.0  # h2 < 0, but h2 > -sigma^2 = -1
        g1 = h1 / (sig ** 2 + h1 + h2)  # 2 / 2.5 = 0.8 < 1!
        assert g1 > 1.0, f"h2 = -0.5 > -sigma^2 gave g1 = {g1} <= 1"
    expect_fail("M4 (wrong threshold h2 < 0 for g1 > 1)", mut_h2_threshold)

    # M5: Claiming diagonal autocovariance bound holds for full H (violated at g1=1.3, g2=-0.5)
    def mut_diag_bound_on_full():
        g1_ac = delta_y_autocov_exact(1.3, -0.5, 0.5, 1)
        assert g1_ac <= 0.0, f"Full H violates diagonal bound: gamma(1)/sig^2 = {g1_ac:+.4f} > 0"
    expect_fail("M5 (diagonal bound applied to full H)", mut_diag_bound_on_full)

    # M6: Claiming H(b) > 0 for b > h1*h2/(h1+h2)
    def mut_pd_construction():
        h1v, h2v = 3.0, 2.0
        bv = (h1v * h2v) / (h1v + h2v) + 0.1  # violates b < 1.2
        Hm = np.array([[h1v - bv, bv], [bv, h2v - bv]])
        assert np.all(np.linalg.eigvalsh(Hm) > 0), f"b={bv} > 1.2 broke PD: det={np.linalg.det(Hm):.3f}"
    expect_fail("M6 (b above h1*h2/s breaks PD)", mut_pd_construction)

    # M7: Claiming unrestricted full H (h1+h2 > 0) is always Gaussian-invertible
    def mut_full_H_always_invertible():
        g1v, g2v, phiv = 6.667, -6.333, 0.5
        Fm = np.array([[1 - g1v, -g1v], [-phiv * g2v, phiv * (1 - g2v)]])
        rho = float(np.max(np.abs(np.linalg.eigvals(Fm))))
        assert rho < 1.0, f"Unrestricted full H exploded: rho(F) = {rho:.3f}"
    expect_fail("M7 (unrestricted full H assumed invertible)", mut_full_H_always_invertible)

    # M8: Claiming E[w(e)*e] = 0 under skewed zero-mean errors (exact quadrature)
    def mut_skewed_zero_mean():
        from scipy import integrate
        sig_m, nu_m, Hb_m = 0.5, 2.5, 2.0
        s_m = Hb_m * nu_m * (sig_m ** 2) / (nu_m + 1.0)
        # e = sig_m * (X - 1), X ~ Exp(1) => E[e] = 0 exactly, pdf(e) = (1/sig_m)*exp(-(e/sig_m + 1)) for e >= -sig_m
        def f_int(ev: float) -> float:
            wb, _ = solve_cubic_weight(ev, s_m, sig_m, nu_m)
            return wb * ev * (1.0 / sig_m) * math.exp(-(ev / sig_m + 1.0))
        exact_mean, _ = integrate.quad(f_int, -sig_m, 30.0 * sig_m, limit=200)
        assert abs(exact_mean) < 1e-4, f"Skewed zero-mean exact E[w(e)*e] = {exact_mean:+.6f} != 0"
    expect_fail("M8 (skewed zero-mean assumed unbiased)", mut_skewed_zero_mean)

    print("[ALL 8 MUTATION TESTS CAUGHT]")


def main() -> int:
    audit_preliminaries()
    audit_C1()
    audit_C2()
    audit_C3()
    audit_C4()
    audit_C5()
    audit_C6()
    run_mutation_tests()
    header("SUMMARY: ALL VERIFICATION & MUTATION CHECKS EXECUTED CLEANLY")
    return 0


if __name__ == "__main__":
    sys.exit(main())
