# The Kūshiki Frame: self-reproducing readout, shared form, and a redundancy–resolution conjecture

**Status:** unpublished working paper (v1, 2026-12-20). Lean 4 core checked; numerical checks reproducible.

**Conventions.** `⟨·⟩` = text claims; each numbered proposition carries a status tag —
*[known]*, *[proved here]*, *[Lean]*, *[numeric]*, *[conjecture]*. Nothing is claimed beyond its tag.

---

## Abstract

We assemble a small, self-contained framework that gives a probability-and-matrix reading of the
sentence "form is emptiness, emptiness is form", and in doing so produces one concrete conjecture
about emergent geometry. The framework has three layers. (0) A state is nothing over and above its
statistics on an informationally complete POVM: for a SIC-POVM, ρ ↦ p is a bijection
(*[known]*, verified here to 8.9 × 10⁻¹⁶). (1) The part of a state that can be *shared* between
independent fragments is an abelian (commuting) subalgebra; the rest is a gauge orbit of the shared
statistics (*[known]* no-broadcasting, *[numeric]* here). (2) Independent fragments that have
recorded the same system agree on the form supported by the log-pool of their posteriors at a rate
governed by redundancy. Observers are **not** primitives: an observer is derived as a
(factorisation × repeatable readout), a repeatable readout is necessarily projective in finite
dimension (*[known]*), and "self" is a fixed point of the readout update (*[Lean]*). Combining (2)
with spectral geometry we state the **consensus–spectral principle (CSP)** and a
**redundancy–resolution conjecture**: if the shared kernel has spectral dimension d_s and each
fragment carries evidence D ≈ D(p_e‖½) nats, then the number of shareable cells is
N_cells ≍ v_d (mD)^{d_s/2}. All 28 numerical checks pass; 12 algebraic statements of the core are
formalised in Lean 4 without Mathlib. We are explicit about which steps are proven, which are
model computations, and which remain conjectural.

---

## 1. Introduction

Two ideas from quite different literatures meet in this note.

*Quantum Darwinism* (QD) explains objectivity by redundancy: the environment stores many
independent records of a preferred ("pointer") observable, so that many observers can learn the
same fact without disturbing each other (Zurek 2009; Ollivier–Poulin–Riedel 2004). The recently
proved structural results sharpen this: redundant records unify decoherent histories and QD
(Strasberg 2026, arXiv:2610.09845), and quantum error correction trades off against QD
(Maity–Onggadinata–Koh 2026, arXiv:2608.03944). On the other side, "spacetime from information"
programmes derive geometry or causal structure from entanglement or from an agent's predictive
model (LeMaitre–Perche 2026, arXiv:2611.03596; and the quantum-reference-frame literature, e.g.
Butterfield–Vanzella 2026, arXiv:2610.17225).

This note asks a narrow question: **what replaces the notion of "observer" if objectivity is
defined as what many fragments agree on?** Taking the question seriously removes the observer from
the list of primitives and leaves a short list: a finite-dimensional algebra, a state, a
factorisation, a dynamics. Everything else — "observer", "self", "objective form", "geometry" —
must be defined, and we define each so that it can be checked.

The outcome is not a new physical theory but a compact frame:

1. **Form is a probability vector** (layer 0), mathematically exact for informationally complete
   POVMs.
2. **Only commuting form can be shared** (layer 1), a corollary of no-broadcasting; the
   non-commuting part is a gauge orbit (empty of shareable content).
3. **The most probable form is the one that concentrates under pooling** (layer 2), with an
   explicit Chernoff rate; observers are derived, not assumed.
4. **A spectral reading of geometry and of the arrow** (§5): if the shared kernel has spectral
   dimension d_s, then the resolution of the shared world is bounded by the redundancy
   (*[conjecture]*), and the arrow of time is the monotone decay of the unshareable part in the
   models we checked.

The name *Kūshiki* (空色) is used only as a label for the frame.

**What is new here** (in the sense of "not found in the surveyed 2026 literature"; no priority
claim is made):
(i) the three-layer organisation of §3 with an explicit derivation of the observer (§4.1);
(ii) the redundancy–resolution conjecture of §5 and the numbers collected for it;
(iii) an operational arrow defined by the decay of the non-shareable part (§4.6).

## 2. Setting

Let 𝓐 = End(ℋ) with dim ℋ = d < ∞; a state is a density matrix ρ on ℋ; a measurement context is a
POVM. We write p_x = Tr(ρ M_x). No assumption about observers, agents or probabilities beyond
Born's rule is made.

**Lemma 1.1 (SIC identity; [known]).** Let {Π_x}, x = 1..d², be a SIC-POVM: Π_x = |ψ_x⟩⟨ψ_x|,
Tr Π_x Π_y = 1/3 for x ≠ y (d = 2), ∑_x Π_x = d·I. Then for every state ρ,
  ρ = d(d+1) ∑_x p_x Π_x − I,  p_x = (1/d) Tr(ρ Π_x),
i.e. ρ ↦ p is injective, with image the Bloch ball inside the probability simplex.

*check.* Numerically (d = 2, 200 random pure states): max |ρ_reconstructed − ρ| = 8.9 × 10⁻¹⁶;
∑_x M_x = I to 0; Tr Π_x Π_y ∈ {1, ⅓} as required.

*Remark (why it matters here).* (Lemma 1.1) says the state is a probability vector on a fixed
matrix frame: no "inner reality" beyond the statistics is needed. The quantum content sits in the
fact that the frame is a *non-commuting* set of matrices. We do not claim novelty for the identity
(see Renes–Blume-Kohout–Scott–Caves 2004; Fuchs's QBist writings).

**Layer 1 (shareability).** For a factorisation ℋ = ℋ_S ⊗ ℋ_{E_1} ⊗ … ⊗ ℋ_{E_m} and a POVM on S,
each fragment F ⊂ {E_k} induces a context. Two states are *gauge equivalent* relative to a family
of contexts when all statistics of that family agree. The formal statement used below is the
no-broadcasting theorem (Barnum–Caves–Fuchs–Jozsa–Schumacher 1996): non-commuting information
cannot be broadcast to two independent fragments. Hence the content that *all* fragments can
confirm is the commuting (classical) content. We therefore call the shared content the **form**
and the remainder the **empty part**; the terminology is bookkeeping, not physics.

## 3. The three layers, precisely

| layer | object | statement |
|---|---|---|
| 0 | (𝓐, ρ, {M_x}) | form = p = (Tr ρM_x)_x; ρ ↔ p bijective for informationally complete contexts |
| 1 | contexts D = {M^{(i)}} | shared content = abelian part; non-commuting part is a gauge orbit |
| 2 | fragment beliefs b_k over forms | agreement = concentration of the log-pool b ∝ ∏_k b_k |

**Layer 0 identity.** ρ ↔ p (Lemma 1.1).

**Layer 1 gauge orbit.** For the qubit, ρ and its Z-dephased partner share every Z-statistic and
differ only off-diagonally. *[numeric]* ρ = ½(I + 0.5 Z + 0.6 X) vs ½(I + 0.5 Z): Z-statistics
(0.75, 0.25) identical; Tr((ρ − ρ′)X) = 0.600.

**Layer 2 pooling.** Given m fragments whose posteriors over the pointer basis are b_k(s), the
pooled posterior is b*(s) ∝ ∏_k b_k(s). In the model below each fragment is an independent
binary channel with error p_e; concentrations and rates are in §4.3.

## 4. Propositions

### 4.1 The observer is derived, not assumed

**Definition O (repeatable readout).** A POVM M is *repeatable* if an immediate re-measurement
with the same M reproduces the first outcome,
  P(same) = ∑_x Tr(M_x ρ M_x) = ∑_x Tr(ρ M_x²) = 1,
which is the condition `P(same) = Tr ρ` for a state with `Tr ρ = 1`.

**Fact 4.1 ([known]; finite dimension).** A POVM that is repeatable for all states is projective.
In infinite dimension there exist non-orthogonal repeatable POVMs (quant-ph/0310041), so the
finite-dimensional restriction matters.

**Lean.** Write `psum r M := Σ_x tr(r M_x²)`, which is the repeat numerator
(Tr(M_x ρ M_x) = Tr(ρ M_x²)). For the 2-outcome X-family `isoX t`, whose normalised POVM is
`M_s = isoX t s / 2` (so `P(same) = psum/4`), the development proves for all `r`:
  `psum_isoX_one : psum r (isoX 1) = 4 tr r`   (projective; repeat probability = tr ρ = 1),
  `psum_isoX_zero : psum r (isoX 0) = 2 tr r`  (M_s = I/2; repeat probability = tr ρ/2),
and `psum_projZ : psum r projZ = tr r`. So within this family only the projective point is
self-reproducing. *[numeric, d = 2]* for a generic state: P(same) = 1.000000 (Z-projective),
0.666667 (trine POVM, 2/3), 0.500000 (SIC POVM, 1/2); all three satisfy ∑_x M_x = I.

**Definition F (self).** With a prior b₀ and per-step likelihood L, the self-update is
b_{n+1} ∝ b_n · L. *[Lean]* `belief_closed`: the unnormalised weight after n steps is
(a·L_+^n, b·L_−^n) (`ipow` recursion; proof by induction). Hence the ratio of weights is
multiplied by (L_+/L_−) each step and the fixed point of the update is a point mass on the more
probable form. *[numeric]* with p_e = 0.07926: residual 1 − b = 7.93 × 10⁻² (n = 1),
6.38 × 10⁻⁴ (n = 3), 3.02 × 10⁻⁹ (n = 8), 1.66 × 10⁻¹³ (n = 12), matching (p_e/(1−p_e))^n.

*Summary of §4.1:* "observer" = factorisation × repeatable readout; "self" = fixed point of the
readout update. Both are derived. The only primitive left from layer 1 is the factorisation.

### 4.2 The form that both readouts fix is the formless one

**Proposition 4.2 ([Lean]).** Let D_Z be the Z-dephasing and D_X the X-dephasing of a qubit
(represented here as 4·D_X). Then for every 2 × 2 rational ρ,
  D_X(D_Z ρ) = (Tr ρ / 2) I,
and D_Z is idempotent. A state fixed by both D_Z and D_X is a scalar multiple of I.

*Formal statement in the Lean development* (`dephX4_dephZ`):
`dephX4 (dephZ r) i j = (if i = j then tr r + tr r else 0)`, with `dephX4 = 4·D_X`;
`dephZ_idem`; `fixZ_offdiag` (a Z-fixed state has zero coherences); `fixZ_fixX_diag`
(a state fixed by both has equal diagonal entries).

*[numeric]* (D_X ∘ D_Z)^3 ρ = I/2 for ρ = ½(I + 0.5 X + 0.5 Z), purity 0.500000; the intersection
Fix(D_Z) ∩ Fix(D_X) is one-dimensional (only I), singular values of the constraint matrix
[1.414, 1, 1, 0].

*Reading.* A readout that tries to make itself at home in two mutually unbiased forms loses all
information: the common fixed point is the maximally mixed, i.e. "no form". This is the sharp
statement inside the frame of "form is emptiness".

### 4.3 Sharing: the redundancy plateau in a concrete model

Model (same as the numerical script): S a qubit; m environment qubits initialised in |0⟩; isometry
controlled by S: |0⟩_S → |0⟩^⊗m, |1⟩_S → |φ₁⟩^⊗m with |φ₁⟩ = cos θ |0⟩ + sin θ |1⟩, c := ⟨φ₀|φ₁⟩ = cos θ.
The global state is (|0⟩|φ₀⟩^⊗m + |1⟩|φ₁⟩^⊗m)/√2.

Parameters θ = 1.0 (c = 0.5403), m = 9, H(S) = 1 bit. Then, with F_ℓ the first ℓ fragments:

| ℓ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| I(S:F_ℓ)/H(S) | 0.778 | 0.938 | 0.982 | 0.996 | 1.004 | 1.018 | 1.062 | 1.222 | 2.000 |

*[numeric]* R_{5%} = m/ℓ* = 9/3 = 3.0; R_{1%} = 9/4 = 2.25. The value at ℓ = m is 2 (S and E purify);
the plateau is I/H(S) = 1. (Any deviation above 1 at large ℓ is the standard purification rise.)

**Proposition 4.3 (accessibility of the empty part; [numeric], analytic formula matched to 10⁻¹²).**
Let ρ_{01} be the off-diagonal block of ρ_{S F_ℓ} in the pointer basis. Then
  ‖ρ_{01}‖_★ = ½ c^{m−ℓ},   so   max_{‖O‖≤1} |Tr(ρ_{S F_ℓ}(X_S ⊗ O))| = c^{m−ℓ}.

| ℓ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| ‖ρ_{01}‖_★ = ½c^{m−ℓ} | 3.63e−3 | 6.72e−3 | 1.24e−2 | 2.30e−2 | 4.26e−2 | 7.89e−2 | 0.146 | 0.270 | 0.500 |

(The accessibility signal 2‖ρ_{01}‖_★ = c^{m−ℓ} is twice these entries: 7.26e−3 … 1.000.)

and Tr(ρ_S X) = c^m = 0.00392. So the X-content is present globally (it purifies at ℓ = m) but is
exponentially small in every proper fragment: the shareable form is the pointer content only.

### 4.4 Concentration of the pooled form

**Proposition 4.4 ([standard Chernoff bound; numeric]).** Each fragment independently outputs the
correct pointer value with error p_e = (1 − √(1 − c²))/2 (Helstrom). The majority vote over m
fragments errs with probability at most exp(−m D(p_e‖½)).

Numbers (θ = 1.0, p_e = 0.07926, D = 0.4162 nats): m = 1: 7.926e−2; m = 4: 1.874e−3;
m = 9: 3.002e−4 (bound 2.36e−2); m = 25: 1.015e−8; m = 81: 6.191e−24. Two disjoint observers
(4 and 5 fragments) agree with probability 0.9937.

*Reading.* "The most probable form is the one that gets shared" is here a theorem with an explicit
rate: agreement is exponential in m, the exponent being the per-fragment evidence D.

### 4.5 The factorisation is read off from the interaction

**Proposition 4.5 ([Lean] instance).** For H_int = Z ⊗ X on S ⊗ E, the algebra of S-observables
commuting with H_int is {A : [A ⊗ I, H_int] = 0} = span{I, Z} (dimension 2). *[numeric]* singular
values of the constraint map on 2 × 2 matrices: [2.828, 2.828, 0, 0].

This is an einselection statement in miniature (Zurek 1981/2003): the pointer algebra is a function
of the interaction, not of the observer. No general derivation of the factorisation from (𝓐, ρ, H)
is given here; that is precisely the hole left open in §5.

### 4.6 The arrow (model-level)

**Observation 4.6.** In the model above the coherence of S decays monotonically in the number k of
fragments that have interacted: |ρ₀₁| = 0.4000, 0.2161, 0.1168, 0.0631, 0.0341, 0.0184, 0.0100,
0.0054, 0.0029, 0.0016 for k = 0..9 (= |ρ₀₁(0)| · c^k). *[Lean]* `coher_comp`, `coherN_pow`:
k steps multiply off-diagonals by c^k.

We stress the obvious limitation: monotonicity is a feature of this model (each collision
multiplies the off-diagonal by c < 1). For general CPTP dynamics the coherence need not decay
monotonically. Hence we state the arrow only for CP-divisible semigroups, where the decay of
distinguishability is a theorem; the model is an illustration, not a proof.

### 4.7 Dimension from the shared kernel

Given a shared kernel K (a symmetric positive matrix on the set of forms) with eigenvalues λ_n,
define the counting function N(μ) = #{n : −ln λ_n ≤ μ} and the spectral dimension
d_s = 2 d ln N / d ln μ. For the heat kernel of a d-dimensional torus, λ_n = exp(−t|n|²), so
N(μ) = #{n ∈ ℤ^d : |n|² ≤ μ} and d_s = d (Weyl's law) — *[known]*.

*[numeric]* lattice counts over ℤ^d, μ ∈ [200, 1800]: fitted d_s = 0.9951 (d = 1), 1.9965 (d = 2),
2.9996 (d = 3).

## 5. The consensus–spectral principle (CSP) and the redundancy–resolution conjecture

**Principle (CSP; [programme]).** *Reality (for a given algebra, state, factorisation and dynamics)
is the family of forms whose log-pool over independent fragments concentrates. The speed of
concentration is the redundancy R; the residual is ε = e^{−mD}. The geometry of the shared world is
the spectral geometry of the shared kernel with eigenvalues cut at ε.*

**Conjecture 5.1 (redundancy–resolution; [conjecture]).** Let the shared kernel have spectral
dimension d_s and let the per-fragment evidence be D nats with m fragments. Then the number of
cells of the shared world that survive the noise floor ε = e^{−mD} is

  N_cells = v_d (mD)^{d_s/2},   v_d = π^{d/2} / Γ(d/2 + 1).

*Status.* Only the counting step is checkable and checked: *[numeric]*

| d | mD = 3.75 | mD = 10.4 | mD = 21.1 | Weyl volume v_d (mD)^{d/2} at mD = 21.1 |
|---|---|---|---|---|
| 1 | 3 | 7 | 9 | 9.19 |
| 2 | 9 | 37 | 69 | 66.29 |
| 3 | 27 | 147 | 437 | 405.99 |

(counts: #{n ∈ ℤ^d : |n|² ≤ mD}; ratios to the volume formula 0.77–1.13). The identification of the
cutoff with e^{−mD}, and the claim that the shared kernel of a physically realised environment
saturates this bound, are **not** proved here. Two further steps are also missing: (a) no
derivation is given of the variational form
  Π* = argmax_Π [ Σ_k I(S : f_k(Π)) − λ|Π| ]
proposed in the earlier notes; (b) the factorisation itself is still an input (§4.5 only handles
one interaction).

**Falsifiability.** (5.1) predicts that in any model where the shared kernel and the redundancy are
independently measurable, N_cells grows like (mD)^{d_s/2}: e.g. exponentially many modes above the
noise floor would refute the cutoff identification; saturation of N_cells for large m would refute
the power law.

## 6. Related work and what is not new

| reference | content | relation to this note |
|---|---|---|
| Strasberg, arXiv:2610.09845 (2026) | unifies decoherent histories and QD through "redundant records of the past" | used as the basis for the arrow (the record arrow is theirs) |
| Maity, Onggadinata, Koh, arXiv:2608.03944 (2026) | exact QEC–QD trade-off (no-go) | limits how much redundancy is available; CSP takes R as given |
| LeMaitre, Perche, arXiv:2611.03596 (2026) | Minkowski causal structure emerges in a learning agent's memory | an agent's predictive model is the mechanism; CSP does not use an agent |
| Butterfield, Vanzella, arXiv:2610.17225 (2026) | quantum reference frames via tetrads | layer-1 gauge quotient is the same kind of move |
| Zurek 2009; Ollivier–Poulin–Riedel 2004 | quantum Darwinism | the source of the redundancy plateau of §4.3 |
| Barnum et al. 1996 | no-broadcasting | basis of "shareable = commuting" |
| Renes–Blume-Kohout–Scott–Caves 2004 | SIC-POVMs | basis of Lemma 1.1 |
| quant-ph/0310041 | non-orthogonal repeatable measurements exist in infinite dimension | the finite-dimensional restriction in Fact 4.1 |

Not new: Lemma 1.1, Fact 4.1 (finite dim), Proposition 4.4 (Chernoff), §4.7 (Weyl's law), the QD
plateau of §4.3 as phenomenon. The frame's organisation, the observer derivation of §4.1, the
accessibility formula of Proposition 4.3, the redundancy–resolution conjecture, and the Lean
development are offered as the contribution.

## 7. Formal verification (Lean 4, no Mathlib)

Directory `lean/`, project `kushiki` (Lean 4.37.1, single import `Init.Data.Rat`). Build:
`lake build` → "Build completed successfully". Axioms: `#print axioms` for all 12 theorems lists
only `propext`, `Classical.choice`, `Quot.sound`; no `sorry`.

Formalised (all over `Int` with 2 × 2 integer matrices `Mat := Bool → Bool → Int`, `mul`, `tr`):

| name | statement | proposition |
|---|---|---|
| `dephX4_dephZ` | `dephX4 (dephZ r) i j = (i = j ? tr r + tr r : 0)` | 4.2 |
| `dephZ_idem` | `dephZ (dephZ r) = dephZ r` | 4.2 |
| `fixZ_offdiag` | Z-fixed ⇒ off-diagonals vanish | 4.2 |
| `dephX4_diag` | X-dephasing of a diagonal state = 2(a+d)·I (scaled) | 4.2 |
| `fixZ_fixX_diag` | fixed by both ⇒ equal diagonal entries | 4.2 |
| `psum_projZ` | projective Z-POVM (M_x = projZ, unnormalised): numerator = tr | 4.1 |
| `psum_isoX_one` | `isoX 1`: repeat numerator = 4 tr (P(same) = tr) | 4.1 |
| `psum_isoX_zero` | `isoX 0` (= I/2 POVM): repeat numerator = 2 tr (P(same) = tr/2) | 4.1 |
| `coher_comp` | `coher c₁ ∘ coher c₂ = coher (c₁ c₂)` | 4.6 |
| `coherN_pow` | k steps: `coher (c^k)` | 4.6 |
| `belief_closed` | n-step belief weights = (a·L_+^n, b·L_−^n) | 4.1 |
| `dephZ_diag` | Z-dephasing preserves the diagonal form | 4.2 |

**Not formalised** (and why): the no-broadcasting theorem and the Choi-type theorem (Fact 4.1 in
general) need operator/spectral theory beyond what the core library provides; the entropy plateau
and everything numerical is checked by the Python script instead; the operator-algebra language of
layer 1 is not formalised at all.

## 8. Numerical verification summary

`python3 verify_shared_form.py` (numpy only) → exit 0, **28 [OK] / 0 [FAIL]** (log in
`RESULTS.txt`). Groups: P1 (3 checks), P2 (2), P3 (6), P4 (3), P5 (6), P6 (1), P7 (3), P8 (2),
P9 (1), P10 (1).

## 9. Limitations (stated plainly)

1. Every "emergent" statement is a **model computation**; no theorem about generic interactions is
   proved.
2. The redundancy–resolution conjecture rests on a cutoff identification (ε = e^{−mD}) that is not
   derived; the lattice count is Weyl's law, not new mathematics.
3. The variational form Π* of CSP is not tested; λ is not calibrated.
4. The factorisation ℋ_S ⊗ ℋ_{E_1} ⊗ … is still an input; §4.5 is a single instance.
5. The arrow is limited to CP-divisible semigroups; in general coherences need not decay
   monotonically.
6. The finite-dimensional restriction in Fact 4.1 is essential (quant-ph/0310041).
7. The frame is a *frame*, not a derivation of quantum theory: state, algebra, factorisation and
   dynamics are inputs.
8. Theological/Buddhist vocabulary ("form", "emptiness") is bookkeeping. No claim is made that the
   Heart Sūtra states this formal content; the correspondence is a reading, offered as such.

## 10. Open problems

1. Derive the factorisation (and thus the pointer algebra) from (𝓐, ρ, H) alone.
2. Prove or refute Conjecture 5.1 in a model where both sides are measurable (e.g. a spin lattice
   with a dephasing environment, shared kernel from the two-point correlations).
3. Justify the cutoff ε = e^{−mD} from the geometry of the fragments' posteriors.
4. Turn the variational form of CSP into a theorem for a family of coarse-grainings.
5. Extend the Lean development: operator theory (finite-dimensional Hilbert space), the general
   repeatability theorem, and the entropy statements.

## References

- Zurek, W. H. Quantum Darwinism. *Nature Physics* 5, 181 (2009).
- Ollivier, H., Poulin, D., Riedel, C. J. Objective properties from subjective quantum states.
  *Phys. Rev. Lett.* 93, 220401 (2004).
- Barnum, H., Caves, C. M., Fuchs, C. A., Jozsa, R., Schumacher, B. Noncommuting mixed states
  cannot be broadcast. *Phys. Rev. Lett.* 76, 2818 (1996).
- Renes, J. M., Blume-Kohout, R., Scott, A. J., Caves, C. M. Symmetric informationally complete
  quantum measurements. *J. Math. Phys.* 45, 2171 (2004).
- Strasberg, P. Redundant records of the past: unifying quantum Darwinism and decoherent
  histories. arXiv:2610.09845 (2026).
- Maity, A., Onggadinata, K., Koh, T. S. Exact tradeoff between quantum error correction and
  quantum Darwinism: an information-theoretic no-go theorem. arXiv:2608.03944 (2026).
- LeMaitre, P. A., Perche, T. R. Spacetime emergence in the memory of a learning agent.
  arXiv:2611.03596 (2026).
- Butterfield, J., Vanzella, D. A. T. Quantum reference frames in terms of tetrads.
  arXiv:2610.17225 (2026).
- Non-orthogonal repeatable quantum measurements (infinite-dimensional counterexample),
  arXiv:quant-ph/0310041.
- Hidden-variable-free finite-dimensional repeatability: Choi, M.-D., *Linear Algebra Appl.* 10,
  285 (1975); Davies–Lewis (1970).
