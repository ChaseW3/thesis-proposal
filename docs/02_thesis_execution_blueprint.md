# Stage 3 Thesis Execution Blueprint: Two-Component Implicit Score-Driven Filter (Trend–Cycle & Robust BN Decomposition)

> **Student:** Chase Weng (662618) — Erasmus School of Economics (EUR), MSc Econometrics & Management Science: Quantitative Finance  
> **Supervisor:** prof. dr. Dick van Dijk (Topic ID27; co-author of Lange, Van Os, & Van Dijk 2026)  
> **Critical Dates:** Proposal due **12 December 2026** · Target thesis submission **28 February 2027** (<11.5 weeks) · Final deadline **1 May 2027**  
> **Related Docs:** [Living Reference Playbook (9 Buckets)](01_math_llm_playbook.md) · [Reusable SOP](03_reusable_math_llm_sop.md) · [Stage 4 Audit & Red-Team Summary](04_proposal_audit_and_redteam.md)

---

## 1. Strategic Trade-Off Decisions (Locked)

These decisions strip everything irrelevant from the general playbook and lock a single execution strategy built for an applied time-series econometrics thesis under a <3-month deadline and live oral defense.

### 1.1 Lean 4 Verdict: **SKIP Lean 4 — Go All-In on Tier 1 + Tier 2 + Blind Cross-Model Audit**
- **Decision:** Do **not** spend time formalizing proofs in Lean 4.
- **Why:**
  1. **Severe Mathlib Gap:** Score-driven filters, Student-$t$ likelihoods, ARIMA$(1,1,2)$ lag-operator algebra, Beveridge–Nelson long-run expectations, and unit-root time-series asymptotics are largely absent from Mathlib. Formalizing even basic definitions would burn weeks for zero committee credit.
  2. **Deadline Economics (<11.5 weeks):** Every hour fighting Lean toolchain / Mathlib imports steals time from Monte Carlo simulations, ALFRED/Philadelphia Fed real-time vintage code, and whiteboard mastery.
  3. **Committee Incentives:** An ESE Quantitative Finance committee (especially prof. van Dijk) evaluates **crystal-clear hand derivations**, **exact symbolic/numerical replication**, and **clean, reproducible Python code**—not Lean tactic scripts.
- **Replacement Guarantee:** Replace Tier 3 with a hardened **Tier 1 (Fresh-Session 5-Pass Referee 2)** + **Tier 2 (Exact SymPy Symbolic Certificates + Adversarial SciPy Counterexample Search + Mutation-Tested Monte Carlo)** + **Layer 3 (Blind Cross-Model Audit: Gemini + Claude Opus)** + **Closed-Book Whiteboard Defense Gate**.

### 1.2 Layer 3 Blind Cross-Model Audit & "Ask for Comments, Not Rewrites"
Two practices validated directly during Stage 4 are locked in for every thesis chapter:
- **Layer 3 Blind Cross-Model Audit (Gemini + Claude Opus):** A single model family can introduce subtle blind spots—even while fixing a bug (as proved in Stage 4 when our first pass added the Gaussian Schur–Cohn constraint $(1+\phi)h_1 + 2h_2 + 2(1+\phi)\sigma^2 > 0$ to Student-$t$ estimation, and an independent blind cross-model red-team immediately caught the missing $\frac{\nu}{\nu+1}$ effective-variance factor and prof. van Dijk's Appendix B.1 stability bound). Before freezing any theoretical proposition or empirical design section, run an **independent fresh-session hostile audit on a second model family** with zero access to the first model's reasoning or prior audit reports.
- **"Ask for Comments, Not Rewrites" (Scientific & Econometric Writing Rule):** Following Paul Goldsmith-Pinkham and Da Silva et al. (2026, `arXiv:2606.15583` — zero-shot LLM editors degrade already strong drafts via the *regression effect*), own every argument skeleton, derivation, and prose draft yourself. Use LLMs strictly as **structural critics** (Gopen–Swan topic/stress audits, section-level reverse outlines, Cochrane abstract checks, and 3-step CoT table-narration audits verifying units, economic magnitude vs. baseline mean/SD, and prose-to-table numeric match)—never as one-shot ghostwriters.

### 1.3 The "Supervisor-as-Author" Zero-Tolerance Standard
- Because **prof. dr. Dick van Dijk co-authored the anchor paper (`LangeVanOsVanDijk2026`)**, any misquoted Proposition number, fabricated empirical statistic, ignored appendix (such as Appendix B.1), or unverified `.bib` entry will be caught instantly ("juniors take the fall" asymmetry).
- **Hard Rule:** Every claim in any AI-assisted draft starts at Status `[0] Conjectured` until verified directly against (a) the primary PDF/working paper, (b) SymPy/Python execution, or (c) raw FRED/ALFRED/Philadelphia Fed data.

### 1.4 Erasmus School of Economics (EUR) AI Policy, Privacy & Disclosure
- **EUR / ESE Framework (2025–2026):** Under Erasmus University Rotterdam's *Generative AI Usage Guidelines* and ESE Teaching & Examination Regulations (TER/OER), GenAI is permitted as a supporting tool (brainstorming, English editing, code debugging) **only with transparent disclosure** and **100% student responsibility**; delegating core derivations, literature synthesis, or whole sections without authorization constitutes academic fraud. *(Action: Verify the 2025–2026 ESE MSc Econometrics Thesis Manual on Canvas/MyEUR and confirm permitted AI tiers at the proposal meeting with prof. van Dijk.)*
- **Confidentiality Rule:** Never paste unpublished working papers (including non-public drafts of `DonkerVanHeel2025`) or supervisor comments into consumer web LLM tiers with training enabled. Use **opt-out / zero-data-retention API or enterprise settings**.
- **Day-1 Disclosure Log (`STATUS.md`):** Maintain a running 4-column table from today so your final Appendix / Methodological Note writes itself cleanly:
  `| Tool & Version | Specific Task | Thesis Section / Artifact | Human Verification Method |`

### 1.5 End-to-End Execution Workflow

```mermaid
flowchart TD
    A["Stage 4 Complete: Proposal Stress-Test & PR #1 Fixes"] --> B["Proposal Meeting & Prof. van Dijk Alignment"]
    B --> C["M1 Lock: Pre-2020 Spec + Replication of 1-Comp ISD"]
    C --> D["Section 3 Hand Derivations + SymPy Exact Certificates"]
    D --> E{"Whiteboard Gate + Blind Cross-Model Audit Pass?"}
    E -- "Gap / Bug Found" --> D
    E -- "Status [3] Verified" --> F["Python Filter Engine + Mutation-Tested 3-Design Monte Carlo"]
    F --> G["Empirical Pipeline: FRED/ALFRED + Philly Fed Vintages"]
    G --> H["Makefile Auto-Builds LaTeX Tables & Figures"]
    H --> I["Proof & Code Freeze (Feb 7, 2027)"]
    I --> J["Deterministic LaTeX QA + 5-Pass Fresh-Session Referee 2"]
    J --> K["Final Submission (Feb 28, 2027) & Closed-Book Viva Drills"]
```

---

## 2. Verification Plan for the Thesis's Core Mathematical Claims

Every derivation in Section 3 must pass **Tier 1 (Adversarial Hand/LLM Check)**, **Tier 2 (SymPy + Adversarial Numerical Check)**, **Layer 3 (Blind Cross-Model Audit)**, and the **Closed-Book Whiteboard Gate** before moving to Status `[3]` in `STATUS.md`.

| Claim (Proposal Ref) | Exact Mathematical Statement to Verify | Tier 2: SymPy & Numerical Certificate (`scripts/verify_proposal_math.py` & `tests/test_theory.py`) | High-Priority Risk / Trap to Audit | Closed-Book Whiteboard Gate (Viva Prep) |
| :--- | :--- | :--- | :--- | :--- |
| **C1. Full-$H$ Reduction & Non-Identification** (`§3.2`, eqs. 3–6) | Minimizing $\frac{1}{2}(x-x_{t|t-1})'H^{-1}(x-x_{t|t-1})$ s.t. $\mathbf{1}'x=\theta$ gives $x_{t|t}=x_{t|t-1}+\frac{h}{s}(\theta_{t|t}-\theta_{t|t-1})$ with $h=H\mathbf{1}$, $s=h_1+h_2>0$; 3rd entry of $H$ unidentified; **every** $h$ with $h_1+h_2>0$ arises from some $H \succ 0$; negative share iff $H_{12} < -\min(H_{11},H_{22})$. | SymPy KKT/Lagrangian derivation verifying exact step & penalty cost $(\theta-\theta_{t|t-1})^2/(2s)$; symbolic proof that choosing $b < \min(h_1, h_2, \frac{h_1 h_2}{h_1+h_2})$ makes $H=\begin{pmatrix}h_1-b & b\\ b & h_2-b\end{pmatrix} \succ 0$; numerical check of 2D vs. 1D global optimization even under non-concave Student-$t$. | Diagonal $H$ ensures each component moves by a fraction in $(0,1)$ of the surprise (component *levels* can still exceed $y_t$, though total $\theta_{t|t}$ never does); boundary $g_2=0$ is positive semi-definite. | Derive the 2D → 1D reduction in 4 lines on a blank board and construct an explicit $2\times 2$ $H \succ 0$ giving $h_1 > s, h_2 < 0$. |
| **C2. Student-$t$ Cubic & $\bar H \le 8$ Root Switching** (`§3.3`, eq. 8) | For $y_t\mid\mathcal{F}_{t-1} \sim t_\nu(\theta_{t|t-1},\sigma)$, $w_t$ solves $\frac{e_t^2}{\nu\sigma^2}(1-w_t)^2 w_t + w_t - \bar H(1-w_t) = 0$ with $\bar H = s(\nu+1)/(\nu\sigma^2)$; $w_t \in (0, \bar H/(1+\bar H)]$; unique real root iff $\bar H \le 8$ (triple root $w=2/3$ at $\bar H=8, e_t^2=27\nu\sigma^2$); global maximizer switches discontinuously for $\bar H > 8$. | SymPy derivation of FOC; exact cubic discriminant $\operatorname{Disc}_a(-\Delta_{\text{cubic}}/a) = \bar H(\bar H - 8)^3$; Cardano/root-finder vs. 1D Brent global maximization across $\bar H \in (0.1, 50)$. | $\sigma > 0$ is **scale** (not std. dev.); root switching makes the MLE log-likelihood $\mathcal{L}(\xi)$ piecewise smooth with **jump discontinuities** for $\bar H > 8$, requiring derivative-free/hybrid optimization and checking optima lie off switching cliffs. | Derive eq. (8) from the Student-$t$ score, explain why explicit updates overshoot for $\bar H > 1$ while implicit never exceeds $1$, and sketch the bimodal penalized objective when $\bar H > 8$. |
| **C3. Exact BN Equivalence Under Student-$t$ ($\nu > 1$)** (`§3.4`) | $\tau_{t|t} = \lim_{k\to\infty}(\mathbb{E}_t[y_{t+k}] - k\delta)$ under the model's own symmetric $t_\nu$ DGP whenever $\nu > 1$; for $\nu \le 1$, expected location/median BN still equals $\tau_{t|t}$; under skewed density, $\mathbb{E}[w_t e_t]\ne 0$ shifts mean growth to $\delta + (h_1/s)\mathbb{E}[w_t e_t]$ (constant level shift). | Symbolic symmetry + uniform boundedness $|w^*(e)e| \le \bar H\sqrt{\nu}\sigma/2$ for all $\nu > 0$; measure-zero tie set for $\bar H > 8$; Monte Carlo check ($M=10^5$) across $k=1,5,15,40$ and skewed-$t$ verification. | Prove by **law of iterated expectations** for all $k \ge 1$ under the model's own DGP; explain cleanly why netting the true mean growth $\mu = \delta + (h_1/s)\mathbb{E}[w_t e_t]$ yields a constant shift (and non-zero growth for unemployment when $\delta = 0$). | Deliver the 5-step iterated-expectations proof cold on the board and explain why $\nu > 1$ is needed for $\mathbb{E}_t[y_{t+k}]$ even though $w_t e_t$ is bounded for all $\nu > 0$. |
| **C4. Gaussian ARIMA$(1,1,2)$ & Local Schur–Cohn Invertibility** (`§3.4`, eq. 9; `§4.3`) | As $\nu \to \infty$, $0 < g_1+g_2 = s/(\sigma^2+s) < 1$; restricted subset of Blasques et al. (2024) ARIMA$(1,1,2)$ with $(\kappa,\beta_1,\alpha_1)=(g_1,\phi,\phi g_2)$. Full-$H$ invertibility requires $h_1>0$ and $(1+\phi)h_1+2h_2+2(1+\phi)\sigma^2>0$ (Gaussian), or $(1+\phi)h_1+2h_2+2(1+\phi)\frac{\nu}{\nu+1}\sigma^2>0$ (small-shock Student-$t$ local necessary condition). | SymPy lag-operator expansion of $(1-\phi L)(1-L)y_t$; exact Schur–Cohn eigenvalues vs. finite-difference Jacobian $J(0)$ of the nonlinear Student-$t$ filter; unit tests confirming Gaussian-safe / Student-$t$-explosive counterexamples are rejected. | **Validated Stage 4 Catch:** Student-$t$ small-shock linearisation uses $\tilde\sigma^2 = \frac{\nu}{\nu+1}\sigma^2 < \sigma^2$, strictly tighter than Gaussian! Also exclude $\phi=0$ in estimation (unidentified $(h_1,h_2)$ in Gaussian limit) and remember local Schur–Cohn does not guarantee global stability. | Derive the ARIMA$(1,1,2)$ reduced form and Schur–Cohn conditions on the board, and explain why $\tilde\sigma^2 = \frac{\nu}{\nu+1}\sigma^2$ tightens the Student-$t$ bound. |
| **C5. Diagonal-Penalty SNR, $\Delta y_t$ Autocovariances & AR(1) Impossibility** (`§3.5`) | Under diagonal $H$: $\text{SNR}=g_1^2<1$, $\psi_k = g_1+\phi^k g_2$ monotone, $\gamma(1) < 0$ strictly (approaching 0 only on RW boundary) and $\gamma(k) \le 0$ for all $k \ge 2$ (vanishing also at $g_2=0$ or $\phi=0$). Full $H$ allows $g_1>1 \iff h_2<-\sigma^2$ (Gaussian) / $h_2<-\tilde\sigma^2$ (small-shock $t$). **AR(1) Impossibility:** even with full $H$, $\rho_\Delta(1)>0$ strictly requires $g_1 > 1$. | Exact SymPy closed-form $\gamma(1)$ and $\gamma(k\ge 2)$; adversarial `differential_evolution` over diagonal $H$ and over full $H$ with $g_1\le 1$; exact quadrature comparing Student-$t$ variance-ratio SNR against squared small-shock upper bound when $\nu>2$; diagonal AR(2) positive $\rho_\Delta(1)$ certificate. | Imposing a low KMW SNR ($0.02$ or $0.24$) forces $\rho_\Delta(1) \le 0$ under AR$(1)$ even with full $H$—only an AR$(2)$ cycle can combine low SNR with positive $\Delta y_t$ autocorrelation. | Derive $\psi_k$, $\gamma(1)$, and $g_1>1 \iff h_2<-\sigma^2$ on the board, and explain why AR(1) + low SNR cannot match positive macro growth ACFs. |
| **C6. Filter Stability & Appendix B.1 Gap** (`§2.1`, `§3.6`) | `LangeVanOsVanDijk2026` (Thm 1 & App. B.1: $|\Phi|<1-\bar H/8$) and `DonkerVanHeel2025` exclude unit-root Student-$t$ ($\Phi=1$); redescending tails create locally expansive Jacobians ($\rho(J)>1$). Test path coalescence numerically. | Multi-start state perturbation harness across dispersed initial grids on empirical & simulated paths; track $\log\|x_{t|t}^{(i)} - x_{t|t}^{(j)}\|$ decay and empirical Lyapunov exponents (watching for local chaos under full $H$ and finite-sample stranding under small $\bar H$). | Distinguish **local Lyapunov stability** ($\gamma_1 < 0$) from **finite-sample global coalescence** from extreme starting states ($25\sigma$–$50\sigma$). | Explain why strong log-concavity fails for Student-$t$, why Appendix B.1's $|\Phi|<1-\bar H/8$ fails at $\Phi=1$, and why redescending tails yield $\rho(J)>1$. |

---

## 3. Complete Repo, LaTeX, Empirical & Reproducibility Architecture

### 3.1 Unified Thesis-as-Codebase Layout
Draft in a local Git repo (VS Code + `LaTeX Workshop` / Cursor / Claude Code), synced to Overleaf via Git bridge (or `latexdiff` PDF snapshots for supervisor reviews):

```text
msc-thesis-isd/
├── CLAUDE.md                     # <150-line project constitution (rules below)
├── STATUS.md                     # Claim-Status State Machine ([0]-[4]) + EUR AI Disclosure Log
├── Makefile                      # Reproducible build: test -> sim -> empirical -> tables -> PDF
├── pyproject.toml                # Pinned Python, NumPy, SciPy, SymPy, Statsmodels versions
├── config/
│   └── pre2020_lock.yaml         # Frozen spec choices locked on data <= 2019 (anti-Covid-overfit)
├── thesis/
│   ├── main.tex                  # Master shell (\input{} chapters only)
│   ├── preamble.tex              # Packages, cleveref, unified proposition/lemma counter
│   ├── macros.tex                # SSOT notation (\pred, \upd, \Hbar, \R, etc.)
│   ├── references.bib            # Auto-exported from Zotero + Better BibTeX (verified only)
│   ├── chapters/                 # 01_intro.tex .. 06_conclusion.tex (one sentence per line!)
│   └── build/                    # Auto-generated LaTeX tables & PDF figures (NEVER hand-edit)
├── src/
│   ├── data/                     # FRED/ALFRED & Philly Fed downloaders + vintage growth aligner
│   ├── filters/                  # 1-comp & 2-comp explicit/implicit Student-t & Gaussian + KMW/HP
│   ├── estimation/               # Hybrid multi-start MLE (Nelder-Mead/Powell + refine), rolling/expanding
│   ├── sim/                      # 3-design Monte Carlo (ISD+explicit DGP, UC rho=0/-0.9, stability)
│   └── eval/                     # Revisions, MSE/MAE/Rao-Blackwellised log-score, GW+HAC, CBO/NBER
├── tests/
│   ├── test_theory_sympy.py      # Exact symbolic + adversarial numerical certificates (C1-C6)
│   ├── test_lange_replication.py # Smoke test replicating Lange et al. (2026) T-bill spread (H=23.717)
│   └── test_mutations.py         # Mutation tests verifying test suite catches broken signs/specs
└── scripts/
    ├── compile.sh                # Deterministic latexmk -pdf -interaction=nonstopmode
    ├── verify_proposal_math.py   # Proposal symbolic & mutation audit suite
    └── verify_bib.py             # Crossref + arXiv API verifier + .bib note leak checker
```

### 3.2 Tailored `CLAUDE.md` Constitution (Drop-In Core Rules)
Keep `CLAUDE.md` under ~150 lines in repo root with these non-negotiable rules:
1. **Build & Syntax:** Compile strictly via `./scripts/compile.sh`; on error, read `.log`, fix syntax, recompile. Zero raw Unicode math (`α`, `≤`, `∈`, smart quotes). Use semantic line breaks (**one sentence per line**) for clean 1-line `git diff`s.
2. **Macros & Labels:** Always read `thesis/macros.tex` before editing (`\pred{}`, `\upd{}`, etc.). Never silently delete `\label{}` or environments; standardize on `\cref`/`\Cref`.
3. **Zero Citation Fabrication & Zero `.bib` Leaks:** Never emit a `\cite{}` key absent from `thesis/references.bib`; write `\cite{TODO_VERIFY}` if missing. Never put audit notes in BibTeX `note` fields.
4. **Scientific & Econometric Writing ("Ask for Comments, Not Rewrites"):** Follow Gopen–Swan (topic/stress alignment), Cochrane (punchline upfront, facts before conclusions), and Halmos/Serre/Knuth/Tao. Ban RLHF fluff (*delve, pivotal, underscore, tapestry, realm, comprehensive, nuanced, serves as, it is worth noting, not merely X; rather Y*). Never start a sentence with a math symbol. Never narrate a table without verifying units, economic magnitude vs. baseline mean/SD, and identification-matched verbs. Output diffs or bulleted comments—never silent proof/prose rewrites.

### 3.3 Empirical & Reproducibility Guardrails (Econometrics-Specific)
- **Replication Gate First:** Replicate the one-component Student-$t$ ISD filter of `LangeVanOsVanDijk2026` (Table 5 T-bill spread, $\hat H = 23.717$) as an automated unit test (`tests/test_lange_replication.py`).
- **Pre-2020 Specification Lock (`config/pre2020_lock.yaml`):** Commit burn-in length, rolling-window size, KMW SNR target (`0.02` vs. `0.24`), and robustness settings strictly on pre-2020 data before evaluating 2020–2026 outcomes.
- **Data Vintage & Missing-Observation Hygiene:**
  - Pull `UNRATE`, `GDPC1`, `NROU`, `GDPPOT`, `USREC`, `USRECQ`, ALFRED, and Philadelphia Fed `ROUTPUT` (noting pre-1992 vintages cover real GNP) via versioned scripts.
  - Unit-test the missing October 2025 `UNRATE` skip-update branch ($x_{t|t} = x_{t|t-1}$, omitted from log-likelihood).
  - For real-time GDP across vintages, align comparisons in quarterly log-growth rates and/or cycles/gaps (exploiting translation equivariance) to avoid base-year level breaks.
- **Giacomini–White & Optimization Hygiene:** Re-initialise filters inside each rolling window (combining warm starts with fresh multi-starts) so forecasts depend strictly on window data; use HAC variances for $k>1$; keep expanding-window comparisons descriptive only; use hybrid derivative-free (Nelder–Mead / Powell) + local refinement for $\bar H > 8$ likelihood cliffs; compute $k>1$ predictive log scores via **Rao–Blackwellised simulation** averaging conditional Student-$t$ densities.
- **Zero Copy-Paste Tables:** Every parameter estimate, Monte Carlo RMSE, revision statistic, and GW $p$-value must be written by Python scripts into `thesis/build/*.tex` and `\input{}` into chapters via `Makefile`.

---

## 4. Tailored Model-to-Task Routing (Your Exact Stack)

Optimize for **cost-per-verified-result** and zero context rot: always open **fresh stateless sessions per lemma/subtask**, injecting only `CLAUDE.md` + `macros.tex` + the target equations.

| Thesis Subtask | Primary Tool / Model | Secondary Check / Verification | Strict Operational Guardrail |
| :--- | :--- | :--- | :--- |
| **Hard derivations & proof gap-hunting (C1–C6)** | **OpenAI Reasoning** (`o3-pro` / `GPT-5.x` Thinking) | **SymPy + SciPy** + **Blind Claude Opus** second-family audit | Never ask *"Is this right?"* Invert: *"Assume this claim is FALSE; construct a counterexample or missing regularity assumption."* |
| **Python filter/MLE/Monte Carlo/ALFRED engineering** | **Claude Code** (local repo + terminal + `pytest`) | Mutation tests (`test_mutations.py`) + Lange et al. replication test | Require `pytest` green + finite-difference Jacobian check on nonlinear filters + profile likelihood over $\bar H$. |
| **Multi-paper ingestion & PDF/equation cross-checking** | **Gemini Pro** (1M+ context window) + Zotero/BBT | Open primary PDF (incl. Appendices!) to verify exact Propositions & parameter definitions | Verify zero-retention / privacy settings before uploading unpublished working papers (`DonkerVanHeel2025`). |
| **LaTeX drafting, `chktex`, reverse-outlining & style critiques** | **Claude Code** / **Cursor** + VS Code (`LaTeX Workshop`) + Overleaf Git bridge | `chktex`, `refcheck`, `latexdiff --math-markup=whole`, `verify_bib.py` | **Ask for comments, not rewrites**; inspect every edit via 1-line `git diff` for accidental quantifier/sign flips. |
| **Pre-submission 5-Pass Referee 2 + Blind Cross-Model Audit** | **Fresh-session OpenAI Reasoning** (Pass 1, 2, 5) + **Fresh-session Claude Opus** (Pass 3, 4 + Blind Audit) | Executed Python/SymPy numerical spot-checks on every inequality/identity (Pass 2) | Enforce **Read-Only Referee 2**: output `qa_report.md` only; you make every mathematical and prose edit yourself. |

---

## 5. Realistic Finishing Cadence (12 December 2026 → 28 February 2027)

| Milestone | Target Dates | Concrete Exit Gate (No Moving On Until Met) |
| :--- | :--- | :--- |
| **M0 — Proposal Hand-In** | **12 Dec 2026** | Stage 4 Stress-Test & PR #1 merged; clean PDF compiled; submitted to prof. van Dijk. |
| **M1 — Scope, Policy & Replication Lock** | **14–31 Dec 2026** | Proposal meeting done (5-point alignment locked); `C1–C6` at **Status `[3]`** (SymPy + Blind Cross-Model + Whiteboard passed); 1-comp `LangeVanOsVanDijk2026` replication test (`H=23.717`) green; core Python filters & hybrid MLE complete. |
| **M2 — Simulation & Full-Sample Estimation** | **1–18 Jan 2027** | `pre2020_lock.yaml` frozen; 3-design Monte Carlo complete; full-sample unemployment & GDP models (free vs. imposed SNR `0.02`/`0.24`, dynamic-demeaning check) estimated; Literature & Theory chapters drafted. |
| **M3 — Real-Time Evaluation & First Full Draft** | **19 Jan – 7 Feb 2027** | Rolling-window real-time evaluation (with true Philly Fed GDP vintages), GW+HAC tests, Rao–Blackwellised $k>1$ log scores, 2008/2020 episodes, stability checks, and secondary robustness checks (`AR(2)`, expanding window, $\bar H \le 8$) complete; `Makefile` builds all tables/figures; **First Full Draft delivered (7 Feb)**. |
| **M4 — Proof & Code Freeze + QA Audit** | **8–18 Feb 2027** | Supervisor revisions integrated; **hard Proof & Code Freeze**; deterministic LaTeX/BibTeX QA + 5-Pass Fresh-Session Referee 2 + Blind Cross-Model audit complete; EUR AI Disclosure Table finalized. |
| **M5 — Target Submission & Closed-Book Viva Prep** | **19–28 Feb 2027** | Clean documented Python repo + final PDF submitted **28 February 2027**; cold whiteboard drills on `C1–C6` + viva AI reflection rehearsed. *(Mar–Apr 2027 retained as emergency buffer before 1 May 2027 hard deadline.)* |
