# kushiki-frame

**The Kūshiki Frame: shared form, the resolution 1-form, and cutoff sections**
— an unpublished working paper (v8.3), its Lean 4 core, a numerical check suite, and the QC logs.

## What is claimed (after the v7.5 withdrawals)

1. **Frame** (without assuming an observer): a state is its statistics on an informationally
   complete POVM; what independent fragments can share is an abelian subalgebra; an observer is
   defined as (factorisation x repeatable readout), and a repeatable Lueders readout is
   necessarily projective.
2. **Symmetric equiangular model**: closed forms for the redundancy curve I(S:F_l), the
   threshold law, D(1/2 || p_e) = -ln c and the discord D(F_l | S).
3. **Gaussian readout idealisation** (band-limited torus, ideal eigenvalue formula, Weyl window):
   pooling m fragments acts as t -> t/m (Thm 5.8); mode count and epsilon-packing count are dual
   (Thm 5.9); cutoff and scope change are two coordinates of one variable
   z = m ln(N^d / (eps Z_m)), so a change of resolution is the derivation d/dln z with eigenvalue
   d/2 (Thm 5.11); treating the cutoff as a section v(m) gives the apparent dimension
   d(1 + d ln v / d ln m), and only the fixed **relative depth** eps = eta * lambda_max keeps it
   equal to d (Thm 5.12). The resolution law (Cor 5.6) is conditional on the heat-kernel
   hypothesis (a) and reads N = v_{d_s} (m ln(1/eta)/t)^{d_s/2} (1+o(1)).
4. **Open**: conjecture (a) only — that a heat-kernel-type shared kernel arises from a generic
   interaction (realised by an interaction only in a Gaussian/line model, sec 5.6).
   Conjecture clauses (b) "common D" and (c) "value cutoff eps = e^{-mD}" are **withdrawn**
   (v7.5): a geometric kernel with >= 3 forms has D_xy proportional to distance^2, and the value
   cutoff gives apparent dimension 2d.
5. "Form is emptiness, emptiness is form" is used only as a label; geometry claims are scoped to
   the idealised Gaussian-torus model. Section 5.12 states what the frame does not cover.

## Contents

| file | what |
|---|---|
| `paper.md` | the paper (v8.3), with status tags `[known] [proved here] [Lean] [numeric] [conjecture]` and the full revision log + QC record (sec 11) |
| `paper-v1.md`, `paper-v6.md` | earlier versions kept for the record |
| `verify_shared_form.py`, `RESULTS.txt` | 122 numerical checks, numpy only (`python3 verify_shared_form.py` -> exit 0, 122 [OK] / 0 [FAIL]) |
| `lean/` | Lean 4 core: 15 theorems on 2x2 integer matrices, no Mathlib (`lake build`; `Check.lean` prints axioms) |
| `LEAN_BUILD.txt`, `LEAN_AXIOMS.txt` | build log and axiom report |
| `theory.md`, `guide-ja.md`, `README-ja.md`, `tests-ja.md` | Japanese notes: theory memo, plain guide, readme, test/falsification plan (P1-P9) |
| `explore_ideas.py`, `EXPLORE-ideas.txt` | exploratory checks behind v5-v6 |
| `review_agy/`, `jev/` | referee passes (Agy) and a separate numerical QC (JEV): prompts, outputs, review texts |
| `phase_plan_agy.md`, `asmr/` | plan for a sleep-ASMR explainer and its script/assets |

## Reproduce

```
python3 verify_shared_form.py        # 122 [OK] / 0 [FAIL]
cd lean && lake build && lake env lean Check.lean
```

## Licence

MIT (see `LICENSE`). No third-party code or content with other terms is included; the QC passes
were produced with Agy (a Gemini-based CLI) and JEV, and the assistant that prepared the repository
was Hermes Agent.

## Status

Unpublished working paper, v8.3 (2026-12-20). Not yet posted as a preprint. Comments welcome
via issues.
