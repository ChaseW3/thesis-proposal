# Stage 4 Proposal Stress-Test & 5-Attacker Cross-Model Red-Team Summary

> **Target Document:** `main.tex` & `references.bib` (Chase Weng, EUR ESE MSc Quantitative Finance, Topic ID27; supervisor **prof. dr. Dick van Dijk**; due **12 December 2026**)  
> **Verification Code:** [`../scripts/verify_proposal_math.py`](../scripts/verify_proposal_math.py) (`python3 scripts/verify_proposal_math.py` → exit 0, 8/8 mutation tests caught)  
> **Related Docs:** [Living Reference Playbook](01_math_llm_playbook.md) · [Execution Blueprint](02_thesis_execution_blueprint.md) · [Reusable SOP](03_reusable_math_llm_sop.md)

---

## 1. Executive Summary & Overall Verdict

The AI-drafted thesis proposal underwent a **two-stage adversarial audit**:
1. **Stage 4A (3-Track Verification):** Track A (SymPy/SciPy math + 8 mutation tests), Track B (Crossref API + primary PDFs + live FRED/ALFRED CSVs), and Track C (deterministic LaTeX/timeline/notation/anti-slop audit).
2. **Stage 4B (5-Attacker Blind Cross-Model Red-Team — 3 Gemini + 2 Claude Opus):** Five independent hostile auditors attacked the Tier-1-patched proposal from scratch without reading earlier audit reports.

**Reassuring Core Result:**
- **0 of 27 references were hallucinated.** Every core algebraic equation in Section 3 (`C1` KKT reduction & constructive $H \succ 0$ surjectivity, `C2` Student-$t$ cubic & exact $\bar H \le 8$ threshold via $\operatorname{Disc}_a(-\Delta/a) = \bar H(\bar H-8)^3$, `C3` Student-$t$ BN equivalence for $\nu > 1$, `C4` Gaussian ARIMA$(1,1,2)$ mapping, `C5` exact closed-form proof that **every non-zero-lag autocovariance of $\Delta y_t$ is $\le 0$ under diagonal $H$**) is **mathematically true**.
- Surprising empirical claims were **verified live** against primary PDFs and FRED: `LangeVanOsVanDijk2026` Table 5 really reports **$\hat H = 23.717$** for the quarterly 3- vs. 6-month T-bill **spread**, April 2020 `UNRATE` (`4.4 → 14.8`, `+10.4` pp) is an exact **8.00×** multiple of the prior record (`+1.3` pp, Oct 1949), and **October 2025 `UNRATE` is genuinely missing** in live FRED due to the Oct 1–Nov 12, 2025 U.S. federal government shutdown suspending the CPS.

**All critical defects below were patched in PR #1 (`audit/tier1-proposal-fixes`, commit `14aeb83`):**

---

## 2. Landmines Caught & Resolved (Tier 1 + Tier 1B)

### 2.1 Critical Bugs Caught in Stage 4A (Tier 1)
| # | Severity | Landmine Caught | Exact Resolution Applied in PR #1 |
| :--- | :--- | :--- | :--- |
| **1** | **CRITICAL (PDF Leak)** | `OrphanidesVanNorden2001` in `references.bib` contained `note = {... (secondary, unverified against the journal)}`, which `plainnat` prints **verbatim in the compiled PDF**. Plus 8 working papers were already published in journals (*REStat*, *JME*, *JEDC*, *EL*, *JEL*, *JAE*, *EJEEP*) and 2 entries (`Harvey2013`, `ClarkWest2007`) were unused. | Stripped leaked note; upgraded all 8 working papers to published `@article` entries while keeping existing citekeys intact; added 4 missing issue numbers; removed 2 unused entries (**exact 25/25 bijection**). |
| **2** | **CRITICAL (Stale Dates)** | Section 5.1 & Table 3 still listed `"Late Nov: Submit proposal"` and `"November 2026--May 2027"` against a `12 December 2026` hand-in (`tab:plan` also unreferenced). | Locked title date to `12 December 2026`; replaced §5.1 + Table 3 with a realistic **12 Dec 2026 → 28 Feb 2027** schedule (May 1 buffer) and referenced `Table~\ref{tab:plan}`. |
| **3** | **CRITICAL (Math `C4c`)** | Estimating full $h=(h_1,h_2)'$ subject only to $h_1+h_2 > 0$ violates Gaussian MA$(2)$ invertibility. Counterexample: $h=(10,-9.5)$, $\sigma=1$, $\phi=0.5$ has $H \succ 0$ ($b=-191$) and $g_1+g_2=1/3<1$, yet **$\rho(F) = 1.8165 > 1$ (explodes!)**. | Added exact Gaussian Schur–Cohn bounds $h_1 > 0$ and $(1+\phi)h_1 + 2h_2 + 2(1+\phi)\sigma^2 > 0$ in §3.4 & §4.3. |
| **4** | **HIGH (Unbacked Claims)** | §3.3 claimed `"preliminary estimates for unemployment \bar H is far above 8"` (contradicting §5.2's `"learning rates may stay moderate"`) and §4.1 cited `0.07`/`0.40` pp ALFRED revision decimals with zero backing code in repo. | Softened both into conditional methodological checks while **keeping** verified Oct 2025 missing `UNRATE` and Apr 2020 8× prior-rise jump. |
| **5** | **FIXABLE (6 Math + Hygiene)** | `P2` Gaussian explicit/implicit equivalence overstatement; `P3` $\bar H > 1$ overshoot boundary; `C1d` missing minus sign in $H_{12} < -\min(H_{11}, H_{22})$; `C5b` IMA$(1,1)$ zero boundary for $k \ge 2$; `C6` redescending tail Jacobian locally expansive ($\rho(J)=1.0495>1$, not merely flat); `\psi` collision (`\psi` params vs. `\psi_k` IRFs); broken `$100\log$`; dead `\todo`/`\newtheorem`; `[h]` floats; wide Eq. (6). | Applied all 6 math fixes; renamed static shape params to `\eta`; fixed `$100\log(\text{GDPC1})$`, `"T-bill spread"`, `"cycle score coefficient \alpha_1"`; stacked `\eqref{eq:reduction}` in `align` (`\label` on numbered line); changed `[h]` → `[htbp]`; stripped dead preamble macros. |

---

### 2.2 Additional Fatal Bug & Design Gaps Caught ONLY by Blind Cross-Model Red-Team (Stage 4B — Tier 1B)

| # | Severity | Red-Team Discovery (Gemini + Claude Opus Independently) | Concrete Counterexample / Evidence | Exact Resolution Applied in PR #1 |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **FATAL** | **Small-shock Student-$t$ Schur–Cohn bound used $\sigma^2$ instead of $\tilde\sigma^2 = \frac{\nu}{\nu+1}\sigma^2$:** Linearising the Student-$t$ update at $e_t=0$ gives $w_0 = \frac{s}{\tilde\sigma^2 + s}$ with $\tilde\sigma^2 = \frac{\nu}{\nu+1}\sigma^2 < \sigma^2$. The Gaussian Schur–Cohn bound admitted locally explosive Student-$t$ filters! | Three independent counterexamples (all passing Gaussian SC2): `(h1=5.6, h2=-5.5, phi=0.5, sigma=1, nu=3)` → $\rho(J_t(0)) = 1.572 > 1$ (explodes to limit cycle); `(5, -4.95, 0.5, 1, 3)` → $\rho(J_t(0)) = 1.294 > 1$; `(9.5, -8.5, 0.5, 1, 3)` → $\rho(J_t(0)) = 1.340$, Lyapunov $\gamma_1 = +0.052 > 0$. | Replaced $\sigma^2$ with $\frac{\nu}{\nu+1}\sigma^2$ in §3.4 & §4.3: $(1+\phi)h_1 + 2h_2 + 2(1+\phi)\frac{\nu}{\nu+1}\sigma^2 > 0$, explicitly noting it is a *local* necessary condition (not sufficient for global stability — positive-Lyapunov local chaos can still occur under full $H$). |
| **2** | **SUPERVISOR-CRITICAL** | **Prof. van Dijk's own Appendix B.1 was ignored:** `LangeVanOsVanDijk2026` Appendix B.1 *does* prove Student-$t$ stability without log-concavity when $\bar H < 8$ and $|\Phi| < 1 - \bar H/8$—which fails at the unit root $\Phi = 1$! | Direct check of `arXiv:2512.02744v3` Appendix B.1. | Explicitly cited Appendix B.1 in §2.1 & §3.6, turning an omission into a sharp statement of the thesis's exact open gap ($\Phi = 1$). |
| **3** | **REAL GAP** | **Skewed-BN "linear divergence" was an artefact of netting $\delta$ instead of mean growth $\mu$:** Netting true mean growth $\mu = \delta + (h_1/s)\mathbb{E}[w_t e_t]$ gives a **constant level shift**, not linear divergence (and for unemployment with $\delta = 0$, implies non-zero mean growth). Also, for $\nu \le 1$, expected location / median BN still equals $\tau_{t|t}$. | Exact algebra + $M=10^5$ MC verification (`E_t y_{t+40} - 40*mu = 2.49` vs `tau + const = 2.45`). | Rewrote §3.4 & §5.2 cleanly to state exact mean-growth shift + constant level shift + $\nu \le 1$ expected-location/median caveat. |
| **4** | **REAL GAP** | **AR(1) Impossibility Theorem + Student-$t$ SNR Upper Bound + KMW Targets:** Under an AR$(1)$ cycle, $\rho_\Delta(1) > 0$ **strictly requires $g_1 > 1$ ($\text{SNR} > 1$) even with full $H$**, so imposed low SNR (`0.02` in KMW 2025 / `0.24` in KMW 2018) can match positive sample ACFs **only under AR(2)**. Also, Student-$t$ actual variance-ratio SNR is 4.5×–56× smaller than the squared small-shock gain at $\nu \in [2.1, 3]$. | SymPy closed-form proof + `differential_evolution` ($\sup_{g_1 \le 1} \gamma(1) = 0$); exact quadrature SNR ratios. | Added exact AR(1) impossibility sentence, KMW `0.02`/`0.24` targets (without clashing with drift $\delta$), and small-shock upper-bound vs. quadrature ($\nu > 2$) clarification in §3.5. |
| **5** | **REAL GAP** | **Discontinuous MLE log-likelihood for $\bar H > 8$:** Root-switching creates jump cliffs in $\mathcal{L}(\xi)$ (up to 246 jumps on $T=900$, single Covid-shock cliff $\Delta L = -7.05$, BFGS failing 7/12 starts). | Executed Cardano/SciPy optimization stress-test (`redteam_nonlinear.py`). | Added explicit note in §4.3 combining derivative-free search (Nelder–Mead / Powell) with local refinement and checking optima lie off switching boundaries. |
| **6** | **REAL GAP** | **Giacomini–White (2006) window & multi-step rules:** GW requires finite estimation windows (invalid on expanding windows; warm-start/full-sample filtering breaks window measurability) and HAC variances for $k > 1$. Multi-step ($k>1$) predictive log scores are best computed via **Rao–Blackwellised simulation** (averaging conditional $t_\nu$ densities, not KDE). | Econometric theory check + $M=10^5$ multi-step verification confirming exact closed-form point/median forecasts. | Restricted GW tests (with HAC for $k>1$, per-window filter re-initialisation, warm+fresh multi-starts) to rolling windows, marked expanding window descriptive only, and specified Rao–Blackwellised $k>1$ log scores (§4.3 & §4.5). |
| **7** | **PRECISION** | Diagonal-component wording (*"neither moves past observation"* fails for component *levels*, e.g. $\tau_{t|t}=10.57>y_t=10$); $0 < g_1+g_2 < 1$ & restricted vs. unrestricted ARIMA$(1,1,2)$; $y_t\mid\mathcal{F}_{t-1}$ vs. dummy $\theta$; triple root at $e_t^2=27\nu\sigma^2$; $\phi=0$ non-identification; pre-1992 Philly Fed GNP; GDP constant-drift vs. KMW dynamic demeaning; 5-filter/4-cell Table 2 caption. | Verified across all 5 red-team scripts. | All patched cleanly in `main.tex` (PR #1). |

---

## 3. Top 5 Questions Prof. dr. Dick van Dijk Is Most Likely to Ask (and Crisp Answers)

1. **"Only $h = H\mathbf{1}$ is identified, so your 'full penalty matrix' just lets $h_2 < 0$. What does the matrix interpretation buy you? And if Blasques et al.'s explicit filter already allows any sign, isn't your explicit-vs-implicit comparison confounded?"**
   - *Answer:* The matrix supplies the penalised-likelihood interpretation and the direct structural analogy to correlated trend–cycle shocks in Morley–Nelson–Zivot (2003). Empirically, we compare explicit and implicit filters under **matched sign restrictions** written in the same $(h, s)$ parameterisation, and Simulation Design 1 can include both ISD and explicit DGPs for a fair comparison.
2. **"Your diagonal filter cannot produce positive first-difference autocorrelation, so free estimation pushes it to the random walk ($\bar H \to \infty$), where our paper shows multiple roots and a discontinuous update. How will you estimate it and get standard errors?"**
   - *Answer:* Reparameterise into $(\bar H, \pi = h_1/s, \phi, \sigma, \nu)$ so $\bar H \le 8$ is a box constraint; use hybrid derivative-free/global optimisation (Nelder–Mead / Powell) plus a profile likelihood over $\bar H$; report both unconstrained and $\bar H \le 8$ fits; and check that optima lie away from switching boundaries rather than trusting raw BFGS/numerical Hessians.
3. **"Unemployment stayed above 10% for four months in 2020. With a fixed split and an unabsorbed residual $r_t$ that has zero persistence, won't your filter ignore the shock and then jump? How can you call that 'better' without ground truth?"**
   - *Answer:* Plot Lange-style impact curves and track month-by-month root selection; report both the persistent cyclical state $c_{t|t}$ and the total transitory deviation $c_{t|t} + r_t$; keep the 2008/2020 episode analysis explicitly descriptive (noting results may legitimately differ between multi-month unemployment and single-quarter GDP), while letting the simulation study (where truth is known) carry formal recovery scoring.
4. **"Why an AR(1) cycle when Blasques et al. select an AR(2) cycle with complex roots (and pre-2020 $\Delta\text{UNRATE}$ ACF peaks at lag 2 at `0.285` vs. `0.115` at lag 1)? And why cite Appendix B.1 of our paper?"**
   - *Answer:* AR(1) + full $H$ is the cleanest parsimonious baseline to isolate the penalty-matrix mechanism—and we proved that under AR(1), positive $\rho_\Delta(1)$ forces $\text{SNR} > 1$ even with full $H$, which directly motivates testing an AR(2) cycle (and we can promote AR(2) to a co-baseline for unemployment if preferred). Appendix B.1's Student-$t$ stability bound $|\Phi| < 1 - \bar H/8$ fails at $\Phi = 1$, pinning down the exact theoretical gap our numerical coalescence study targets.
5. **"Walk me through your forecast evaluation: GW requires finite windows (what about expanding windows, warm starts, and filter initialisation?), what variance estimator do you use for $k > 1$, and which imposed SNR value do you target—`0.24` or `0.02`?"**
   - *Answer:* Expanding-window comparisons are descriptive only; rolling windows re-initialise the filter inside each window and combine warm starts with fresh multi-starts; GW uses HAC variance for $k > 1$ (with closed-form $k=1$ and Rao–Blackwellised simulation $k>1$ predictive log scores); and for GDP we impose KMW (2025)'s `0.02` benchmark with KMW (2018)'s `0.24` as sensitivity, calibrating unemployment's target on pre-2020 data.

---

## 4. Reproducing the Mathematical Audit Locally

```bash
python3 scripts/verify_proposal_math.py
```
Expected result: exit code `0`, confirming `P1–P3`, `C1–C6`, and **8/8 deliberate mutation tests caught**.
