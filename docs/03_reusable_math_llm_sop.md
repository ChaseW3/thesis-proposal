# SOP: AI-Assisted Mathematical, Econometric & Scientific Research and Thesis Execution

## Purpose
Provide a reusable, failure-tested operating system for using LLMs, symbolic/computational engines, and coding agents across the full quantitative research and thesis lifecycle—literature discovery, synthesis, problem scoping, proof development, empirical modeling, multi-layer verification, scientific writing, pre-submission QA, academic integrity, and oral defense—without introducing phantom citations, silent mathematical bugs, AI prose slop, or skill atrophy.

## North Star Metric
**Zero unverified claims, zero phantom citations, and 100% closed-book author mastery** at submission and oral defense—measured by **cost-per-verified-result**, not raw token output or drafting speed.

## Core Principle
**LLMs are high-throughput generators and structural critics, never epistemic authorities.** Every factual, mathematical, statistical, or bibliographic output starts as an unverified hypothesis (`Status [0]`) and earns inclusion only by surviving deterministic checking (primary DBs, CAS/Python execution, compiler linters), **blind cross-model adversarial auditing**, and **human closed-book reconstruction**.

---

## Playbook 1: Grounded Literature Discovery & Citation Hygiene

Never use vanilla LLM recall or unchecked Deep Research agents as a sole citation engine (live-search agents still fabricate 3%–13% of URLs and miss pre-2000 or paywalled prior art).

1. **Safe-by-Design Pointer Pattern:** Use LLMs strictly to translate vague concepts into standard terminology, MSC/JEL codes, or small-case numerical sequences, then query authoritative human-curated indexes (**zbMATH Open**, **MathSciNet**, **Approach0**, **Semantic Scholar**, **OEIS**, **Connected Papers / ResearchRabbit**, **Undermind**).
2. **Must-Find Recall Pilot:** Before trusting any search agent on a research area, verify it surfaces **5–10 known landmark papers**. If it misses landmarks, switch to citation-graph snowballing.
3. **Single Source of Truth Library:** Store every verified paper in **Zotero + Better BibTeX** (auto-synced `references.bib`, exposed to agents via MCP where available). Pull BibTeX metadata exclusively from Crossref, MathSciNet, zbMATH, or arXiv—never from LLM memory.
4. **Committee-Paper & Appendix Mandate:** For any paper authored by a supervisor, co-author, or likely examiner, read the **primary PDF in full—including all technical appendices and tables**—and verify every proposition number, parameter definition, and benchmark statistic verbatim.
5. **Working-Paper-to-Journal Upgrade Pass:** Existence checks alone miss stale preprints. Run a Crossref pass before submission to upgrade working papers that have since appeared in peer-reviewed journals.

---

## Playbook 2: Source-First Literature Synthesis (20–100 Papers)

Never dump 30–100 raw PDFs into one prompt (PDF extractors scramble subscripts/quantifiers, causing silent chunk poisoning and contextual misattribution).

1. **`.tex`-First Ingestion:** Pull raw arXiv `.tex` source bundles (`paperpipe`, `arXiTeX`) and chunk along `\section`, `\begin{theorem}`, and `\begin{proof}` boundaries after expanding custom macros. Fall back to layout/formula-aware OCR (**Mathpix**, **Marker**, **MinerU**, **Nougat**, **Docling**) only for pre-arXiv or scanned PDFs.
2. **4-Stage Deductive Funnel:**
   - **Stage 1 — Per-Paper Extraction Cards:** Extract verbatim main theorems/estimators, *every* explicit and standing hypothesis, symbol dictionary, proof/identification mechanism, and author-stated limitations.
   - **Stage 2 — Unified Notation Harmonization Matrix:** Map colliding symbols, normalization factors, and definition mismatches across papers before combining any results.
   - **Stage 3 — Conditional Theorem-Dependency DAG:** Map Definitions, Lemmas, and Theorems with conditional edges (`proofgraph`, `KnowTeX`, `leanblueprint`) to expose shared bottleneck hypotheses and untransferred methods.
   - **Stage 4 — Methodological Taxonomy & Priority Audit:** Verify earliest original discoverers in primary sources (LLMs systematically misattribute theorems to surveys or famous scholars).

---

## Playbook 3: Problem Scoping & Anti-Sycophancy Gates

Frontier reasoning models fabricate plausible-looking proofs for deliberately false statements at high rates (~29% even on frontier models in `BrokenMath`), and disguise open steps via **Premise Smuggling** (*"by a standard argument"*).

1. **Seed-Paper Grounding:** Never prompt in a vacuum for research topics. Ground ideation in 2–5 recent papers + advisor open questions, perturbing one explicit axis at a time (relaxing a hypothesis, testing a sharp boundary regime, transferring an estimator/method).
2. **Counterexample-First Mandate (Invert the Default Prompt):** Never ask *"How do I prove X?"* first. Always prompt: *"Assume X is FALSE. Construct the simplest counterexample, identify which hidden hypothesis fails, or write a Python/SymPy script to break X in low dimensions and boundary cases."*
3. **Layered Lemma Roadmap (Fail-Safe Scope):** Decompose every project into **Layer 0 (Guaranteed Floor: clean replication + harmonized baseline)**, **Layer 1 (Modular Core: 2–4 independently verifiable lemmas/experiments)**, and **Layer 2 (Stretch Goal)**. Route every shiny mid-project detour into `parking_lot.md` and cap speculative AI leads at a hard 2–3 day time-box.
4. **Tractability & Folklore Vetting:** Audit every promised empirical metric × horizon × model cell for closed-form or computational tractability up front (e.g., multi-step nonlinear forecast densities, finite-window econometric test assumptions), and bring draft roadmaps to domain specialists to screen unwritten **mathematical folklore** dead ends.

---

## Playbook 4: Mathematical Proofs & Empirical/Computational Math

LLMs excel at "search-and-check" tasks (explicit constructions, counterexamples, algebraic expansions, scriptwriting) but default to verbose "ground-up" proving styles and drop sharply on single-shot full proofs.

1. **Lemma Decomposition & Author–Critic Separation:** Propose 2–3 candidate proof/reduction strategies first, pick the cleanest architecture yourself, split into minimal-hypothesis lemmas, and separate drafting from critique across **fresh sessions** (and different model families).
2. **Motivated-Proof Refactoring (Defeating "Theoremoids"):** Whenever an LLM supplies a valid-looking derivation, reverse-engineer the Pólya heuristic (*why* each substitution or decomposition is natural) and refactor opaque chains into conceptual lemmas you can defend cold at a blackboard.
3. **CAS-First Fail-Closed Verification:** Treat LLMs as scriptwriters for deterministic engines (**Python/SymPy/SciPy**, **SageMath**, **GAP**, **PARI/GP**, **Mathematica**, **R/Stata**). Never accept unexecuted algebra:
   - Print symbolic zero checks (`simplify(LHS - RHS) == 0`).
   - Stress-test inequalities and bounds with adversarial global optimizers (`scipy.optimize.differential_evolution`), arbitrary-precision/exact arithmetic (`SymPy.Rational`, `mpmath`), and boundary corners—never trust `float64` or small-$n$ checks alone.
   - **Mutation-Test Every Verification Script:** Deliberately break each theorem/sign/threshold and confirm the test suite fails loudly (eliminating tautological scripts).
4. **Reproducible Empirical & Optimization Discipline:**
   - **Replication Smoke Test First:** Replicate the anchor paper's baseline numbers as an automated `pytest` gate before coding extensions.
   - **Pre-Crisis / Pre-Sample Specification Lock:** Commit tuning choices, window lengths, and burn-ins on a frozen pre-evaluation subsample before inspecting headline episodes.
   - **Optimization & Stability Hygiene:** Check whether nonlinear/regime-switching models create **discontinuous likelihoods** (requiring hybrid derivative-free + local refinement and boundary checks), audit **local vs. global stability** (local eigenvalues do not guarantee global convergence), and audit **econometric test assumptions** (e.g., rolling vs. expanding window validity, HAC multi-step variances, per-window re-initialisation).
   - **Dynamic Code-to-LaTeX Binding:** Scripts emit tables/figures directly to `thesis/build/*.tex` via `Makefile`; zero manual copy-paste of computed numbers.

---

## Playbook 5: Multi-Layer Verification Hierarchy (3 Tiers + Blind Cross-Model Audit)

Escalate every load-bearing claim through proportionate verification layers:

| Layer | Mechanism | When Mandatory | Non-Negotiable Guardrail |
| :--- | :--- | :--- | :--- |
| **Tier 1: Adversarial Informal** | Fresh-session hostile referee + Pessimistic Verification (reject if *any* chunked verifier finds a concrete flaw) + hypothesis/quantifier/boundary trace | **Every theorem, lemma, proposition, and empirical design claim** | Read-only auditor (`qa_report.md`); require concrete counterexample or exact failing line to prevent sycophantic nitpicking. |
| **Tier 2: CAS / Computational Certificates** | Exact SymPy/SageMath proofs, adversarial SciPy optimization, cross-language numerical replication (R/Stata/Python to 6 decimals), finite-difference vs. analytical Jacobians | **Every algebraic identity, inequality, parameter-domain bound, stability claim, and empirical script** | Run **Stability / Invertibility Domain Audits** (sample extreme feasible points inside stated estimation constraints) + mutation tests. |
| **Layer 3: Blind Cross-Model Audit** | Independent second model family (e.g., Claude Opus auditing Gemini/OpenAI output or vice versa) reading **only** the manuscript and primary sources—zero access to prior chats or audit reports | **Before proposal freeze, theory freeze, and final submission** | **Why mandatory:** Single-model iterative patching introduces subtle "false fixes" (e.g., applying a Gaussian variance constant to a non-Gaussian local linearisation). Blind second-family review catches shared blind spots immediately. |
| **Tier 4 (Optional): Surgical Formal Verification** | Lean 4 + Mathlib (`lean-lsp-mcp`, Loogle/LeanSearch, formal provers) on **2–5 fragile, Mathlib-covered lemmas** | **Only** when core definitions already live in Mathlib and timeline permits; **skip** when facing a severe Mathlib gap or tight deadline | Human-audit every signature + fresh-LLM blind back-translation + `#print axioms` + non-vacuity unit test (mitigating the autoformalization semantic gap). |

---

## Playbook 6: Scientific, Econometric & Mathematical Writing with AI

One-shot prompt-to-prose creates uniform LLM voice, weak global coherence, and the empirical **Regression Effect** (zero-shot LLM editors actively degrade already strong scientific drafts).

1. **Human-Skeleton First ("Writing Is Thinking"):** Draw a bright line between *banal writing* (boilerplate formatting, table-note scaffolding) and *important writing* (contribution framing, proofs, mechanisms, limitations). Always write your own structural outline and rough draft first.
2. **"Ask for Comments, Not Rewrites":** Use LLMs as diagnostic readers anchored to explicit canons—and optionally a personal `writing_style.md` extracted from your prior papers—outputting comments or line-level diffs rather than overwriting whole sections:
   - **Paper & Empirical Architecture:** **Cochrane** (inverted-pyramid punchline upfront; 100–150 word abstract stating *findings*, zero lit review; facts before conclusions; cut travelogue), **Keith Head** (5-move Intro: Hook → RQ → Antecedents → Value Added → Roadmap), **Gopen & Swan** (paragraph-by-paragraph Topic Position, Stress Position, Subject–Verb proximity, Known–New linkage).
   - **Mathematical Exposition:** **Halmos** (conversational clarity; don't name unreferenced symbols), **Serre** (brutal economy; never start a sentence with a symbol; separate adjacent math with words; unified theorem counter), **Knuth–Larrabee–Roberts** (punctuate displayed equations; replace ambiguous *"any"* with *"every"*/*"some"*), **Terence Tao** (modular lemmas; front-load main results & sharpness).
3. **Guardrailed 3-Step CoT Table & Figure Narration:** Never ask an LLM to *"summarize Table 2"* directly (triggers significance-star bias, unit/log-scale misreads, causal slippage on OLS, and baseline-mean neglect). Enforce: (1) Sign, exact units & functional form → (2) Economic magnitude as % of baseline mean / fraction of 1 SD → (3) Identification-matched verbs, followed by a programmatic prose-to-table numeric match check.
4. **Section-Level Reverse Outlining:** Feed one section at a time and ask *only* for each paragraph's 1-sentence core claim, cited evidence, and logical role—exposing repetition, tangents, and unbridged inferential leaps that fluent AI prose masks.
5. **Evidence-Aligned Hedging Calibration (Avoid the "Accuracy Prompt Paradox"):** LLMs strip scope qualifiers at ~5× human rates, and generic *"be accurate"* prompts paradoxically *worsen* overgeneralization. Instead, force explicit retention of concrete scope limiters (sample $N$, population, timeframe, regularity/identification conditions) at low temperature, while stripping defensive human throat-clearing (*"it might tentatively appear"*).
6. **Local Git + Modular LaTeX Hygiene:** Draft locally in Git (VS Code / Cursor / Claude Code) with modular `\input{}` chapters, semantic line breaks (**one sentence per line** for 1-line `git diff`s), a single `macros.tex` notation SSOT, `<150`-line `CLAUDE.md`, two-stage whiteboard OCR (verbatim with `[CHECK]` flags *before* polishing), and a 300 DPI PNG visual QA loop for TikZ figures.

---

## Playbook 7: Pre-Submission QA & Defect Removal

### Layer 1 — Deterministic LaTeX & BibTeX Checks (Zero LLM Tokens)
- [ ] Run deterministic compile (`latexmk -pdf -interaction=nonstopmode`) and grep `.log` for `Warning`, `Error`, `Undefined`, `multiply defined`, and `Overfull \hbox` (use `\overfullrule=5pt` in draft mode).
- [ ] Run `chktex` (configured for `cleveref`), `refcheck` (flagging unused `\label{}` and unreferenced tables/equations), and `latexdiff --math-markup=whole` for revision snapshots.
- [ ] **BibTeX & PDF-Leak Gate:** Verify exact 1:1 bijection between `\cite*` keys and `references.bib`, run Crossref/arXiv API existence + WP-to-Journal upgrade checks, **grep all `note`/`annote` fields for internal audit/TODO strings** (which `plainnat` prints verbatim in the PDF!), and visually inspect the rendered PDF bibliography.
- [ ] Strip dead scaffolding (`\todo` macros, unused `\newtheorem`/packages, raw Unicode, stale timeline dates).

### Layer 2 — 5-Pass Fresh-Session Read-Only "Referee 2" Audit
Run in isolated fresh sessions, chunked per theorem/section (never 80 pages at once), outputting `qa_report.md` only:
1. **Pass 1 (Hypotheses, Domains & Edge Cases):** Stated vs. actually invoked properties, parameter domain bounds, degenerate/boundary cases.
2. **Pass 2 (Signs, Constants & Algebra + CAS):** Every identity/inequality backed by executed SymPy/Python spot-checks.
3. **Pass 3 (Cross-References & Circularity):** Verify every `\cref`/`\eqref` target satisfies prerequisites with zero DAG cycles.
4. **Pass 4 (Global Contradiction & Symbol-Collision Sweep):** Extract a manuscript-wide table of all symbols, quantitative claims, and benchmark names to catch collisions (e.g., same Greek letter used for parameters and impulse responses) and contradictions separated by 100+ lines.
5. **Pass 5 (Hostile Devil's Advocate):** Interrogate every *"clearly"*, *"standard"*, *"analogously"*, *"WLOG"*, and every unbacked *"preliminary"* empirical number—requiring either live code/primary-PDF verification or explicit conditional softening.

---

## Playbook 8: Integrity, Anti-Atrophy Defense Gates & Finishing Ops

1. **Academic Integrity & Privacy (Week-1 Alignment):** Across journals and universities, three rules are universal: **AI cannot be an author**, **humans carry 100% liability** (with severe junior-researcher reputation asymmetry), and **substantive AI use requires granular disclosure**. University thesis rules are often stricter than journal policies—verify your department's thesis manual, agree on permitted AI tiers with your advisor in Week 1, keep unpublished drafts on **zero-data-retention / enterprise API** endpoints only, and maintain a running 4-column disclosure table (`Tool & Version | Specific Task | Section / Artifact | Human Verification Method`).
2. **Anti-Atrophy & Oral Defense Gates:** Passive AI delegation induces cognitive debt and collapses comprehension/recall on closed-book defenses, whereas active conceptual inquiry preserves mastery. Enforce five gates:
   - **Draft-First Rule** (pen-and-paper sketch before prompting).
   - **Closed-Book Whiteboard Merge Gate** (reproduce every load-bearing proof's logical spine, key inequalities, and hypothesis necessity from memory before marking it Verified).
   - **Conceptual-Inquiry Persona Only** (ban *"prove X for me"* on core theorems).
   - **Scheduled AI-Detox Blocks** (regular offline solo problem-solving).
   - **Chalk-Talk & Viva Disclosure Rehearsal** (cold board drills + 2-minute candid account of AI usage and independent verification).
3. **Claim-Status State Machine (`STATUS.md`) & Finishing Cadence:**
   - `[0] Conjectured` → `[1] Computationally Tested` (script + commit hash) → `[2] Informally Proved` → `[3] Adversarially Audited, Blind-Cross-Checked & Whiteboard-Verified` → `[4] Formally Verified (Optional)`.
   - *Finishing Rule:* No claim below `[3]` may sit in the dependency cone of a Main Theorem at **Proof & Code Freeze** (set ≥3–4 weeks before submission); anything stuck at `[0]`–`[1]` moves cleanly to *Open Problems / Future Work*.
4. **Tiered Model Routing:** Use long-context/mid-tier models for reading and card extraction → flagship reasoning models for hard lemma search and hostile critique → deterministic CAS/coding agents with prompt caching for implementation and testing → a **distinct second model family** for blind Layer 3 verification. Always reset sessions per lemma to eliminate context rot.

---

## Diagnostic Table

| Symptom / Failure Mode | Root Cause | Immediate Fix |
| :--- | :--- | :--- |
| Phantom or broken citations; stale WPs; leaked audit notes in PDF | Parametric memory, unchecked Deep Research URLs, uninspected `.bib` `note` fields | Ground in zbMATH/MathSciNet/Zotero BBT; run Crossref WP-upgrade + `.bib` `note` grep + visual PDF bibliography check |
| Corrupted equations or dropped standing hypotheses | Raw PDF parsing or dumping 50+ papers into one chat | Ingest raw arXiv `.tex` via 4-stage extraction cards + Notation Harmonization Matrix |
| Weeks lost on a false conjecture or hidden dead end | Mathematical sycophancy (~29% on false claims) & Premise Smuggling | Invert prompts (*assume FALSE*), run CAS counterexample scripts first, time-box 2–3 days, vet folklore with advisor |
| Stated equations pass, yet estimator/filter explodes or fails in edge regimes | Omitted stability/invertibility domain bounds, wrong non-Gaussian local variance, or discontinuous likelihood cliffs | Run **Stability/Invertibility Domain Audit** (sample feasible extremes) + **Blind Cross-Model Audit** + hybrid derivative-free optimization |
| Surprising empirical fact looks like an AI hallucination (or fake "preliminary" numbers slip in) | Gut-check filtering instead of live primary-data verification | Check live primary CSVs/PDFs immediately: keep verified facts, delete or soften every unbacked number lacking repo code |
| Fluent prose with weak global logic, degraded strong drafts, or overclaimed abstracts | One-shot prompt-to-prose, zero-shot editing regression effect, Accuracy Prompt Paradox | Write human skeleton first; **Ask for Comments, Not Rewrites**; run Gopen–Swan + Reverse Outlining + explicit scope-limiter retention |
| Misread regression tables (stars ≠ importance, wrong units, causal verbs on OLS) | Unstructured "summarize this table" prompting | Enforce 3-step CoT narration (units/scale → magnitude vs. mean/SD → identification-matched verbs) + automated prose-to-table check |
| Freezing at the oral defense whiteboard | Cognitive debt & passive delegation ("proof indigestion") | Enforce Draft-First + Closed-Book Whiteboard Merge Gate + motivated-proof refactoring before committing any lemma |

---

## Context for Claude / AI Assistants

Paste the block below into your project root `CLAUDE.md` (keeping total file length <150 lines) or at the start of every fresh research session:

```markdown
# Project Research & Writing Constitution

## Epistemic & Verification Rules
1. Never act as a citation authority. Only cite keys already present in `references.bib`; otherwise write `\cite{TODO_VERIFY}`. Never put audit/TODO comments inside BibTeX `note` fields.
2. Treat every unverified theorem, bound, or empirical number as `Status [0] Conjectured`. Before helping prove a claim, try to falsify it (counterexamples, boundary cases, or executable Python/SymPy checks).
3. Never accept unexecuted algebra or rely solely on text checks: verify identities, Jacobians, and stability/invertibility domains symbolically (SymPy) and numerically (SciPy/exact arithmetic), and mutation-test verification scripts.
4. Check local vs. global assumptions explicitly (e.g., parameter boundaries, non-Gaussian local linearisations, discontinuous likelihoods, econometric window assumptions, closed-form vs. simulation tractability).
5. On audit passes, act as a read-only hostile referee (`qa_report.md` only); never silently weaken a theorem statement or rewrite proofs to make a broken argument compile.

## Scientific, Econometric & Math Writing Rules
6. Follow "Ask for Comments, Not Rewrites": critique structure (Gopen–Swan topic/stress, Cochrane inverted pyramid, Head 5-move intro, Reverse Outline) and output diffs or bulleted comments—never ghostwrite whole sections.
7. BANNED VOCABULARY & STRUCTURES: delve, tapestry, pivotal, crucial, underscore, realm, testament, interplay, foster, bolster, leverage, nuanced, multifaceted, comprehensive, seamless, groundbreaking, profound, serves as, stands as, it is worth noting, "not merely X; rather Y", synonym triplets, subsection recap paragraphs.
8. MATH TYPOGRAPHY: Never start a sentence with a math symbol; separate adjacent inline math with words; use precise quantifiers ("for every"/"for each", never ambiguous "for any"); never insert "clearly"/"obviously"/"straightforwardly"; emit zero raw Unicode math; use semantic line breaks (one sentence per line) and project macros from `macros.tex`.
9. TABLE NARRATION & HEDGING: Before narrating any empirical table, verify (a) sign, exact units, and functional form, (b) economic magnitude vs. baseline mean/SD, and (c) identification-matched verbs. Explicitly preserve all sample, regularity, and external-validity scope limiters (never strip qualifiers in abstracts or introductions).

## Build & Workflow Discipline
10. Run the fixed project build (`./scripts/compile.sh` / `Makefile`) and `pytest` after code/LaTeX changes; never hand-copy computed numbers into `.tex`. Keep sessions stateless per lemma/section to prevent context rot.
```
