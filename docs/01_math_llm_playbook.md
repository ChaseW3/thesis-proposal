# Using LLMs for Math Research & Master's Thesis Execution — Living Reference Playbook

> **Status:** Complete Reference Playbook (9 Buckets — Upgraded with Bucket 9: Scientific & Econometric Writing with AI)  
> **Purpose:** A neutral, practitioner-grounded reference playbook consolidating 2024–2026 empirical benchmarks, mathematician & econometrician workflows, tool comparisons, copy-paste prompt patterns, and verified failure modes across the full quantitative Master's thesis lifecycle. See also the [Tailored Execution Blueprint](02_thesis_execution_blueprint.md) and [Generalized Reusable SOP](03_reusable_math_llm_sop.md).

### Quick Navigation: End-to-End Thesis Lifecycle Map

| Lifecycle Phase | Playbook Bucket | Core Operational Principle | Primary Tooling / Anchors |
| :--- | :--- | :--- | :--- |
| **1. Discovery** | [Bucket 1](#bucket-1-literature-research--grounded-discovery) | Use LLMs as *pointers* to verified math DBs, never as citation authorities | zbMATH Open (MCP), MathSciNet, Approach0, Zotero + BBT + MCP, Undermind |
| **2. Synthesis** | [Bucket 2](#bucket-2-literature-review-synthesis-20100-papers) | Ingest raw `.tex` source (not PDFs) through a 4-stage deductive funnel | `paperpipe`, `arXiTeX`, Mathpix/Marker, PaperQA2, Notation Matrix, DAG |
| **3. Scoping** | [Bucket 3](#bucket-3-structuring-research-directions--thesis-scoping) | Ground in 2–5 seed papers; invert prompts (*disprove first*); build layered lemma DAGs | Counterexample-first prompts, Layered Lemma Tree, Advisor folklore vetting |
| **4. Proving & Computing** | [Bucket 4](#bucket-4-mathematical-proofs--empiricalcomputational-math) | Decompose lemmas, separate Author/Critic, falsify via CAS, digest motivated proofs | ProofCouncil, SymPy/SageMath/GAP/PARI-GP, OEIS, `PatternBoost`/`AlphaEvolve` |
| **5. Verification** | [Bucket 5](#bucket-5-verification-truth--validation-3-tier-hierarchy) | Escalate across 3 tiers: Adversarial Informal → CAS Certificates → Surgical Lean 4 | Pessimistic Verification, `teorth/estimates`, Lean 4 + `lean-lsp-mcp` + Aristotle |
| **6. Writing & LaTeX** | [Bucket 6](#bucket-6-thesis-writing-latexgit-pipelines--anti-slop-style) | Local Git + modular `\input{}` + semantic line breaks + Halmos/Serre/Tao style | VS Code/Cursor/Claude Code, `macros.tex`, `CLAUDE.md`, `quiver`, Mathpix |
| **7. Pre-Submission QA** | [Bucket 7](#bucket-7-pre-submission-qa--getting-mistakes-out) | Run deterministic linters first, then 5 isolated fresh-session Referee 2 passes | `chktex`, `cleveref`+`refcheck`, `latexdiff`, `verify_bib.py`, 5-Pass Audit |
| **8. Ops, Integrity & Stack** | [Bucket 8](#bucket-8-thesis-ops-academic-integrity-defense-readiness--model-stack) | Lock advisor rules early, pass closed-book whiteboard gates, manage SSOT & costs | ETH/Oxford/Leiden norms, `proofgraph`/`KnowTeX`, `STATUS.md`, Tiered Models |
| **9. Scientific & Empirical Writing** | [Bucket 9](#bucket-9-scientific--econometric-writing-with-ai) | Human-skeleton first; "Ask for Comments, Not Rewrites"; CoT table narration & scope-preserving hedging | Gopen–Swan, Cochrane, Head, `MixtapeTools`, `writing_style.md`, Reverse Outlining |

---

## Bucket 1: Literature Research & Grounded Discovery

### 1.1 Empirical Baseline: Why Unchecked LLMs & Deep Research Fail
Audits from 2025–2026 prove that even live search-augmented and "Deep Research" agents cannot serve as standalone citation engines in mathematics:
- **Persistent URL fabrication (`arXiv:2604.03173`):** Across 53,090 URLs on DRBench (10 models/agents) and 168,021 URLs on ExpertQA, **3%–13% of cited URLs are completely fabricated** (absent from live web and Wayback Machine) and **5%–18% fail to resolve**. Deep Research agents emit more citations per query than standard search LLMs yet hallucinate URLs at *higher* rates. Adding a programmatic liveness/Wayback check (`urlhealth`) cuts non-resolving URLs by **6×–79× (to <1%)**.
- **Trajectory error compounding (`DeepHalluBench`, `arXiv:2601.22984`):** Under the **PING Taxonomy** (Propagation, Intent, Noise-induced, Grounding), early query-planning misses propagate silently across multi-step Deep Research syntheses.
- **Large-scale wild contamination (`arXiv:2605.07723`):** An audit of 111M references across 2.5M preprints (arXiv, bioRxiv, SSRN, PMC) estimated **146,932 hallucinated citations in 2025 alone (>12× the pre-LLM baseline)**—clustering disproportionately in **early-career/small teams** and systematically misattributing fake papers to famous scholars.
- **Compound deception (`arXiv:2607.00738`):** *Phantom References* documents blended citations (real authors/venues paired with fabricated titles or mismatched DOIs) surviving top-tier conference peer review.
- **High-profile math false negatives (Terence Tao, Dec 2025):** On **Erdős Problem #1026**, AI Deep Research tools failed to locate prior art; a manual Google Scholar search uncovered the exact theorem in a 2016 paper (Tidor–Wang–Yang, building on Wagner). Conversely, several publicized 2025–2026 "AI solves open Erdős problem" claims were actually obscure prior-art retrievals rather than original proofs.

### 1.2 Mathematical Literature Discovery Tool Matrix

| Tool / Framework | Mechanism | Best Math Use Case | Hallucination Risk | Math-Specific Limits |
| :--- | :--- | :--- | :--- | :--- |
| **zbMATH Open** (+ API / MCP) | Expert math reviews + **MSC 2020** codes | Grounding LLMs in peer-reviewed math; filtering noisy keywords via MSC codes | **Near-zero** (DB-grounded) | Requires API/MCP wiring; published math stronger than bleeding-edge preprints |
| **MathSciNet** | AMS expert reviews & authoritative citation graph | Verifying theorem priority, errata, and author lineages | **Near-zero** | Institutional paywall; weak fuzzy/semantic search |
| **Approach0 / TheoremSearch** | **Operator Tree (OPT)** structural LaTeX search | **Formula-first search:** locating papers containing a specific equation/inequality when you lack its name | **Zero** (structural index) | Narrower corpus than Google/Semantic Scholar; needs clean LaTeX query |
| **Semantic Scholar** | 200M+ paper graph, lexical/dense retrieval, API | Free broad semantic discovery, programmatic citation-graph snowballing | **Low** on IDs; **Moderate** TLDR drift | Weak inline LaTeX parsing; TLDRs flatten theorem hypotheses |
| **Connected Papers / ResearchRabbit** | Co-citation & bibliographic coupling visual graphs | Tracing a theorem's lineage ("prior works" / "derivative works") from seed papers | **Very low** (real graph nodes) | Misses cross-subfield papers citing disjoint communities |
| **Undermind** (`undermind.ai`) | Multi-agent iterative full-text search (~200M+ papers) | **High-recall deep dives** on multi-constraint questions where missing one seminal paper is costly | **Low** on existence; **Moderate** on proof synthesis | Minutes per query; paid; dense pure-math claims need primary-PDF check |
| **Elicit** | Hybrid lexical + sparse/dense (SPLADE) + table extraction (~138M papers) | **Applied/empirical math** (statistics, numerical analysis, OR, ML theory) screening | **Low** on existence; **Moderate** on table errors | Schemas built for empirical studies; **poor fit for pure-math theorems** |
| **PaperQA2** (`arXiv:2409.13740`) | Agentic full-text RAG (Grobid → query expansion → RCS re-ranking → citation traversal) | High-factuality multi-paper QA & **contradiction detection** over a curated local corpus | **Very low** (superhuman on LitQA2) | Compute/API-heavy; PDF/Grobid math layout errors can cascade |
| **OpenScholar** (`arXiv:2411.14199`) | Open-weight RAG over 45M open-access papers + self-feedback | Large-scale open-access synthesis (OpenScholar-8B beats GPT-4o on ScholarQABench citations) | **Very low** vs. frontier chat | Heavy self-hosting infra; weaker on thin cross-disciplinary bridges |
| **LitLLM** (`arXiv:2402.01788`) | Abstract → keyword extraction → re-rank → related-work plan | Fast initial related-work scaffolding | **Moderate** | Abstract-only keywords cause **high false negatives** under divergent math terminology |
| **Deep Research Agents** (OpenAI, Gemini, Perplexity) | Multi-step autonomous web/arXiv search + report synthesis | Scouting unfamiliar subfields, cross-disciplinary terminology mapping, initial reading lists | **High** (3%–13% fabricated URLs; pre-arXiv misses) | Misses pre-2000 & paywalled math; conflates similar theorems; never cite unverified |

### 1.3 Verified Practitioner Discovery Workflows
1. **"Safe-by-Design Pointer" Pattern (Tao — Erdős–OEIS Pipeline, Aug 2025):** Treat unreliable LLM outputs strictly as **pointers into reliable human-curated databases**. Example: use LLM-written code to compute initial terms of an object → query **OEIS** (or zbMATH/MathSciNet/Approach0) → recover forgotten papers → open and verify the primary PDF.
2. **Terminology & MSC-Code Translation ("What Is This Called?"):** Describe a construction, property, or invariant in prose/LaTeX to a frontier LLM (`arXiv:2312.04556`, MathOverflow *"AI for the working (and also the retired) mathematician"*) and ask strictly for *candidate standard names, adjacent subfields, and MSC 2020 codes*. Execute those exact terms in **zbMATH Open**, **MathSciNet**, **arXiv**, or **Approach0**—never trust recalled citations directly.
3. **Zotero + Better BibTeX + Zotero-MCP as Library SSOT:** Store every verified paper in **Zotero**, generate deterministic citekeys (`AuthorYear`) and auto-synced `.bib` files via **Better BibTeX** (`retorquere/zotero-better-bibtex`), and expose the local library to Claude/Cursor via **Zotero MCP** (`54yyyu/zotero-mcp`, `kujenga/zotero-mcp`) or zbMATH MCP skills so agents query verified records rather than parametric memory.
4. **Repository-Bounded Prompting & the "Must-Find" Validation Pilot:**
   - Restrict Deep Research prompts to explicit arXiv categories (`math.NT`, `math.AG`, etc.), date ranges, and exact arXiv IDs/DOIs; run automated DOI/arXiv existence checks on all outputs (see [Bucket 6.6](#66-bibtex-hygiene--anti-hallucination-pipeline)).
   - **Recall Calibration:** Before trusting Undermind, Elicit, or Deep Research on a thesis topic, verify whether your query surfaces **5–10 known "must-find" landmark papers** (from your advisor or a textbook). If recall fails on known landmarks, fall back to citation-graph snowballing (MathSciNet / Connected Papers / ResearchRabbit).

---

## Bucket 2: Literature Review Synthesis (20–100 Papers)

### 2.1 Stop Feeding Raw PDFs: Source-First (`.tex`) Ingestion
Standard PDF parsers (`PyPDF`, `pdfminer`) scramble subscripts, indices, quantifiers, and multi-column equations, causing silent **"chunk poisoning."**
- **Gold Standard — Raw arXiv `.tex` Source:** *AI-Friendly LaTeX* (Tom Verhoeff, `arXiv:2605.22923`, 2026) shows raw `.tex` preserves `\label`/`\ref` topology and theorem/proof boundaries, provided you preprocess to expand custom `\newcommand` macros, strip comments, resolve cross-references, and chunk cleanly along `\section`, `\begin{theorem}`, and `\begin{proof}` boundaries.
  - **`paperpipe`** (`hummat/paperpipe`): CLI database pulling arXiv `.tex` source and exact equations for Claude Code / Codex / Gemini CLI.
  - **`arXiTeX`** (`uw-math-ai/arXiTeX`): Python parser converting raw arXiv `.tex` into structured theorem statements, proofs, preambles, and bibliographies.
  - **`texglot`** (`Mengqi-Lei/texglot`): Batch LaTeX-preserving translation for classic French/German/Russian math literature.
- **Fallback — Layout/Formula-Aware PDF Parsers** (pre-arXiv journals, scanned books):
  - **Commercial highest fidelity:** **Mathpix API** (dense formulas → clean LaTeX/Markdown).
  - **Open-source:** **Nougat** (Meta AI vision transformer), **Marker**, **MinerU**, and **Docling**.

### 2.2 The 4-Stage Deductive Funnel (Scaling 20 → 100 Papers)

> [!WARNING]
> Dumping 50–100 raw papers into one giant prompt or single RAG chat causes attention dilution, lost standing hypotheses, and **contextual hallucination** (real citation attributed to the wrong theorem). Always funnel papers through structured cards first.

1. **Stage 1 — Per-Paper Extraction Cards (All 50–100 Papers):** Batch-process `.tex`/Markdown via Python/MCP scripts to emit one structured card per paper containing: (a) verbatim main theorems + numbers, (b) ambient space & standing hypotheses, (c) core proof mechanism, (d) symbol/notation dictionary, and (e) author-stated open questions/limitations.
   - *NotebookLM 50-Source Workaround:* Split 80–100 papers into **thematic/chapter notebooks** (~30 papers each), or merge thematically grouped extraction cards into consolidated mega-sources while keeping primary files in Zotero.
2. **Stage 2 — Unified Notation Harmonization Matrix:** Subfields routinely collide on symbols ($H, V, X, \mathcal{H}$; Fourier $2\pi$ conventions; strict vs. weak inequalities). Feed Stage 1 notation dictionaries into a long-context model (Claude / Gemini Pro) to build:
   `| Concept / Object | Paper A Symbol & Convention | Paper B Symbol & Convention | Harmonized Thesis Symbol | Subtle Mismatch / Conversion Factor |`
3. **Stage 3 — Literature Theorem-Dependency DAG:** Borrowing Patrick Massot's **`leanblueprint`** paradigm (even for purely informal theses; see DAG tooling in [Bucket 8.4](#84-single-source-of-truth-ssot-claim-status-tracker--finishing-ops)), map Definitions ($D$), Lemmas ($L$), and Theorems ($T$) as a Mermaid/DOT DAG with **conditional edges** (e.g., `Thm B (Paper 2) --[requires compactness H2]--> Lem 1 (Paper 1)`). Query the DAG to expose shared bottleneck hypotheses and untransferred techniques.
4. **Stage 4 — Chronological/Methodological Taxonomy & Priority Audit:**
   - Organize related work by *methodological lineage* rather than an author-by-author laundry list.
   - **Anti-Misattribution Rule:** LLMs disproportionately credit theorems to famous scholars (`arXiv:2605.07723`) or secondary surveys/textbooks rather than original discoverers. For every load-bearing theorem, trace the earliest primary source via MathSciNet / zbMATH Open / Connected Papers "Prior Works" and verify the exact theorem number in the original paper.

### 2.3 Copy-Paste Synthesis Prompts

**Per-Paper Extraction Card (Anti-Fluff):**
```text
Read the provided LaTeX/Markdown source of [Paper]. Do NOT write a prose summary.
Extract strictly:
1. Main Theorem statements verbatim with exact theorem/equation numbers.
2. Every explicit AND implicit hypothesis (domain, regularity, dimension, finiteness, parameter regime). Flag any global standing assumptions declared in Section 1/2.
3. Notation dictionary mapping each symbol to its exact definition.
4. Core proof mechanism (1–2 sentences naming the exact lemmas/inequalities invoked).
5. Verbatim quotes where authors state limitations, sharpness, or open problems.
```

**Cross-Paper Harmonization, DAG & Gap Audit:**
```text
Given these [N] structured paper cards, output:
(a) A Notation & Standing-Assumption Comparison Table flagging incompatible definitions, index shifts, or normalization constants.
(b) A Mermaid Theorem-Dependency DAG showing strict subsumption/generalization relations and conditional hypothesis edges.
(c) A Gap Matrix of (Setting × Hypothesis Relaxation × Proof Method) combinations covered by ZERO papers in this set, explicitly noting whether any paper states that combination is obstructed or false.
```

---

## Bucket 3: Structuring Research Directions & Thesis Scoping

### 3.1 Grounded Scoping Workflows
- **Escape the "Routine Problem" Obsolescence Trap:** Purely mechanical parameter tweaks or routine generalizations solvable in hours by reasoning models are increasingly brittle as thesis topics (`r/math`, *Proofs & Prompts*). Use LLMs to clear the routine baseline fast so you and your advisor can target **conceptual synthesis, sharper structural hypotheses, clean counterexamples, or empirical-to-theoretical bridges**.
- **Seed-Paper "Maze Runner" Loop:** Never prompt in a vacuum (*"Give me a Master's thesis topic in PDEs"* yields clichés that are either trivial or Fields-Medal hard). Instead:
  1. Load **2–5 concrete recent seed papers + advisor open questions**.
  2. Prompt for candidate sub-questions along explicit axes: relaxing one standing hypothesis, testing a sharper boundary regime, transferring Technique $X$ from an adjacent cluster, or checking whether a known counterexample breaks a naive extension.
  3. Immediately run **toy-case / low-dimension computational sanity checks** ([Bucket 4.3](#43-empirical--computational-math-workflows-llms-as-cas-orchestrators)) to kill dead ends in hours instead of months.
- **Fail-Safe Layered Lemma DAG (Blueprint Scoping):** Decompose the candidate thesis goal into three explicit tiers before committing:
  - **Layer 0 (Guaranteed Floor):** Unify/reprove known baseline results under clean harmonized notation + verified toy cases.
  - **Layer 1 (Tractable Core):** 2–4 modular, independently testable intermediate lemmas with explicit dependency edges.
  - **Layer 2 (Stretch Goal):** Full generalization, sharp constant, or removal of the hardest standing hypothesis.
  *(If Layer 2 hits an obstruction at Month 7, Layers 0–1 remain a coherent, defensible Master's thesis.)*
- **Adversarial Committee Simulation:** Load your thesis proposal alongside your advisor's and committee members' papers into a grounded notebook and prompt: *"Identify hidden assumptions, likely 'already known in [adjacent field]' objections, and the single weakest link in this lemma chain."*

### 3.2 Critical Scoping Failure Modes & Countermeasures

| Failure Mode | Evidence / Mechanism | Practitioner Countermeasure |
| :--- | :--- | :--- |
| **Mathematical Sycophancy (29% False-Conjecture Trap)** | **BrokenMath** (`arXiv:2510.04721`): even **GPT-5 fabricated plausible "proofs" for deliberately false theorem statements 29% of the time**. Asking *"Can we prove Conjecture X?"* validates dead ends. | **Invert the default prompt (Counterexample-First):** Always ask *"Assume X is FALSE. Construct the simplest counterexample, identify which hidden hypothesis fails, or find the obstruction in $n=1,2,3$."* |
| **Premise Smuggling ("Proof by Intimidation")** | `arXiv:2606.24902` (*Failure Modes on Research-Level Math*): LLMs hide ungrounded, load-bearing or open claims inside *"by a standard compactness argument"* or *"it is well known that..."* | Force the LLM to expand every "standard/well-known" roadmap step into an **exact theorem name, primary citation, and verbatim hypotheses**, then verify the primary paper. |
| **The "Mathematical Folklore" Blindspot** | Noted by Svetlana Jitomirskaya & Terence Tao: unwritten community consensus on dead-end approaches or equivalences to hard open conjectures is largely absent from training text. | Treat LLM-generated research roadmaps strictly as **draft hypotheses for advisor / MathOverflow vetting**, never as problem validation. |
| **"Guess-and-Check" vs. "Guess-and-Adjust"** | Timothy Gowers: LLMs discard failed attempts wholesale (*guess-and-check*) rather than diagnosing *why* a proof broke and tweaking the definition/statement (*guess-and-adjust*). | Human researcher drives definition refinement and conclusion weakening after diagnosing counterexamples. |
| **Explicit vs. Implicit Goal Decoupling** | Terence Tao (*"New mathematical workflows"*, May 2026): outsourcing framing destroys mathematical taste and literature intuition. | **Tao's Seminar Rule:** Never rely on an AI-surfaced motivation or literature link you cannot coherently present at a blackboard and defend *without* AI. |

---

## Bucket 4: Mathematical Proofs & Empirical/Computational Math

### 4.1 High-Signal Practitioner Proof Workflows
1. **Lemma Decomposition & Blueprint-Driven Proving:** Never prompt for a monolithic proof of a major theorem. Ask for 2–3 distinct high-level proof strategies/reductions first (e.g., induction vs. generating functions vs. spectral/probabilistic reduction), select the cleanest architecture yourself, split into minimal-hypothesis lemmas, and flesh out one lemma at a time. (Backed by *DeepSeek-Prover-V2* `arXiv:2504.21801` RL subgoal decomposition, *LeanArchitect* `arXiv:2601.22554`, and *Goedel-Architect* `arXiv:2606.06468`.)
2. **Author–Critic Councils & Best-of-$N$ Pairwise Judging:**
   - **ProofCouncil** (`arXiv:2607.09474`, Johannes Schmitt et al.): Open-source Author–Critic multi-model council (e.g., GPT + Gemini Pro + Claude) operating over conditional DAGs with Python/CAS execution; achieved top score (**6/10** solutions judged correct up to minor revisions) on Batch 2 of the unpublished research benchmark **First Proof** (`arXiv:2602.05192`).
   - **Pairwise Bradley–Terry Ranking:** The **Open Proof Corpus (OPC)** (`arXiv:2506.21621`, >5,000 human-graded proofs) shows generating $N$ candidate proofs and ranking them via pairwise comparison beats naive single-proof scoring by **+10%–17%**.
   - *Practical habit:* Always run generation and critique in **separate fresh context windows** (and ideally different model families) so the critic is not anchored by the author's chain-of-thought.
3. **Reverse-Engineering "Motivated Proofs" (Defeating Proof Indigestion & "Theoremoids"):**
   - Terence Tao warns of the **"Proof Digestion Crisis"** (AI outputting technically valid proofs humans cannot understand), and Thomas Kahle & Bernd Sturmfels term un-digested AI results **"Theoremoids"** (Sept 2026).
   - Following Timothy Gowers' *"Creating a database of motivated proofs"* (Sept 2025), whenever an LLM produces a valid-looking proof, prompt it to **reverse-engineer the Pólya heuristic** (*why* each substitution, generalization, or decomposition is natural) and refactor opaque chains into conceptual lemmas you can reproduce at a defense whiteboard.

### 4.2 Empirical Capability Boundaries: Where LLMs Excel vs. Fail

| Dimension | Where LLMs Excel | Where LLMs Fail / Struggle | Primary Evidence |
| :--- | :--- | :--- | :--- |
| **Proving Style & Modularity** | Elementary first-principles derivations; filling routine algebraic/analytic steps | **"Ground-up" proving style:** Reproving all 465 propositions of *Euclid's Elements*, frontier LLMs cite foundational axioms/definitions **40%–47.5%** of the time vs. **13%** for humans—skipping modular lemmas and producing verbose, brittle proofs | Xiaokai Li et al. (`arXiv:2611.16527`) |
| **Problem Shape** | **"Search-and-check" tasks:** counterexample hunting, explicit constructions, tightening quantitative bounds, pulling cross-field tools from broad recall | Strategic pruning of dead-end directions; diagnosing *why* a high-level method fails; coherent conceptual theory-building | Timothy Gowers (Aug 2026); Kevin Buzzard (*"Human mathematicians are being outcounterexampled"*, July 2026) |
| **Short Answer vs. Full Proof** | High accuracy on short-answer benchmarks (AIME) and tightly scoped lemmas | Steep drop on single-shot full research proofs (*Proof or Bluff?* on USAMO 2025: most models **<5%**, none **>30%**); fluent LaTeX masking logical leaps | Petrov et al. (`arXiv:2503.21934`); *MathArena* (`arXiv:2505.23281`) |
| **Interactive Collaboration** | Rapid candidate reductions when anchored by external checkers/CAS | **Confident doubling-down:** On specialized research math, models answer incorrectly and wave away corrections (*"Oh, it's totally fine"*), making manual auditing slower than proving from scratch | Joel David Hamkins (2025–2026); MathOverflow consensus |

### 4.3 Empirical & Computational Math Workflows (LLMs as CAS Orchestrators)
Treat LLMs not as mental calculators, but as **high-speed scriptwriters for deterministic engines**: **Python (`numpy`/`scipy`/`mpmath`)**, **SymPy**, **SageMath**, **Mathematica**, **GAP**, **PARI/GP**, and **OEIS**.
1. **Counterexample Hunting Before Proving:** In Terence Tao's late-2025 MathOverflow LCM / highly abundant numbers episode, OEIS confirmed the conjecture up to $n=66$, yet an LLM co-wrote a Python script in minutes that located explicit counterexample parameters matching Tao's asymptotic heuristic. *Rule:* Run small-$n$, random, and extremal/boundary falsification scripts before spending days proving a lemma.
2. **Exact Symbolic "Fail-Closed" Certificates:** Never accept unexecuted LLM algebra. Force executable SymPy/SageMath/GAP/PARI-GP scripts verifying exact rational/polynomial identities (`simplify(LHS - RHS) == 0`), Gröbner bases, resultants, Jacobians, exact $\mathbb{F}_p$ matrix ranks, Kazhdan–Lusztig/$R$-polynomials, or Carlitz–Wieferich invariants.
3. **Adversarial Inequality & Asymptotic Stress-Testing:** Write Python scripts combining random sampling + adversarial corners (near-zero, near-infinity, equal variables, rank-deficient matrices, simplex vertices) + `scipy.optimize.minimize` on $\text{RHS} - \text{LHS}$ to hunt violations. For tedious analytic inequalities, use Terence Tao's lightweight Python+SymPy tactic checker **`teorth/estimates`** (May 2025).
4. **OEIS Sequence-Driven Exploration:** Generate the first 10–20 terms of a combinatorial/number-theoretic object via script → query **OEIS** for closed forms/generating functions/prior art → test recurrences symbolically (cf. *OEIS Open* 2026 and *CounterMATH*).
5. **Evolutionary Construction Discovery (Mini-FunSearch / PatternBoost Loop):** Scaled research frameworks like **PatternBoost** (`arXiv:2411.00566`, alternating local search with transformer retraining on top constructions), **FunSearch** (*Nature* 2024), and **AlphaEvolve** (`arXiv:2506.13131`, `arXiv:2511.02864` — matching/improving best-known bounds across 67 math problems) adapt cleanly to a Master's laptop: prompt an LLM to iteratively mutate a Python construction/scoring script over 20–50 runs to tighten a constant or spot an extremal pattern, then prove the pattern analytically.

> [!CAUTION]
> **Three Empirical Math Failure Modes:**  
> 1. **Small-$n$ confirmation bias:** Holding for $n \le 10$ (or $n \le 66$ in Tao's LCM case) proves nothing—pair small-$n$ checks with asymptotic heuristics and extreme parameter regimes.  
> 2. **Floating-point illusions:** Standard `float64` hides catastrophic cancellation near equality. Use exact arithmetic (`SymPy.Rational`, SageMath exact rings) or arbitrary-precision/interval arithmetic (`mpmath`, `arb`/`flint`).  
> 3. **Tautological verification scripts:** LLMs frequently encode the *same* buggy assumption into the test script. Independently inspect the predicate and run a **mutation test** (deliberately break the conjecture and confirm the script catches the counterexample!).

---

## Bucket 5: Verification, Truth & Validation (3-Tier Hierarchy)

Never trust single-pass LLM output. Escalate mathematical claims through a **3-tier verification hierarchy** proportionate to load-bearing risk.

### 5.1 Tier 1: Informal Adversarial Verification (Benchmarks & Tactics)
- **What benchmarks prove:**
  - **Ceiling:** In **OPC** (`arXiv:2506.21621`), frontier LLM judges (Gemini-2.5-Pro `maj@5`) and fine-tuned `OPC-R1-8B` reach **88.1%** judgment accuracy, approaching the **90.4%** human inter-annotator agreement baseline.
  - **Floor / Traps:** **BrokenMath** (`arXiv:2510.04721`, see [Bucket 3.2](#32-critical-scoping-failure-modes--countermeasures)) and its arXiv-paper extension **BrokenArXiv** (`arXiv:2605.00674`) expose persistent sycophancy on false theorems. **ProcessBench** (`arXiv:2412.06559`, ACL 2025) and **Hard2Verify** (`arXiv:2510.13744`) show step-error localization drops sharply on frontier open-ended proofs, and reference-free judges suffer permissive false positives (accepting invalid steps leading to a right answer).
  - **Pessimistic Verification (`arXiv:2511.21522`, `THUNLP-MT/pverify`):** Majority voting fails in math proof checking because subtle bugs are caught by only a minority of runs. Instead, **reject if ANY chunked/parallel verifier surfaces a concrete flaw**, combining **Vertical** (local chunk-by-chunk) and **Progressive** (macro + micro) passes.
  - **Hybrid Symbolic Judging (`MATH-VF`, `arXiv:2505.20869`):** Pairing NL critics with CAS/SMT/Lean catches algebraic/sign errors invisible to text-only LLMs.
- **Concrete Tier 1 Tactics:**
  1. **Adversarial Referee Prompt (Fresh Session):** Never ask *"Is this correct?"* Open a clean session and prompt: *"Assume this proof contains at least one fatal flaw or unstated hypothesis. Act as an adversarial referee for Annals of Mathematics. Audit line-by-line, classify issues as Fatal Flaw / Logical Gap / Minor, and attempt a counterexample to each intermediate claim."*
  2. **Ban Hand-Waving & Trace Invoked Properties:** Require explicit citation of the exact hypothesis/theorem at every step; audit hidden uses of compactness, measurability, uniform convergence, non-emptiness, finiteness, and $\lim$/$\sum$/$\int$ swaps.
  3. **Quantifier & Degenerate Boundary Stress-Test:** Check $\forall\varepsilon\,\exists\delta$ vs. $\exists\delta\,\forall\varepsilon$, parameter dependence of constants, and boundary cases ($n=0,1$, $\emptyset$, zero divisors, non-positive logs, repeated eigenvalues).
  4. **Cross-Model Independent Re-Derivation:** Give a *different* model family only the theorem statement + a 2-sentence hint (not your proof), ask it to prove or refute independently, and inspect every divergence.

### 5.2 Tier 2: Computational & CAS Certificates
Bridge informal proofs and formal kernels via deterministic execution (detailed in [Bucket 4.3](#43-empirical--computational-math-workflows-llms-as-cas-orchestrators)):
- Symbolic zero-checks (`simplify(LHS - RHS) == 0`) in SymPy/SageMath/GAP/PARI-GP.
- Exact finite-case exhaustion or interval-arithmetic enclosures (`mpmath`/`arb`).
- Interactive inequality checking with **`teorth/estimates`** (`github.com/teorth/estimates`) — a middle ground that catches analytic estimate slips without Lean 4's full formalization overhead.
- **Mandatory check:** Mutation-test every verification script against a deliberately broken claim.

### 5.3 Tier 3: Surgical Formal Verification (Lean 4 + Mathlib + AI)

#### 2025–2026 Lean 4 AI Stack
- **Agent-LSP Loop:** **Claude Code + `lean-lsp-mcp`** (`oOo0oOo/lean-lsp-mcp`) streams live Lean 4 goal states, hover types, and `lake build` errors directly to the agent across a 4-phase loop: *(1) Statement formalization & lemma splitting → (2) Mathlib discovery → (3) Tactic iteration against `lake build` → (4) Proof golfing & axiom audit.*
- **Mathlib Premise Search:** **Loogle** (`loogle.lean-lang.org`, type/subexpression search), **LeanSearch** (`leansearch.net`, neural NL + v2 sketch-retrieve-reflect / LeanGraphSearch), and **LeanExplore** (hybrid dense+BM25+PageRank with MCP).
- **Dedicated Provers & Paper-Scale Tools:** **Harmonic Aristotle** (`arXiv:2510.01346` — MCGS over Lean 4 + autoformalizer; IMO 2025 gold 5/6 & Erdős #124; usable via API/Claude Code skills to close `sorry` stubs), **DeepSeek-Prover-V2** (`arXiv:2504.21801`), **Goedel-Prover / Goedel-Architect** (`arXiv:2502.07640`, `arXiv:2606.06468`), **AlphaProof**, and document-scale **LeanArchitect** (`arXiv:2601.22554`) / **LeanFlow** (`arXiv:2607.20503`).

#### Master's Thesis Decision Rule: When Is Lean 4 Worth the Overhead?

| Criterion | Use Surgical Lean 4 (+ AI Agent) | Stay at Tier 1 + Tier 2 (Informal + CAS) |
| :--- | :--- | :--- |
| **Mathlib Coverage** | Definitions already live in Mathlib (algebra, elementary/algebraic NT, basic real/complex analysis, finite combinatorics, graph theory, basic probability). | **"The Mathlib Gap"** (Thomas Kahle, May/July 2026): paper "one-liners" invoking un-formalized graduate theory (deep PDEs, niche differential/algebraic geometry, heavy functional analysis) can burn months. |
| **Proof Character** | Fragile casework, intricate inductions, combinatorial/algebraic identities where human referees miss edge cases. | Conceptual/expository arguments where insight and readable prose are the core thesis value. |
| **Scope Budget** | **Surgical only:** formalize the **2–5 most load-bearing or error-prone lemmas** (or a standalone appendix), not the entire thesis. | Tight deadlines where Lean toolchain / Mathlib version drift threatens submission. |

#### Critical Risk: The Autoformalization Semantic Gap ("Compiles Cleanly, Proves the Wrong Theorem")
Lean's kernel guarantees validity *of the formalized statement*, **never** that the Lean code matches your intended informal mathematics.
- **Empirical studies:** **FormalRx** (`arXiv:2607.04655`) catalogs **28 SCI categories** of compiling-yet-misformalized Lean statements; **Paraphrase Sensitivity** (`arXiv:2604.23135`, Feng, Lou, & Sharma) finds paraphrase failures occur primarily at the **compilation boundary** (compiling pairs retain high semantic consistency), while domain autoformalization / `StmtSC` studies (e.g., *FormalScience*) document semantic drift such as *notational collapse* and *abstraction elevation*; **Cycle Consistency** (`arXiv:2603.24372`) uses $\text{NL} \to \text{Lean 4} \to \text{NL}'$ round-trip rewards to preserve meaning.
- **Common silent traps:** Contradictory/vacuous hypotheses (`False → P`), strengthened assumptions, Mathlib "junk values" (`1 / 0 = 0`, truncated `Nat` subtraction `a - b = 0` for `b > a`), and leftover `sorry` or custom `axiom` declarations.

> [!IMPORTANT]
> **Mandatory Lean 4 Audit Checklist (Run Before Marking Any Formalized Lemma Verified):**
> - [ ] **Human-audit every top-level definition and theorem signature** (never outsource statement verification to the authoring LLM).
> - [ ] **Blind back-translation:** Feed *only* the Lean statement to a fresh LLM session to translate back to English/LaTeX; verify exact equivalence to your thesis theorem.
> - [ ] **Axiom & kernel audit:** Run `#print axioms <my_theorem>` to confirm reliance strictly on standard axioms (`propext`, `Classical.choice`, `Quot.sound`) with zero `sorry`; for high-stakes results, double-check with an independent kernel (e.g., `nanoda`).
> - [ ] **Non-vacuity unit test:** Prove at least one concrete example in Lean satisfying all your theorem's hypotheses.

---

## Bucket 6: Thesis Writing, LaTeX/Git Pipelines & Anti-Slop Style

### 6.1 Local-First Repo Architecture + Overleaf Bridge
Move active drafting and AI workflows out of Overleaf's browser box into a **local Git repo** paired with **VS Code (`LaTeX Workshop`)**, **Cursor**, and/or **Claude Code**, using Overleaf strictly as the advisor collaboration bridge:
- **Overleaf sync:** With institutional/paid Overleaf, use the native Git/GitHub bridge (`git pull origin master --rebase` before every AI session; commit atomically per section). On free Overleaf, use snapshot sync or `latexdiff` PDFs for advisor reviews.
- **Deterministic local build:** Wrap **TeX Live** (`latexmk -pdf -interaction=nonstopmode main.tex`) or **Tectonic** inside `./scripts/compile.sh` so AI agents invoke one fixed command instead of guessing TeX flags.
- **Modular `\input{}` Layout (Unified Thesis-as-Codebase Tree):** Never use a monolithic 100-page `main.tex`. Combine modular LaTeX with reproducible code and SSOT files (see [Bucket 8.4](#84-single-source-of-truth-ssot-claim-status-tracker--finishing-ops)):
  ```text
  math-thesis/
  ├── CLAUDE.md                # Project constitution (<150 lines; also mirrors llms.txt)
  ├── STATUS.md                # Claim-status state machine + AI disclosure log
  ├── Makefile                 # Single build: run CAS scripts -> emit tables -> build PDF
  ├── thesis/
  │   ├── main.tex             # Master shell only
  │   ├── preamble.tex         # Packages & unified theorem counter
  │   ├── macros.tex           # SSOT for semantic math notation (e.g., \R, \norm{})
  │   ├── references.bib       # Auto-exported from Zotero + Better BibTeX
  │   ├── chapters/            # Modular 01_intro.tex, 02_prelims.tex, ...
  │   ├── figures/             # Standalone TikZ (.tex) + compiled PDFs
  │   └── build/               # Script-generated LaTeX tables/plots (never hand-copied)
  ├── src/                     # Versioned Python/SymPy/SageMath scripts + pytest tests
  ├── formal/                  # Optional surgical Lean 4 project
  └── scripts/                 # compile.sh, render_tikz.sh, verify_bib.py
  ```

### 6.2 Semantic Line Breaks & Root `CLAUDE.md` Constitution
- **Semantic Line Breaks ("One Sentence Per Line"):** Because LaTeX treats single newlines as spaces, breaking after every sentence (`.`, `?`, `!`) shrinks an AI copyedit to a 1-line `git diff` and minimizes Overleaf merge conflicts. (Use `git diff --word-diff` if co-authors wrap paragraphs.)
- **Keep `CLAUDE.md` / `.cursorrules` under ~150 lines** covering five hard rules:
  1. **Self-healing build loop:** Run `./scripts/compile.sh`; on non-zero exit, read `.log`, isolate the exact line, fix syntax, and recompile.
  2. **Zero raw Unicode:** Never emit `α`, `≤`, `∈`, smart quotes (`“ ”`), or non-breaking spaces that break `pdflatex`; use strict LaTeX (`\alpha`, `\leq`, `\in`, `~`, `---`).
  3. **Macro discipline:** Read `macros.tex` before editing; always use semantic macros (`\R`, `\norm{...}`) so global notation refactors stay safe.
  4. **Diff & label safety:** Propose an outline before structural edits; never silently delete theorems, lemmas, or `\label{...}` keys.
  5. **Zero citation fabrication:** Never invent a `\cite{...}` key absent from `references.bib`; insert `\cite{TODO_VERIFY}` instead.

### 6.3 Digitizing Whiteboards, Scans & Rough Proof Sketches
- **Workflow A — Precision Hybrid (Mathpix + Claude/Gemini):** Best for messy blackboards with stacked indices/matrices where general VLMs hallucinate subscripts/signs. Snip dense equations with **Mathpix Snip**, then pass the raw Mathpix LaTeX + full-board photo + `macros.tex` to Claude to structure environments (`align`, `theorem`, `proof`).
- **Workflow B — End-to-End VLM:** Drop clean tablet PDFs/SVGs (GoodNotes/Notability/Excalidraw avoids camera glare) into **Claude** (strongest LaTeX/TikZ) or **Gemini Pro** (multi-page batch context).
- **Mandatory Two-Stage Guardrail (Prevent Silent Gap-Filling):** Never ask an LLM to *"turn these rough sketches into a polished chapter"* in one shot—it will silently invent plausible-but-false intermediate steps. Enforce: **(1) Verbatim transcription** marking every illegible symbol or skipped step with `\textcolor{red}{[CHECK: ...]}`, **(2) Human verification/filling**, **(3) LaTeX/prose polish**.

### 6.4 TikZ, `tikz-cd` & Visual QA Loop
Text-only LLMs routinely generate compiling TikZ with overlapping labels or clipped arrows.
- **Commutative diagrams:** Sketch visually in [**quiver**](https://q.uiver.app/) and export `tikz-cd` (include `quiver.sty`), or draft from a whiteboard photo via Claude.
- **Mandatory Standalone Visual QA Loop:** Place figures in `\documentclass[tikz,border=10pt]{standalone}` and instruct the agent to compile → render 300 DPI PNG → visually inspect with its vision tool (`pdflatex -interaction=nonstopmode "$1.tex" && pdftoppm -png -r 300 "$1.pdf" "${1}_page"`), iterating on `swap`, `pos`, `bend left`, and bounding boxes until clean.
- **Data plots:** Generate plots programmatically via Python (`matplotlib`/PGFPlots) from `src/` scripts rather than hand-coding TikZ coordinates.

### 6.5 Mathematical Exposition Norms & Eliminating Math-Specific "AI Slop"
Empirical corpus studies (Kobak et al. `arXiv:2406.07016`, Liang et al. `arXiv:2404.01268` & `arXiv:2403.07183`, `arXiv:2412.11385`) track post-2023 RLHF lexical inflation (*delve, tapestry, pivotal, underscore, realm, testament, interplay, comprehensive, leverage*), while `Wikipedia:Signs of AI writing` catalogs structural tells (copula avoidance *"serves as"*, rule-of-three padding, *"not merely X; rather Y"* pivots, em-dash spam, subsection recap paragraphs).

In mathematics specifically, **Martin Hairer** (*Proofs & Prompts*, Aug 2026) and **Terence Tao** identify three dead giveaways that immediately alienate math committees:
1. **5× verbose micro-stepping & lost big picture:** Meandering line-by-line expansions with duplicated recap paragraphs that obscure the conceptual narrative.
2. **Asymmetric rigor:** Spending 8 lines on elementary algebra while dismissing a genuine analytic/topological bottleneck (uniform convergence, compactness, measurability, non-degeneracy) with *"Clearly"* or *"By a standard argument."*
3. **Glossy veneer ("proof by intimidation"):** Inflated adjectives (*"profound interplay," "remarkable"*) masking fragile transitions.

**Anchor Editing Prompts to the 4 Classical Style Canons:**
- **Paul Halmos (*How to Write Mathematics*, 1970):** Conversational clarity ("we"); do not name symbols you never reference again; cut bloated setups.
- **Jean-Pierre Serre (*How to Write Mathematics Badly*, 2003):** Brutal economy; **never start a sentence with a symbol**; separate adjacent formulas with words; use a **single unified counter** for theorems/lemmas/propositions/remarks (Theorem 2.1, Lemma 2.2, Remark 2.3).
- **Knuth, Larrabee & Roberts (*Mathematical Writing*, 1989):** Punctuate displayed equations grammatically; replace ambiguous *"any"* with *"every"* or *"some"*; use inline `a/b` instead of cramped `\frac{a}{b}`; avoid visual clashes ($\in$ next to $\varepsilon$).
- **Terence Tao (*Advice on writing papers*):** Rapid prototype, then refactor long proofs into modular lemmas; front-load main theorems, sharpness/boundary examples, and proof roadmap in the Introduction.

**Copy-Paste Anti-Slop `CLAUDE.md` Block:**
```markdown
## Mathematical Prose Rules (Anti-Slop)
- Edit ONLY for grammar, clarity, and conciseness. NEVER alter mathematical meaning, quantifiers, or logical flow.
- BANNED VOCABULARY: delve, tapestry, pivotal, crucial, underscore, realm, testament, interplay, foster, bolster, leverage, nuanced, multifaceted, comprehensive, seamless, groundbreaking, profound, serves as, stands as, it is worth noting that, it is important to note.
- BANNED STRUCTURES: No throat-clearing intros; no "In summary, we have shown..." recaps; no "not merely X; rather, Y" pivots; no synonym triplets ("clear, concise, and rigorous"); minimize em-dashes (---).
- MATH TYPOGRAPHY (Halmos / Serre / Knuth): Never start a sentence with a math symbol; separate adjacent inline math expressions with words; use "for every"/"for each" (not ambiguous "for any"); preserve macros and \cref/\eqref; NEVER insert "clearly", "obviously", or "straightforwardly".
- Output diffs or a table (Original | Suggested | Reason) — never silently rewrite whole proofs.
```
*Authorial voice rule:* Write the mathematical skeleton, notation, and proof logic yourself first; use LLMs only for sentence-level copyediting or diff-reviewed critique (inspecting `git diff`/`latexdiff` for accidental quantifier flips like *"if"* vs. *"only if"*). For disclosure thresholds (light copyediting vs. substantive assistance), see [Bucket 8.2](#82-clean-disclosure-advisor-alignment--junior-reputation-risk).

### 6.6 BibTeX Hygiene & Anti-Hallucination Pipeline
Pull canonical BibTeX entries exclusively from **Zotero + Better BibTeX**, **MathSciNet (`mrlookup`)**, **zbMATH**, **arXiv**, or **DOI/Crossref**—never from LLM memory. Gate every commit/submission with a Python script (`verify_bib.py` via `bibtexparser` + Crossref API `https://api.crossref.org/works` + arXiv API `http://export.arxiv.org/api/query`) that flags unresolvable DOIs or low title/author similarity as `SUSPECTED_HALLUCINATION` and checks every `\cite{}` against `references.bib`, plus `biber --validate-datamodel` (if using `biblatex`).

---

## Bucket 7: Pre-Submission QA & Getting Mistakes Out

As *Proofs & Prompts* (Oct 2026, *"Use LLMs to check your work"*) argues, pre-submission LLM checking is rapidly becoming a professional courtesy to remove typos, broken references, and minor mathematical slips before wasting advisors' or referees' time.

### 7.1 Layer 1 — Deterministic LaTeX & BibTeX QA (Run Before Any LLM)
Never spend LLM tokens on checks compilers and linters perform with 100% precision:
- [ ] **`chktex` linter:** Catches missing non-breaking spaces (`Theorem~\ref{}`), deprecated `$$...$$`, wrong dashes, and bad math punctuation. Configure `.chktexrc` (`WipeArg { \cref:*{} \Cref:*{} \crefrange:*{}{} \Crefrange:*{}{} }`) so `cleveref` doesn't trigger false warnings; feed logs to Claude Code for syntax-only batch fixes.
- [ ] **`cleveref` + `refcheck`:** Standardize on `\cref`/`\Cref` (so changing Lemma → Proposition never leaves stale text). Compile a draft with `\usepackage{refcheck}` + the TeX SE `\refcheckize{\cref}` hook to flag every unused `\label{}` and unlabelled displayed equation.
- [ ] **Compiler log & layout sweep:** Grep `.log` for `LaTeX Warning: Reference`, `Citation`, `multiply defined`, and `Overfull \hbox`; enable `\overfullrule=5pt` in draft mode to spot margin overflows visually.
- [ ] **`latexdiff` revision audit:** Run `latexdiff --math-markup=whole old.tex new.tex > diff.tex` (preventing broken diffs inside `align` blocks) before advisor/committee resubmissions.
- [ ] **BibTeX verification gate:** Run `verify_bib.py` (Crossref/arXiv API) + `biber --validate-datamodel` + unused/missing citation grep.

### 7.2 Layer 2 — 5-Pass Fresh-Session Adversarial "Referee 2" Audit
Operationalizes **Pessimistic Verification** (`arXiv:2511.21522`, [Bucket 5.1](#51-tier-1-informal-adversarial-verification-benchmarks--tactics)) and the **Referee 2** protocol (`pedrohcgs/claude-code-my-workflow`, Scott Cunningham's `MixtapeTools`):
- **Three iron rules:** (1) **Fresh session isolation** (zero drafting history), (2) **Chunk per theorem/proof** (feed `macros.tex` + needed definitions + one theorem/proof at a time, never 80 pages at once), (3) **Read-only auditor** (output a structured `qa_report.md`; the human author executes all mathematical edits).

| Pass | Target Error Class | Concrete Audit Instruction |
| :--- | :--- | :--- |
| **Pass 1: Hypotheses & Edge Cases** | Unstated assumptions, hidden regularity, degenerate cases | List every stated hypothesis of the theorem. Walk line-by-line listing every property *actually invoked* (compactness, continuity, measurability, $L^p$ integrability, non-zero denominator, $\dim \ge 2$, $\operatorname{char} \ne 2$, $\emptyset$/zero/boundary cases). Flag every gap. |
| **Pass 2: Signs, Constants & Algebra** | Sign flips, inequality direction, index shifts, integration-by-parts boundary terms | Audit each displayed chain for signs, exponents, Cauchy–Schwarz/Hölder/triangle directions, transposes/adjoints, and summation limits. For non-trivial algebra/bounds, **run a Python/SymPy numerical spot-check** on random valid inputs (`MATH-VF` pattern). |
| **Pass 3: `\cref` & Circularity** | Misquoted lemmas, unmet prerequisites, `petitio principii`, forward cycles | For every `\cref{lem:X}` / `\eqref{eq:Y}`, pull the verbatim target statement and verify: (1) all hypotheses of `lem:X` hold at the call site, (2) the conclusion matches how it is used, (3) no transitive cycle exists in the theorem DAG. |
| **Pass 4: Cross-Chapter Notation Drift** | Symbol collisions, convention shifts across chapters | Extract a global table (`symbol | meaning | first defined | chapters`) across `chapters/*.tex`. Flag collisions (e.g., $k$ as field and index, inner-product linearity slot, Fourier $2\pi$ factor shifting, fixed vs. varying $C$). |
| **Pass 5: Hostile Devil's Advocate** | Unjustified leaps, *"clearly/standard/WLOG"* masks | *"Assume Theorem X is false or has a fatal gap. Try to build a concrete counterexample (including boundary cases). Interrogate every sentence containing 'clearly', 'easily', 'standard', 'analogously', or 'WLOG'. Output ONLY falsifiable objections with exact line citations."* |

### 7.3 QA Failure Modes & Guardrails
1. **Phantom errors ("sycophantic nitpicking"):** Hostile prompts can make LLMs invent fake flaws. *Guardrail:* Require every objection to include a concrete counterexample, exact missing hypothesis, or exact line where $A \implies B$ fails, tagged by severity (`Fatal Gap` / `Missing Hypothesis` / `Sign-Algebra Slip` / `Exposition Ambiguity`).
2. **Text-only arithmetic blindness:** Never trust text-only sign/expansion checks; pair Pass 2 with executed Python/SymPy tests.
3. **Silent logic alteration:** Never let the QA agent auto-edit `.tex` files—it frequently weakens theorem statements to make a broken proof pass. Enforce **read-only report output**.
4. **False comfort from "Looks solid!":** Clean LLM QA is a *necessary* hygiene filter, never a *sufficient* proof certificate.

---

## Bucket 8: Thesis Ops, Academic Integrity, Defense Readiness & Model Stack

### 8.1 2025–2026 Policy Landscape (Journals, Societies & Universities)
Three principles are now universal across mathematical publishers: **(1) AI cannot be an author, (2) humans hold 100% liability for every proof, calculation, and citation, and (3) substantive AI use requires explicit disclosure.** Epoch AI tracking shows voluntary AI disclosures in arXiv math preprints surged from **~4% (April 2026) to 25% (August 2026)** (~6% crediting substantial research, computation, or formalization), while arXiv volume crossed **>40,000 submissions/month** by late 2026 with tighter moderation against AI slop.

| Body / Institution | Allowed Scope | Prohibited | Mandatory Disclosure & Math/Thesis Nuances |
| :--- | :--- | :--- | :--- |
| **AMS / SIAM / LMS** | Language polish, coding/CAS, exploration, or proof/calculation aid (LMS) under full human verification | AI authorship; uploading confidential referee manuscripts to third-party AI; shifting verification onto referees | **SIAM:** Acknowledgements/Declarations + full liability; publish & test AI code; verify all citations. **LMS:** Mandatory *"AI Declaration"* naming exact model & subtask. |
| **Elsevier / Springer Nature** | Copyediting, brainstorming, verifiable-data code/charts (Springer **Green/Amber** tiers) | AI authorship; AI-generated non-data figures; Springer **Red:** AI writing core theorems/results/derivations from scratch | **Elsevier:** Verbatim declaration subsection right before References. **Springer Nature:** Risk-tiered Green/Amber/Red governance. |
| **Leiden Declaration on AI & Math (June 2026)** | Transparent, verifiable AI/proof-assistant use serving human understanding (`arXiv:2609.35334`) | Unchecked opaque proofs; unattributed human literature; machine output as an end in itself | Endorsed by IMU, Isaac Newton Institute, Scholze, Tao. Calls for explicit **"Tool and computational resource disclosure"** sections. |
| **ETH Zurich** | Authorized GenAI only in consultation with supervisor | Uploading unpublished data, code, or thesis drafts to free/public cloud LLM tiers | Binary **Declaration of Originality**: either zero GenAI (incl. DeepL Write) OR mandatory **"Statement on the Usage of AI"** table/footnotes. |
| **Oxford (MPLS) / Cambridge / Stanford** | Discovery, coding, brainstorming, grammar check (varies by faculty board) | Undisclosed substantive generation or auto-generated references (treated as misconduct) | **Oxford MPLS:** Candidates must give a detailed, critically reflective account of AI use during the **oral defense (*viva voce*)**. |
| **MIT (2026) & Harvard CMSA Math PhD Summit (Sept 2026)** | Departmental rules + enterprise/zero-retention tools only | Unverified AI text/citations (research misconduct); pasting shared work without co-author consent | **Harvard CMSA (24 faculty across Harvard/MIT/Stanford/Princeton/Berkeley):** More frequent **oral exams**, recurring advisor AI check-ins, mandatory **collaborator consent** before pasting unpublished material into AI. |

> [!WARNING]
> **University rules are often stricter than journal policies**—especially on uploading unpublished drafts to consumer LLM tiers (use university-licensed enterprise or zero-data-retention APIs) and oral examination of AI usage.

### 8.2 Clean Disclosure, Advisor Alignment & Junior Reputation Risk
- **Granular Thesis Disclosure Table** (adapted from ETH Zurich + [AI Usage Cards](https://ai-cards.org), `arXiv:2303.03886`; per Hairer Aug 2026, disclose *exact* assisted lemmas/computations rather than vague boilerplate):

| Tool (Provider, Model & Version) | Scope / Task Category | Affected Thesis Sections / Artifacts | Human Verification Method |
| :--- | :--- | :--- | :--- |
| Claude (Anthropic, Opus 4.x) | LaTeX debugging, copyediting author-written prose | Chapters 1–4 prose (no math arguments generated) | Author line-by-line `git diff` review |
| OpenAI o3-pro / GPT-5.x | Counterexample brainstorming & adversarial gap-check | Chapter 3 (Lemma 3.4 edge cases) | Re-proved closed-book by hand; SageMath checks |
| Claude Code + SageMath | Brute-force search & numerical check scripts | Appendix B (`src/search.sage`) | `pytest` unit tests + manual spot-checks ($n \le 8$) |

- **The "Juniors Take the Fall" Reputation Asymmetry (MathOverflow):** Senior mathematicians who commit a citation slip or minor gap often receive "honest oversight" charity; graduate students who commit the same slip while using LLMs suffer disproportionate reputational damage (attributed to negligence/cheating). Meanwhile, advisors vary wildly—from strict anti-AI purists to mentors who silently expand scope or compress deadlines because AI looks fast.
- **Week-1 Advisor Alignment Checklist:**
  - [ ] **Permitted tiers:** Align explicitly on (a) LaTeX/grammar, (b) Python/SageMath/Lean code, (c) lit scoping, (d) proof brainstorming/critique.
  - [ ] **Privacy & collaborator consent:** Confirm zero-retention/enterprise endpoint rules before pasting unpublished notes or advisor problems.
  - [ ] **Disclosure format:** Agree upfront (ETH table, Elsevier declaration, or AI Usage Card).
  - [ ] **Weekly "proved" bar:** Clarify whether weekly check-ins expect whiteboard sketches, CAS scripts, or Lean stubs.
  - [ ] **Scope lock:** Define the Minimal Viable Thesis (MVT) so AI speed buys rigor and exposition—not unfinishable extra chapters.

### 8.3 Anti-Atrophy & Oral Defense Readiness
Three 2025–2026 empirical studies explain why passive LLM reliance leads to oral-defense collapse:
- **MIT Media Lab (`arXiv:2506.08872`, EEG study, $N=54$):** LLM users showed up to **55% lower neural connectivity**, **83% could not recall/quote passages** they had just written, and carried persistent **Cognitive Debt** when returning to brain-only tasks.
- **Microsoft Research / CMU (CHI 2025, `10.1145/3706598.3713778`, $N=319$):** **The Trust Paradox** — higher confidence *in AI* reduced critical thinking, leaving human judgment atrophied when exceptions arise.
- **Anthropic RCT (`arXiv:2601.20245`, Jan 2026, $N=52$):** AI-assisted learners suffered a **17% mastery penalty (~2 letter grades)** with no significant speed gain. *Crucial distinction:* **passive delegation** collapsed comprehension below **40%**, whereas **active conceptual inquiry** (asking for explanations, edge cases, and critiques while writing solutions oneself) **preserved mastery**.
- **Math framing:** Avoid the **"Forklift in the Gym"** (MathOverflow) and **"Proof Indigestion"** (Tao, ICM 2026, `arXiv:2608.16753`). *The product of a graduate degree is the mathematician, not just the PDF.*

**5 Non-Negotiable Anti-Atrophy & Viva Gates:**
1. **Draft-First Rule:** Write your own rough proof sketch or hypothesis test on paper/whiteboard *before* prompting.
2. **Closed-Book Whiteboard Merge Gate:** Before marking any lemma Verified, close all screens/notes and reproduce the proof's logical spine, key inequalities, and role of every hypothesis from memory. If you stall on an LLM step, **do not merge it**.
3. **Conceptual-Inquiry Persona Only:** Ban *"prove X for me"* on core theorems; prompt only for counterexamples, reduction candidates without full proofs, or weakest-step critiques.
4. **Scheduled AI-Detox Blocks:** Keep recurring offline solo problem-solving sessions to preserve frustration tolerance.
5. **Chalk-Talk & Viva Reflection Rehearsal:** Drill cold whiteboard presentations of main theorems + sharpness of every hypothesis + a candid 2-minute viva reflection on tool usage and independent verification (Oxford MPLS standard).

### 8.4 Single Source of Truth (SSOT), Claim-Status Tracker & Finishing Ops
- **Anti-Rabbit-Hole Rules:** Pair the **Counterexample-First mandate** ([Bucket 3.2](#32-critical-scoping-failure-modes--countermeasures)) with **hard 2–3 day time-boxes** on speculative AI leads and an **MVT Scope Freeze + `parking_lot.md`** (funneling shiny generalizations to "Future Work").
- **Automated Theorem Dependency DAG Tooling:**
  - **`proofgraph`** (`PierreSenellart/proofgraph`, CTAN): Zero-manual-tag LaTeX package parsing `\ref`/`\cref`/`\eqref` inside `proof` environments into a Graphviz `.dot` DAG (detects cycles automatically).
  - **`KnowTeX`** (`ElifUskuplu/KnowTex`, `arXiv:2601.15294`): Lean-free multi-file LaTeX/Markdown DAG generator supporting manual `\uses`/`\proves` or heuristic inference, cycle detection, transitive reduction, and DOT/TikZ/PNG export.
  - **`leanblueprint`** (`PatrickMassot/leanblueprint`) & **`LeanArchitect`** (`hanwenzhu/LeanArchitect`, `arXiv:2601.22554`): Formal Lean 4 color-coded blueprints with bi-directional `@[blueprint]` sync.
- **Explicit 5-Stage Claim-Status State Machine (`STATUS.md`):**
  - `[0] Conjectured` — exact statement & quantifiers written; truth unknown.
  - `[1] Computationally Tested` — small/boundary CAS & counterexample scripts passed (script path + commit hash linked).
  - `[2] Informally Proved` — complete LaTeX draft with explicit upstream DAG edges.
  - `[3] Adversarially Audited & Whiteboard-Verified` — Tier 1/Referee 2 gap hunt passed **AND** closed-book whiteboard re-derivation passed.
  - `[4] Formally Verified (Optional)` — Lean 4 compiled with zero `sorry` + semantic-gap checklist passed ([Bucket 5.3](#53-tier-3-surgical-formal-verification-lean-4--mathlib--ai)).
  - *Finishing Rule:* No claim below `[3]` may sit in the dependency cone of a Main Theorem. Anything stuck at `[0]`–`[1]` at Proof-Freeze moves cleanly to "Open Problems."
- **Reproducible Code-to-LaTeX Binding & Git CI:** Never hand-copy computed numbers/tables from Jupyter into `.tex`; have `Makefile` run versioned `src/` scripts (pinned seeds + `pyproject.toml`) to emit `thesis/build/*.tex` tables/plots, backed by GitHub Actions CI (`latexmk` + `pytest`) and feature branches (`WIP: lemma 3.4 fails at k=0` preserves dead ends). Archive companion code (GitHub release + Zenodo DOI / arXiv ancillary files) per SIAM norms.
- **5-Milestone Finishing Cadence:**
  1. **M1 — Scope & Policy Lock:** Advisor checklist signed; MVT theorem list frozen.
  2. **M2 — Blueprint & DAG Freeze:** `macros.tex`, `STATUS.md`, and cycle-free DAG (`proofgraph`/`KnowTeX`) complete.
  3. **M3 — Proof & Computation Freeze (≥4–6 weeks pre-submission):** All main-path claims at `[3]`/`[4]`; `make` reproduces all artifacts cleanly; exploratory branches closed.
  4. **M4 — Disclosure & QA Audit Pass:** Bucket 7 deterministic + 5-pass Referee 2 complete; primary-PDF citation check & AI Disclosure Table finalized.
  5. **M5 — Closed-Book Defense Prep (Final 2–3 weeks):** Zero new theorems; whiteboard drills + viva AI reflection.

### 8.5 2025–2026 Model & Tool Selection Matrix
*(Evaluated on contamination-free benchmarks: **MathArena** `matharena.ai` live competitions + ArXivMath, **FrontierMath** ~40% Tiers 1–3, **First Proof** `1stproof.org`, and **BrokenMath** `arXiv:2510.04721` — ignoring saturated GSM8K/MATH.)*

| Model / Tool Stack | Typical Tier & Cost (2025–2026) | Best Thesis Subtasks | Core Strength | Hard Failure Modes & Cost Traps |
| :--- | :--- | :--- | :--- | :--- |
| **OpenAI Reasoning** (`o3`/`o3-pro`, `GPT-5.x` Thinking/Pro) | Plus ($20/mo), **Pro ($200/mo)**; API ~$2–$10/MTok in, **$10–$50/MTok out** | Hard single-lemma proof search, algebraic reductions, adversarial gap-hunting, SymPy/Python counterexample scripts | Heavy test-time compute; leads raw FrontierMath (~40% Tiers 1–3) & MathArena accuracy | **29% sycophancy on false theorems (GPT-5)**; **5:1–10:1 hidden reasoning-token output cost trap**; stalls on deep novel open-ended reductions |
| **Google Gemini** (`Gemini 2.5/3 Pro` + **Deep Think**) | AI Pro ($20/mo), **AI Ultra (~$200–$250/mo)** | Whole-book / multi-paper ingestion, thesis-wide notation cross-referencing, multi-page handwritten/PDF math OCR, parallel proof-branch exploration | **1M+ native context window**; Deep Think parallel inference-time search | Multi-minute Deep Think latency; "lost in the middle" without structured prompts; consumer tiers unsafe for confidential drafts |
| **Anthropic Claude** (`Opus 4.x`/`Sonnet` + **Claude Code**) | Pro ($20/mo), **Max/Ultra ($100–$200/mo)**; API w/ **Prompt Caching** | Multi-file LaTeX engineering, Lean 4 (`lean-lsp-mcp`) & Python/SageMath agentic coding, style-preserving copyediting | Highest instruction adherence & code/LaTeX cleanliness; **Prompt Caching** slashes cost of repeating `macros.tex`/`CLAUDE.md` | Slightly trails top OpenAI reasoning on raw closed-form puzzles; context rot in long un-reset threads |
| **Formal Provers** (Lean 4 + Mathlib, **Aristotle**, DeepSeek-Prover-V2) | Lean 4: OSS; Aristotle: research/commercial | Surgical verification of load-bearing/casework lemmas & combinatorial/NT sub-problems | **Zero-hallucination kernel check** once compiled with zero `sorry` | Mathlib gap overhead; **autoformalization semantic gap**; un-navigable machine proofs ("proof indigestion") |
| **Deterministic CAS** (SageMath, SymPy, GAP, PARI/GP, Mathematica) | Free/OSS (Mathematica via campus) | Counterexample hunting, exact symbolic algebra, small-case testing, automated LaTeX tables/plots | **100% deterministic execution**; highest-ROI falsification engine | Finite/computable cases only; LLM-written scripts need mutation/unit tests |

> [!TIP]
> **Cost & Context-Hygiene Rules:** Optimize for **cost-per-verified-result**, not cheapest sticker token price. Run a **tiered pipeline**: (1) long-context/mid-tier model for reading & extraction → (2) flagship reasoning model for the hard lemma → (3) deterministic Python/SageMath/Lean compiler loop with a coding agent for fixes. Always start **fresh stateless sessions per lemma** injecting cached `CLAUDE.md`/`macros.tex` to prevent context rot, and verify **zero-data-retention / enterprise terms** before pasting unpublished math.

### 8.6 Consolidated Diagnostic & Failure-Mode Quick Reference

| Symptom / Failure Mode | Root Cause | Immediate Fix / Playbook Anchor |
| :--- | :--- | :--- |
| Fake or broken citations / wrong attributions | Parametric memory & Deep Research URL hallucination (3%–13%, `arXiv:2604.03173`) | Use zbMATH/MathSciNet/Approach0 + Zotero BBT + `verify_bib.py` ([Bucket 1](#bucket-1-literature-research--grounded-discovery), [6.6](#66-bibtex-hygiene--anti-hallucination-pipeline)) |
| Corrupted equations / dropped hypotheses in review | Raw PDF parsing & dumping 50+ papers into one chat | Ingest arXiv `.tex` (`paperpipe`/`arXiTeX`) via 4-stage cards + Notation Matrix ([Bucket 2](#bucket-2-literature-review-synthesis-20100-papers)) |
| Weeks lost chasing a false conjecture | Mathematical sycophancy (29% on GPT-5, `BrokenMath`) & premise smuggling (`arXiv:2606.24902`) | Invert prompt (*assume FALSE*), run CAS counterexample scripts, time-box 2–3 days ([Bucket 3.2](#32-critical-scoping-failure-modes--countermeasures), [4.3](#43-empirical--computational-math-workflows-llms-as-cas-orchestrators)) |
| Bloated, brittle proofs that fail refereeing | Ground-up proving (`arXiv:2611.16527`), asymmetric rigor, single-pass checking | Lemma decomposition + Author–Critic + 5-Pass Pessimistic Referee 2 ([Bucket 4](#bucket-4-mathematical-proofs--empiricalcomputational-math), [7.2](#72-layer-2--5-pass-fresh-session-adversarial-referee-2-audit)) |
| Lean 4 compiles, yet theorem is wrong/vacuous | Autoformalization semantic gap (`FormalRx` `arXiv:2607.04655`, `1/0=0`, `Nat` sub) | Human signature audit + blind back-translation + `#print axioms` + non-vacuity test ([Bucket 5.3](#53-tier-3-surgical-formal-verification-lean-4--mathlib--ai)) |
| Broken TikZ / messy diffs / AI-slop prose | Blind text-only TikZ, monolithic `.tex`, RLHF buzzwords | Standalone 300 DPI PNG visual loop, semantic line breaks, Anti-Slop `CLAUDE.md` ([Bucket 6](#bucket-6-thesis-writing-latexgit-pipelines--anti-slop-style)) |
| Freezing at the oral defense whiteboard | Cognitive debt (`arXiv:2506.08872`), passive delegation (-17% mastery, `arXiv:2601.20245`) | Draft-first + Closed-book whiteboard merge gate + motivated-proof refactoring ([Bucket 4.1](#41-high-signal-practitioner-proof-workflows), [8.3](#83-anti-atrophy--oral-defense-readiness)) |
| Runaway API bill or confidential draft leak | 5:1–10:1 hidden reasoning tokens; consumer web-tier retention | Tiered pipeline + Prompt Caching + enterprise/zero-retention API ([Bucket 8.5](#85-20252026-model--tool-selection-matrix)) |

---

## Bucket 9: Scientific & Econometric Writing with AI

*(Complements [Bucket 6](#bucket-6-thesis-writing-latexgit-pipelines--anti-slop-style) on LaTeX plumbing & math exposition and [Bucket 8.1](#81-20252026-policy-landscape-journals-societies--universities) on math-publisher/university policies, focusing specifically on empirical/econometric paper architecture, table narration, hedging calibration, and 2024–2026 scientific-writing studies.)*

### 9.1 Pairing Classic Scientific & Econometrics Canons with LLMs
Generic prompts like *"make this sound more academic"* trigger nominalizations, vague literature-gap tropes, and claim inflation. Quantitative researchers instead encode canonical frameworks as explicit diagnostic checklists:

| Canon / Author | Core Architectural Principles | How Practitioners Pair It with LLMs |
| :--- | :--- | :--- |
| **Gopen & Swan (1990)** — *The Science of Scientific Writing* (*Am. Sci.* 78(6)) | **Topic Position** (sentence start = familiar context), **Stress Position** (sentence end = new climax), **Subject–Verb Proximity**, **Action in Verbs** (de-nominalize), **Known–New Linkage** across adjacent sentences | Run **paragraph-by-paragraph** structural diagnostics flagging *only* topic/stress breaks, distant verbs, and nominalizations—requiring a bulleted explanation rather than silent rewrites |
| **John H. Cochrane (2005)** — *Writing Tips for Ph.D. Students* | **Inverted pyramid** (punchline upfront); **100–150 word abstract** stating *findings* (not "we study..."), zero lit review; **facts before conclusions**; **anti-travelogue** (cut dead-end attempts); clean main exhibits | Pre-submission audit prompt checking whether the core quantitative finding appears by p. 1–2, flagging meta-prose (*"data are analyzed"*) and researcher-effort travelogues |
| **Keith Head** (*The Introduction Formula*) & **Marc F. Bellemare** (*Applied Papers in Economics*) | 5-move intro: **(1) Hook** (real-world stakes, never *"little is known"*), **(2) RQ**, **(3) Antecedents** (brief), **(4) Value Added**, **(5) Roadmap**; strict separation of statistical vs. economic significance | Tag every intro paragraph against Head's 5 moves; flag missing moves, bloated Antecedents (>20%), or generic AI hooks (*"In recent years, X has become increasingly important..."*) |
| **Gentzkow & Shapiro (2014)** — *Code and Data for the Social Sciences* | Automated, modular, version-controlled code-to-table pipelines so numbers are never hand-typed | Coding agents read compiled LaTeX/Quarto tables from the build directory directly and audit prose claims against output logs to prevent prose–table drift |

### 9.2 Applied Econometrics Agentic Ecosystems ("Verification Debt")
Because LLMs drove drafting costs toward zero, applied econometricians treat **verification debt** as the true bottleneck:
- **Anton Korinek (UVA / NBER):** Mapped the shift from chatbots (*JEL* 2023, `10.1257/jel.20231736`) → reasoning workspaces (NBER WP 33198, 2024) → multi-step agentic empirical pipelines (NBER WP 34202, Sept 2025).
- **Pedro H. C. Sant'Anna (`pedrohcgs/claude-code-my-workflow`):** Plan-first `CLAUDE.md` constitution + specialized QA sub-agents (`proofreader`, `/coherence` internal consistency, `/explain` comprehension check) and AEA-replication gates (see also [Bucket 6.1](#61-local-first-repo-architecture--overleaf-bridge), [7.2](#72-layer-2--5-pass-fresh-session-adversarial-referee-2-audit)).
- **Scott Cunningham (`scunning1975/MixtapeTools`):** Claude Code as a *"thinking partner, not an autonomous code generator"* — `referee2` (including **cross-language R/Stata/Python replication to 6 decimal places**), `blindspot` (visual/interpretive table & figure audit), and `/bibcheck`.
- **Paul Goldsmith-Pinkham (Yale SOM / NBER — *Writing & Thinking with AI Assistance*, `paulgp/claude-container`, `paulgp/econ-ai-detector`):**
  - **`writing_style.md`:** Extract personal rhetorical patterns from your own past papers into a persistent style skill instead of accepting generic default LLM prose.
  - **"Ask for Comments, Not Rewrites":** Use LLMs strictly as critical readers flagging logic gaps while keeping prose human-authored.
  - **Banal vs. Important Writing:** Delegate boilerplate/table-note scaffolding, never contribution framing, mechanism reasoning, or limitations (*"Writing Is Thinking"*).

### 9.3 Four High-ROI Workflows for Empirical Paper Bottlenecks
1. **Abstracts & Introductions Without Hype:** Human drafts a 5-bullet skeleton mapped to Head's 5 moves + Cochrane's exact quantitative punchline (estimate, units, identification, sample). LLM runs a **scope-preservation audit** checking abstract ≤150 words, zero lit review, identification-matched verbs, and zero stripped sample/scope qualifiers.
2. **Guardrailed 3-Step CoT Table & Figure Narration:** Counter four systematic LLM table-reading failures—**(1) "Significant = Important" star bias** (`***` ≠ economic magnitude), **(2) unit/log-scale blindness**, **(3) associational-to-causal verb slippage on OLS**, and **(4) baseline mean/SD neglect**—by enforcing structured steps before drafting prose:
   - *Step 1 (Sign, Unit & Scale):* State exact $Y$/$X$ units, log/SD/pp transformation, sign, and SE/$p$-value.
   - *Step 2 (Economic Magnitude):* Express $\hat\beta$ as % of baseline mean and/or fraction of 1 SD of $Y$.
   - *Step 3 (Identification-Matched Verbs):* Restrict to *"is associated with"* unless an identified causal design is explicitly specified; run a prose-to-table numeric match audit (`referee2` / `/coherence`).
3. **Section-Level Reverse Outlining (Fixing Global Coherence):** Isolate one section at a time and prompt:
   > *"For every paragraph in this section, output ONLY: (1) a 1-sentence summary of its core claim, (2) the exact evidence/table/citation cited, and (3) its logical role relative to the section's thesis. Do not rewrite any prose or add new claims."*
   Audit the extracted spine by hand for duplicate paragraphs, tangents, and unbridged inferential leaps before requesting localized transition options.
4. **Evidence-Aligned Hedging Calibration (Countering the "Accuracy Prompt Paradox"):** Audit each claim as a `(Claim, Evidence, Scope/Identification)` triple (aligned with **RIGOURATE**, James et al., ACL 2026 Findings): strip defensive human throat-clearing (*"might tentatively appear to suggest"*) and replace with concrete scope limiters (sample $N$, population, timeframe, regularity/identification conditions). **Never** rely on generic *"be accurate and do not misrepresent"* prompts—empirically they *worsen* overgeneralization (Peters & Chin-Yee 2025); use explicit qualifier-retention constraints and lower temperature.

### 9.4 Human-Skeleton vs. Prompt-to-Prose & 2024–2026 Empirical Evidence

> [!WARNING]
> **Two Empirical Traps Every Quantitative Author Must Know:**  
> 1. **Zero-Shot Editor "Regression Effect" (Da Silva et al. 2026, `arXiv:2606.15583`):** Analyzing 869 keystroke logs (~240k edits), zero-shot LLM editors pull weak abstracts up to average yet **actively degrade already strong scientific drafts** and fail to repair **global coherence** (despite high sentence-level agency).  
> 2. **Generalization Bias & the Accuracy Prompt Paradox (Peters & Chin-Yee, *R. Soc. Open Sci.* Apr 2025, `10.1098/rsos.241776`):** Across ~4,900 scientific summaries from 10 LLMs, models stripped scope qualifiers in **26%–73%** of cases—**nearly 5× the human rate (OR = 4.85)**—and prompting models to *"prioritize accuracy"* paradoxically **increased** overgeneralization.

- **NNES Gains vs. Quality–Complexity Reversal:** **Kusumegi et al.** (*Science* Dec 2025, `10.1126/science.adw3000`) find 24%–90% output gains led by non-native English-speaking (NNES) researchers, *but* LLM adoption **reversed the historical link between writing complexity and scientific quality** (polished prose now frequently masks mediocre substance). Adoption estimates reach ≥13.5% of 2024 PubMed abstracts (up to 40% in subcorpora; Kobak et al., *Sci. Adv.* 2025, `10.1126/sciadv.adt3813`) and up to 22% in CS / 9% in Math & *Nature* (Liang et al., *Nat. Hum. Behav.* 2025, `10.1038/s41562-025-02273-8`).
- **Overconfidence & Homogenization:** **Hagar et al.** (`arXiv:2509.25498`) and `arXiv:2411.06528` show document-grounded errors are dominated by **interpretive overconfidence**; **Doshi & Hauser** (*Sci. Adv.* 2024, `10.1126/sciadv.adn5290`), **Sourati et al.** (`arXiv:2508.01491`), **Wenger & Kenett** (*PNAS Nexus*, `arXiv:2501.19361`), and **Anderson et al.** (`10.1145/3635636.3656204`) document stylistic and idea homogenization across cohorts and model families.
- **What Actually Drives Acceptance & Reviewer Attitudes:** **Hazra et al.** (`arXiv:2511.12529`) show peer-review acceptance tracks **the quality and extent of human revision**, not whether a draft started human or AI. **Kwon** (*Nature* May 2025, `10.1038/d41586-025-01463-8`, >5,000 researchers) finds **>90%** accept AI editing/translation, ~65% accept drafting in principle (vs. ~8% admitted), and >50%–60% oppose AI peer review (despite 6.5%–16.9% LLM-modified reviews at major AI conferences, Liang et al. `arXiv:2403.07183`; and Fichtl et al. `arXiv:2608.03581` finding overly positive, generic LLM reviews across a 111-venue policy and quality audit). Meanwhile **He & Bu** (*PNAS* 2026, `10.1073/pnas.2526734123`, 5.2M papers / 5,114 journals) expose a massive policy–practice gap: ~70% of journals have AI policies yet only ~0.1% of papers disclose use.
- **Empirical/Science Journal Rules (Complementing Bucket 8.1):** **AEA** (*AER*/*AEJs*) requires brief submission-time AI disclosure and full Data & Code Availability compliance; **Science / AAAS** puts text/translation tools in Acknowledgments (model + version) and AI coding/analysis in Methods; **PNAS** requires explicit model/version disclosure in Materials & Methods or Acknowledgments and bans AI-generated primary figures.

---

## Appendix: Deduplicated Source Ledger

### A. Peer-Reviewed Papers, Benchmarks & Empirical Studies (2023–2026)

| Citation / Benchmark | Identifier / URL | Primary Bucket(s) |
| :--- | :--- | :--- |
| **Rao, Wong, & Callison-Burch (2026)** — *Detecting & Correcting Reference Hallucinations in LLMs & Deep Research* | [arXiv:2604.03173](https://arxiv.org/abs/2604.03173) | Bucket 1 |
| **Zhan et al. (2026)** — *DeepHalluBench: Hallucination Evaluation in Full Research Trajectory* (PING Taxonomy) | [arXiv:2601.22984](https://arxiv.org/abs/2601.22984) | Bucket 1 |
| **Zhao, Wang, Stuart, de Vaan, Ginsparg, & Yin (2026)** — *LLM hallucinations in the wild: 111M references* | [arXiv:2605.07723](https://arxiv.org/abs/2605.07723) | Bucket 1, 2 |
| **Phantom References (2026)** — *Hallucinated Citations Surviving Peer Review at Top-Tier Conferences* | [arXiv:2607.00738](https://arxiv.org/abs/2607.00738) | Bucket 1 |
| **FutureHouse (2024)** — *PaperQA2: Superhuman Synthesis of Scientific Knowledge* | [arXiv:2409.13740](https://arxiv.org/abs/2409.13740) | Bucket 1, 2 |
| **AI2 / AllenAI (2024)** — *OpenScholar: Retrieval-Augmented Scientific Literature Synthesis* | [arXiv:2411.14199](https://arxiv.org/abs/2411.14199) | Bucket 1 |
| **Agarwal et al. (2024)** — *LitLLM: A Toolkit for Scientific Literature Review* | [arXiv:2402.01788](https://arxiv.org/abs/2402.01788) | Bucket 1 |
| **Frieder, Berner, Petersen, & Lukasiewicz (2023/2024)** — *Large Language Models for Mathematicians* | [arXiv:2312.04556](https://arxiv.org/abs/2312.04556) | Bucket 1 |
| **Tom Verhoeff (2026)** — *AI-Friendly LaTeX: LaTeX Code as a Knowledge Source for RAG* | [arXiv:2605.22923](https://arxiv.org/abs/2605.22923) | Bucket 2 |
| **Petrov, Dekoninck, & Vechev (2025)** — *BrokenMath: Sycophancy in Theorem Proving with LLMs* | [arXiv:2510.04721](https://arxiv.org/abs/2510.04721) | Bucket 3, 5, 8 |
| **Banerjee & Bhattacharjee (2026)** — *Failure Modes of LLMs on Research-Level Math* (Premise Smuggling) | [arXiv:2606.24902](https://arxiv.org/abs/2606.24902) | Bucket 3 |
| **Xiaokai Li et al. (2026)** — *AI has its own style in mathematical proving* (Euclid's Elements) | [arXiv:2611.16527](https://arxiv.org/abs/2611.16527) | Bucket 4 |
| **Abouzaid et al. (2026)** — *First Proof* | [arXiv:2602.05192](https://arxiv.org/abs/2602.05192) · [1stproof.org](https://1stproof.org/) | Bucket 4, 8 |
| **Johannes Schmitt et al. (2026)** — *ProofCouncil: An LLM Agent for Solving Open Math Problems* | [arXiv:2607.09474](https://arxiv.org/abs/2607.09474) | Bucket 4 |
| **Dekoninck, Petrov, Vechev et al. (2025)** — *The Open Proof Corpus (OPC)* | [arXiv:2506.21621](https://arxiv.org/abs/2506.21621) · [proofcorpus.ai](https://proofcorpus.ai/) | Bucket 4, 5, 7 |
| **Petrov et al. (2025) / Balunović et al. (2025) / Dekoninck et al. (2026)** (ETH Zurich SRI Lab & INSAIT) — *Proof or Bluff?* / *MathArena* / *Beyond Benchmarks (BrokenArXiv)* | [arXiv:2503.21934](https://arxiv.org/abs/2503.21934) · [arXiv:2505.23281](https://arxiv.org/abs/2505.23281) · [arXiv:2605.00674](https://arxiv.org/abs/2605.00674) | Bucket 4, 5, 8 |
| **Charton, Ellenberg, Wagner, & Williamson (2024)** — *PatternBoost* | [arXiv:2411.00566](https://arxiv.org/abs/2411.00566) | Bucket 4 |
| **Novikov et al. (2025); Georgiev, Gómez-Serrano, Tao, Wagner (2025)** — *AlphaEvolve* | [arXiv:2506.13131](https://arxiv.org/abs/2506.13131) · [arXiv:2511.02864](https://arxiv.org/abs/2511.02864) | Bucket 4 |
| **Huang et al. (2025)** — *Pessimistic Verification for Open-Ended Math Questions* (`THUNLP-MT/pverify`) | [arXiv:2511.21522](https://arxiv.org/abs/2511.21522) | Bucket 5, 7 |
| **Zheng et al. (ACL 2025)** — *ProcessBench*; **Hard2Verify (2025)**; **Zhou et al. (2025)** — *MATH-VF* | [arXiv:2412.06559](https://arxiv.org/abs/2412.06559) · [arXiv:2510.13744](https://arxiv.org/abs/2510.13744) · [arXiv:2505.20869](https://arxiv.org/abs/2505.20869) | Bucket 5, 7 |
| **Harmonic (2025)** — *Aristotle*; **DeepSeek (2025)** — *DeepSeek-Prover-V2*; **Goedel-Prover / Architect** | [arXiv:2510.01346](https://arxiv.org/abs/2510.01346) · [arXiv:2504.21801](https://arxiv.org/abs/2504.21801) · [arXiv:2502.07640](https://arxiv.org/abs/2502.07640) · [arXiv:2606.06468](https://arxiv.org/abs/2606.06468) | Bucket 4, 5 |
| **Zhu et al. (2026)** — *LeanArchitect*; **Milikic et al. (2026)** — *LeanFlow* | [arXiv:2601.22554](https://arxiv.org/abs/2601.22554) · [arXiv:2607.20503](https://arxiv.org/abs/2607.20503) | Bucket 4, 5, 8 |
| **Wang et al. (2026)** — *FormalRx*; **Feng et al. (2026)** — *Paraphrase Failures*; **Shebzukhov (2026)** — *Cycle Consistency* | [arXiv:2607.04655](https://arxiv.org/abs/2607.04655) · [arXiv:2604.23135](https://arxiv.org/abs/2604.23135) · [arXiv:2603.24372](https://arxiv.org/abs/2603.24372) | Bucket 5 |
| **Kobak et al. (*Sci. Adv.* 2025)**; **Liang et al. (*Nat. Hum. Behav.* 2025)**; *Why Does ChatGPT 'Delve' So Much?* (2024) | [DOI: 10.1126/sciadv.adt3813](https://doi.org/10.1126/sciadv.adt3813) ([arXiv:2406.07016](https://arxiv.org/abs/2406.07016)) · [DOI: 10.1038/s41562-025-02273-8](https://doi.org/10.1038/s41562-025-02273-8) ([arXiv:2404.01268](https://arxiv.org/abs/2404.01268)) · [arXiv:2403.07183](https://arxiv.org/abs/2403.07183) · [arXiv:2412.11385](https://arxiv.org/abs/2412.11385) | Bucket 6, 9 |
| **Kusumegi et al. (*Science* Dec 2025)** — *Scientific production in the era of LLMs*; **He & Bu (*PNAS* 2026)** — *Journals' AI policies*; **Kwon (*Nature* May 2025)**; **Fichtl et al. (2026)** — *AI-Assisted Peer Review* | [DOI: 10.1126/science.adw3000](https://doi.org/10.1126/science.adw3000) · [DOI: 10.1073/pnas.2526734123](https://doi.org/10.1073/pnas.2526734123) · [DOI: 10.1038/d41586-025-01463-8](https://doi.org/10.1038/d41586-025-01463-8) · [arXiv:2608.03581](https://arxiv.org/abs/2608.03581) | Bucket 9 |
| **Peters & Chin-Yee (*R. Soc. Open Sci.* 2025)** — *Generalization bias*; **Hagar et al. (2025)**; **Epistemic Integrity (2024)**; **James et al. (ACL 2026 Findings)** — *RIGOURATE* | [DOI: 10.1098/rsos.241776](https://doi.org/10.1098/rsos.241776) ([arXiv:2504.00025](https://arxiv.org/abs/2504.00025)) · [arXiv:2509.25498](https://arxiv.org/abs/2509.25498) · [arXiv:2411.06528](https://arxiv.org/abs/2411.06528) | Bucket 9 |
| **Doshi & Hauser (*Sci. Adv.* 2024)**; **Sourati et al. (2025)**; **Wenger & Kenett (*PNAS Nexus*)**; **Anderson et al. (2024)** — *Homogenization* | [DOI: 10.1126/sciadv.adn5290](https://doi.org/10.1126/sciadv.adn5290) · [arXiv:2508.01491](https://arxiv.org/abs/2508.01491) · [arXiv:2501.19361](https://arxiv.org/abs/2501.19361) · [DOI: 10.1145/3635636.3656204](https://doi.org/10.1145/3635636.3656204) ([arXiv:2402.01536](https://arxiv.org/abs/2402.01536)) | Bucket 9 |
| **Hazra et al. (2025)** — *Value of AI-Assisted Scientific Writing*; **Da Silva et al. (2026)** — *Process-Oriented Evaluation* | [arXiv:2511.12529](https://arxiv.org/abs/2511.12529) · [arXiv:2606.15583](https://arxiv.org/abs/2606.15583) | Bucket 9 |
| **Anton Korinek (*JEL* 2023; NBER WP 33198, 2024; NBER WP 34202, 2025)** — *Generative AI & AI Agents for Economic Research* | [DOI: 10.1257/jel.20231736](https://doi.org/10.1257/jel.20231736) | Bucket 9 |
| **Üsküplü, Moss, & de Paiva (2026)** — *KnowTeX: Visualizing Mathematical Dependencies* | [arXiv:2601.15294](https://arxiv.org/abs/2601.15294) | Bucket 8 |
| **Kosmyna et al. (MIT Media Lab, 2025)** — *Your Brain on ChatGPT (Cognitive Debt)* | [arXiv:2506.08872](https://arxiv.org/abs/2506.08872) | Bucket 8 |
| **Lee, Sarkar, Tankelevitch et al. (MSR/CMU, CHI 2025)** — *Impact of GenAI on Critical Thinking* | [DOI: 10.1145/3706598.3713778](https://doi.org/10.1145/3706598.3713778) | Bucket 8 |
| **Shen & Tamkin (Anthropic, Jan 2026)** — *How AI Impacts Skill Formation* (RCT) | [arXiv:2601.20245](https://arxiv.org/abs/2601.20245) | Bucket 8 |
| **Terence Tao (ICM 2026)** — *Mathematics in the age of AI*; **Leiden Declaration (June 2026)**; **AI Usage Cards** | [arXiv:2608.16753](https://arxiv.org/abs/2608.16753) · [arXiv:2609.35334](https://arxiv.org/abs/2609.35334) · [arXiv:2303.03886](https://arxiv.org/abs/2303.03886) | Bucket 8 |
| **Broader Surveys & Deep Research Benches (2025–2026)** — *ResearcherBench*, *DeepResearch Bench*, *AI for Math Surveys* | [arXiv:2507.16280](https://arxiv.org/abs/2507.16280) · [arXiv:2506.11763](https://arxiv.org/abs/2506.11763) · [arXiv:2601.13209](https://arxiv.org/abs/2601.13209) · [arXiv:2606.08728](https://arxiv.org/abs/2606.08728) | Bucket 1, 4 |

### B. Mathematician Essays, Exposition Classics, Policies & Communities

| Source | URL / Location | Primary Bucket(s) |
| :--- | :--- | :--- |
| **Terence Tao** — *What's new* (Erdős #1026, OEIS pipeline, *New mathematical workflows*, *Advice on writing papers*, MathHelm) | [terrytao.wordpress.com](https://terrytao.wordpress.com/) · [Advice on writing papers](https://terrytao.wordpress.com/advice-on-writing-papers/) · [New workflows](https://terrytao.wordpress.com/2026/05/31/new-mathematical-workflows/) | Bucket 1, 3, 4, 6, 8 |
| **Proofs & Prompts** — Martin Hairer (*Writing math in the age of AI*, Aug 2026) & *Use LLMs to check your work* (Oct 2026) | [proofsandprompts.com](https://proofsandprompts.com/) · [Hairer essay](https://proofsandprompts.com/writing-mathematics-in-the-age-of-ai/) · [Check your work](https://proofsandprompts.com/use-llms-to-check-your-work/) | Bucket 3, 5, 6, 7 |
| **Timothy Gowers** (*Motivated proofs*, *What sort of maths are LLMs good at?*), **Kevin Buzzard / Xena**, **Thomas Kahle**, **Scott Aaronson** | [gowers.wordpress.com](https://gowers.wordpress.com/) · [xenaproject.wordpress.com](https://xenaproject.wordpress.com/) · [thomas-kahle.de](https://thomas-kahle.de/) · [scottaaronson.blog](https://scottaaronson.blog/) | Bucket 3, 4, 5 |
| **Exposition Classics:** Halmos (1970), Serre (2003), Knuth–Larrabee–Roberts (1989), Gopen & Swan (1990), Cochrane (2005), Keith Head, Marc Bellemare, Gentzkow & Shapiro (2014), *Wikipedia:Signs of AI writing* | [Halmos (Numdam)](http://www.numdam.org/item/EM_1970__16_1_3_0/) · [Serre video](https://www.youtube.com/watch?v=ECQyFzzBHlo) · [Knuth KLR](https://cs.stanford.edu/~knuth/klr.html) · [Head Intro Formula](https://blogs.ubc.ca/khead/research/the-introduction-formula/) · [Bellemare](https://mfbellemare.com/wordpress/how-to-write-applied-papers-in-economics/) · [Gentzkow–Shapiro PDF](http://web.stanford.edu/~gentzkow/research/CodeAndData.pdf) · [Wikipedia AI signs](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) | Bucket 6, 9 |
| **Policies & Declarations:** Leiden Declaration, SIAM, LMS, arXiv, Elsevier, Springer Nature, AEA, AI Usage Cards, ETH/Oxford/MIT/Harvard CMSA | [leidendeclaration.ai](https://leidendeclaration.ai) · [SIAM](https://epubs.siam.org/artificial-intelligence) · [LMS](https://www.lms.ac.uk/publications/artificial-intelligence) · [arXiv](https://arxiv.org/help/policies/ai_language_tools) · [Elsevier](https://www.elsevier.com/about/policies-and-standards/the-use-of-generative-ai-and-ai-assisted-technologies-in-writing-tools) · [Springer Nature](https://group.springernature.com/gp/group/ai/ai-guidance-for-our-researchers-and-communities) · [AEA](https://www.aeaweb.org/journals/policies) · [ai-cards.org](https://ai-cards.org) | Bucket 8, 9 |
| **MathOverflow & Forums:** MathOverflow threads (*"AI for the working (and also the retired) mathematician"*, *"Dossiers on LLMs in mathematical research"*, *"Examples for the use of AI and especially LLMs in major/notable mathematical developments"*), Lean Zulip, Academia SE, `r/math`, `r/LaTeX`, `r/GradSchool` | [MathOverflow AI tag](https://mathoverflow.net/questions/tagged/artificial-intelligence) | Bucket 1–8 |

### C. Open-Source & Practitioner Tooling

| Tool / Repo | URL | Primary Role |
| :--- | :--- | :--- |
| **PaperQA2** / **Undermind** | [github.com/Future-House/paper-qa](https://github.com/Future-House/paper-qa) · [undermind.ai](https://www.undermind.ai) | Grounded multi-paper RAG & high-recall discovery (Bucket 1–2) |
| **Better BibTeX** & **Zotero MCP** | [retorquere/zotero-better-bibtex](https://github.com/retorquere/zotero-better-bibtex) · [54yyyu/zotero-mcp](https://github.com/54yyyu/zotero-mcp) · [kujenga/zotero-mcp](https://github.com/kujenga/zotero-mcp) | Verified library SSOT & agent citation grounding (Bucket 1, 6) |
| **`paperpipe`** / **`arXiTeX`** / **`texglot`** | [hummat/paperpipe](https://github.com/hummat/paperpipe) · [uw-math-ai/arXiTeX](https://github.com/uw-math-ai/arXiTeX) · [Mengqi-Lei/texglot](https://github.com/Mengqi-Lei/texglot) | Raw arXiv `.tex` ingestion, theorem parsing & translation (Bucket 2) |
| **`teorth/estimates`** | [github.com/teorth/estimates](https://github.com/teorth/estimates) | Lightweight Python+SymPy tactic verifier for analytic inequalities (Bucket 4, 5) |
| **`lean-lsp-mcp`** / **Loogle** / **LeanSearch** / **Aristotle** | [oOo0oOo/lean-lsp-mcp](https://github.com/oOo0oOo/lean-lsp-mcp) · [loogle.lean-lang.org](https://loogle.lean-lang.org/) · [leansearch.net](https://leansearch.net/) · [harmonic.fun](https://harmonic.fun/) | Lean 4 + Mathlib AI verification & premise search stack (Bucket 5) |
| **`leanblueprint`** / **`LeanArchitect`** / **`proofgraph`** / **`KnowTeX`** | [PatrickMassot/leanblueprint](https://github.com/PatrickMassot/leanblueprint) · [hanwenzhu/LeanArchitect](https://github.com/hanwenzhu/LeanArchitect) · [PierreSenellart/proofgraph](https://github.com/PierreSenellart/proofgraph) · [ElifUskuplu/KnowTex](https://github.com/ElifUskuplu/KnowTex) | Informal & formal theorem-dependency DAGs (Bucket 2, 3, 5, 8) |
| **`claude-code-my-workflow`** / **`MixtapeTools`** / **`paulgp`** / **`pverify`** / **`quiver`** / **`cleveref`** | [pedrohcgs/claude-code-my-workflow](https://github.com/pedrohcgs/claude-code-my-workflow) · [scunning1975/MixtapeTools](https://github.com/scunning1975/MixtapeTools) · [paulgp/claude-container](https://github.com/paulgp/claude-container) · [paulgp/econ-ai-detector](https://github.com/paulgp/econ-ai-detector) · [THUNLP-MT/pverify](https://github.com/THUNLP-MT/pverify) · [q.uiver.app](https://q.uiver.app/) · [ctan.org/pkg/cleveref](https://ctan.org/pkg/cleveref) | Local LaTeX/econometrics Claude Code workflows, cross-language `referee2`, pessimistic QA, diagrams & cross-refs (Bucket 6, 7, 9) |
