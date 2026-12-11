# AI-Assisted Math & Econometrics Thesis Playbook, Blueprint & Audit Package

This directory houses the complete, practitioner-grounded reference playbook, tailored execution blueprint, reusable Standard Operating Procedure (SOP), and Stage 4 mathematical/red-team audit for executing a rigorous quantitative Master's thesis with LLMs without sacrificing proof correctness, citation integrity, or oral-defense mastery.

## 30-Second Quick-Start

1. **Need the general reference handbook (all 9 buckets, tools, benchmarks & prompts)?** Open [`01_math_llm_playbook.md`](01_math_llm_playbook.md).
2. **Executing this MSc Quantitative Finance ISD-filter thesis week-by-week?** Open [`02_thesis_execution_blueprint.md`](02_thesis_execution_blueprint.md).
3. **Want a drop-in, topic-agnostic SOP & `CLAUDE.md` kickoff prompt for future research projects?** Open [`03_reusable_math_llm_sop.md`](03_reusable_math_llm_sop.md).
4. **Preparing for the proposal meeting with prof. dr. Dick van Dijk (and reviewing every math/citation bug caught)?** Open [`04_proposal_audit_and_redteam.md`](04_proposal_audit_and_redteam.md) and run `python3 scripts/verify_proposal_math.py`.

---

## Package Index

| File | Purpose | Audience / When to Use |
| :--- | :--- | :--- |
| [`01_math_llm_playbook.md`](01_math_llm_playbook.md) | **Living Reference Playbook (9 Buckets):** Literature discovery, `.tex`-first synthesis (20–100 papers), scoping, proofs & CAS, 3-tier verification, LaTeX/Git & anti-slop style, pre-submission QA, thesis ops/integrity/defense/model stack, and **Scientific & Econometric Writing with AI**, plus a verified deduplicated Source Ledger. | Anytime you need a benchmark, tool matrix, or copy-paste prompt across the research lifecycle. |
| [`02_thesis_execution_blueprint.md`](02_thesis_execution_blueprint.md) | **Tailored Execution Blueprint (Topic ID27):** Strategic calls (skip Lean 4 → Tier 1 + Tier 2 + Blind Cross-Model Audit), claim-by-claim verification & whiteboard defense gates (`C1–C6`), local Git/LaTeX/Python/ALFRED repo layout, model routing, and Dec 2026 → Feb 2027 finishing schedule. | Weekly execution compass from proposal lock through oral defense. |
| [`03_reusable_math_llm_sop.md`](03_reusable_math_llm_sop.md) | **Generalized Reusable SOP:** Topic- and institution-agnostic standard operating procedure encoding every universal lesson from empirical research and real-world cross-model stress testing, complete with a Diagnostic Table and copy-paste AI assistant constitution. | Reusable across any future math, econometrics, statistics, or quantitative research paper/thesis. |
| [`04_proposal_audit_and_redteam.md`](04_proposal_audit_and_redteam.md) | **Stage 4 Proposal Audit & 5-Attacker Cross-Model Red-Team Summary:** Consolidated SymPy/SciPy math proofs, primary-source BibTeX & live FRED verification, cross-model Gemini + Claude Opus counterexamples (incl. small-shock Student-$t$ Schur–Cohn & Appendix B.1), and Top 5 supervisor meeting questions with crisp answers. | Proposal review, PR #1 walkthrough, and supervisor meeting preparation. |
| [`../scripts/verify_proposal_math.py`](../scripts/verify_proposal_math.py) | **Executable SymPy/SciPy Verification & Mutation Suite:** Independently verifies `P1–P3` and `C1–C6` symbolically and numerically, with 8/8 deliberate mutation tests caught (`exit 0`). | Run `python3 scripts/verify_proposal_math.py` locally to reproduce all algebraic & numerical certificates. |
