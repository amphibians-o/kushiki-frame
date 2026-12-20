# The Kūshiki Frame: shared form, the resolution 1-form, and cutoff sections

**Status:** unpublished working paper (v8.3, 2026-12-20; v1 kept as `paper-v1.md`). Lean 4 core checked; numerical checks reproducible.

**Conventions.** `⟨·⟩` = text claims; each numbered proposition carries a status tag —
*[known]*, *[proved here]*, *[Lean]*, *[numeric]*, *[conjecture]*. Nothing is claimed beyond its tag.

---

## Abstract

We study what independent fragments of a quantum system can share, in two idealised models;
"form is emptiness, emptiness is form" is used only as a label for the bookkeeping (a state is
nothing over its statistics on an informationally complete POVM; what independent fragments can
share is an abelian subalgebra; fragments that recorded the same system agree through the
log-pool of their posteriors). Two parts follow. (i) A frame without an observer: an
observer is defined as (factorisation × repeatable readout) — the factorisation stays an input —
and a repeatable Lüders readout is necessarily projective (proved here; Lean covers a few 2×2
instances). (ii) An idealised resolution geometry for
postulated models: in a symmetric equiangular model the redundancy curve is closed-form
(Thm 5.2) with evidence D = −ln c and overlap e^{−mD} (Thm 5.4); for a postulated Gaussian torus
kernel pooling m fragments acts as t ↦ t/m (Thm 5.8), mode and ε-packing counts are dual
(Thm 5.9), and in the aliasing-free idealisation (m, ε) act only through z = m ln(N^d/(ε Z_m)) (N^d modes,
Z_m = Σ_n exp(−(t/m)|2πn|²)) — resolution change is the derivation ∂_{ln z} with eigenvalue d/2,
in the Weyl window (Thm 5.11). Treating the cutoff
as a section v(m) := ln(λ_max^{(m)}/ε) of this 1-form, the apparent dimension is d (1 + d ln v/d ln m);
only the relative-depth family ε = η λ_max^{(m)} (0 < η < 1, λ_max^{(m)} = N^d/Z_m) gives the actual
dimension d, while ε = e^{−mD} gives 2d asymptotically and is withdrawn (Thm 5.12). Open: kernel emergence (a) and the factorisation (an input); the common-D clause is withdrawn (it
fails for any geometric kernel with ≥ 3 forms) and no identification ln(1/η) = D is made. 122 numerical checks; 15 Lean statements (a 2×2 core). The Buddhist vocabulary is a label.

**Plain description.** Many independent fragments record the same system. What they can all
agree on is the commuting part of its state, and pooling m records sharpens the agreement at a
rate set by the evidence D of one record. How much world does that agreement support? Counting
cells needs a cutoff — and the cutoff and the number of records turn out not to be independent:
they enter only through one variable z. Changing the resolution is then a derivative with
eigenvalue d/2 — half the dimension d of the form space, the cell count growing as z^{d/2} — and
which cutoff rule one calls "the cutoff" is a section of this 1-form, of which only the scale-free
choice (threshold relative to the top eigenvalue) keeps the apparent dimension equal to d.

## 1. Introduction: the argument

**Thesis (scoped).** In the idealised Gaussian-torus model of §5.7–5.11 (band-limited,
aliasing-free, Weyl window) the shared world has no geometry of its own: its apparent dimension
is the eigenvalue of the derivation ∂_{ln z} on the single variable z = m ln(N^d/(ε Z_m)), whose
two coordinates are the external cutoff ε and the redundancy m. Which cutoff one calls "the
cutoff" is a choice of section of this 1-form, and only the threshold measured in units of the
top eigenvalue keeps the apparent dimension equal to d (Theorem 5.12). Outside that model the
paper proves the frame (§3–§4) and the equiangular closed forms (§5.1–5.4 and Lemma 5.10) and claims
nothing about geometry.

**The question.** Two literatures meet here. *Quantum Darwinism* explains objectivity by
redundancy: the environment stores many independent records of a preferred ("pointer")
observable, so many observers can learn the same fact without disturbing each other (Zurek 2009;
Ollivier–Poulin–Riedel 2004), and recent structural results tie redundant records to decoherent
histories (Strasberg 2026, arXiv:2610.09845) and to quantum error correction
(Maity–Onggadinata–Koh 2026, arXiv:2608.03944). "Spacetime from information" programmes derive
geometry or causal structure from entanglement or from an agent's predictive model
(LeMaitre–Perche 2026, arXiv:2611.03596; quantum reference frames, Butterfield–Vanzella 2026,
arXiv:2610.17225). The narrow question of this note is: **what replaces the notion of "observer"
if objectivity is defined as what many fragments agree on?** Taking it seriously removes the
observer from the list of primitives and leaves a short list — a finite-dimensional algebra, a
state, a factorisation, a dynamics — from which "observer", "self", "objective form" and
"geometry" must be *defined*.

**The argument in five steps.**

*S1 (form is a probability vector).* A state is nothing over and above its statistics on an
informationally complete POVM: for a SIC-POVM, ρ ↦ p is injective with image the Bloch ball
(Lemma 1.1; *[known]*, verified to 8.9e−16). "Form" = a probability vector; "emptiness" = the
absence of an ontic carrier behind it.

*S2 (only commuting form is shared).* The part of a state that independent fragments can share is
an abelian subalgebra; the non-commuting part is a gauge orbit of the shared statistics
(no-broadcasting; §3–§4). A repeatable readout (Lüders instrument) is necessarily projective, and
"self" is a fixed point of the readout update (*[proved here]*; the 2×2 core is *[Lean]*).

*S3 (agreeing is pooling).* Independent fragments that have recorded the same system agree on
the form supported by the log-pool of their posteriors; the agreement concentrates at a rate set
by the redundancy R, with an explicit Chernoff rate (Proposition 4.4). Observers are derived: an
observer is (factorisation × repeatable readout). The entrywise overlap of two distinct forms
after m fragments is e^{−mD}, with D = −ln c the Chernoff-type evidence of one fragment
(Theorem 5.4).

*S4 (resolution is one variable).* In the Gaussian readout the pooling of m fragments is the
same kernel at time t/m (Theorem 5.8). The external cutoff C_ε and the scope change S_m are two
coordinates of the *single* variable

  z = m (u + a_m),   u = ln(1/ε),   a_m = ln(N^d/Z_m) = a_1 − (d/2) ln m + O(1),

in the sense that, in the ideal eigenvalue formula of Theorem 5.8(ii), the surviving mode set of
the pooled, truncated kernel is exactly {n : t|2πn|² ≤ z} (Theorem 5.11). Hence the description is a function of z alone, and "resolution
change" is the derivation ∂_{ln z} with eigenvalue d/2.

*S5 (which cutoff is a section; the dimension is the eigenvalue).* Treating the cutoff as a
variable — a section v(m) := ln(λ_max^{(m)}/ε(m)) of the 1-form, the threshold measured in units
of the top eigenvalue — the apparent dimension of the shared world is

  d_s^{app} = 2 d ln N / d ln m = d (1 + d ln v / d ln m)   (Theorem 5.12).

A scope-independent dimension equal to the dimension d of the form space is obtained only by the
fixed *relative* depth v = const, ε = η λ_max^{(m)}; that is exactly the frame in which the
resolution law of Corollary 5.6 reads N = v_d (m ln(1/η)/(4π²t))^{d/2}. A fixed *absolute*
threshold drifts (d_s^{app} = d(1 − (d/2)/(D + a_m))); the *value* cutoff ε = e^{−mD} of the
original conjecture (identification (c) of §5.6) is the section v = mD + a_m with d_s^{app} → 2d,
and is therefore not retained.

**Main results.**

| # | statement | status |
|---|---|---|
| 5.2 | I(S:F_ℓ) = H_d(c^m) + H_d(c^ℓ) − H_d(c^{m−ℓ}) in M(d, m, c) | proved; numeric 5e−14 |
| 5.3 | deficit expansion; ℓ* = ℓ_c + O(1); ceiling rule refuted by a counterexample | proved + 72-point scan |
| 5.4 | D(½‖p_e) = −ln c; entrywise overlap after m fragments = e^{−mD} | proved |
| 5.5, 5.6 | N_cells = v_{d_s}(m ln(1/η)/t)^{d_s/2}(1+o(1)) | conditional: heat-kernel type (a) + pooling t ↦ t/m (5.8) + the relative-depth section of 5.12; no D appears |
| 5.8 | (G_t)^m = G_{t/m}: pooling rescales time | proved (i); (ii) ≃ up to aliasing and band cutoff |
| 5.9 | mode count × ε-packing count ∈ [(4πt)^{−d}, (2πt)^{−d}] | proved |
| 5.10 | D(F_ℓ \| S) = H_d(c^m) − H_d(c^{m−ℓ}) (measurement on S) | proved |
| 5.11 | z = m(u + a_m): surviving mode set = {t\|2πn\|² ≤ z}; transport; Weyl law; derivative formulas | proved (ideal eigenvalue formula) |
| 5.12 | cutoff as section v(m): d_s^{app} = d(1 + d ln v/d ln m); forced section v = const | proved (same domain) |
| 5.7 | conjecture (a): geometric kernel from a generic interaction; (b) common D and (c) value cutoff withdrawn | (a) open |

**What is not claimed.** Nothing is said about what the unconfirmable "is" (only where the
frame's quantities stop being defined, §5.12). No derivation of a geometric kernel from a generic interaction is given
((a) of Conjecture 5.7 is open); the factorisation ℋ_S ⊗ ℋ_E is an input; the identification of
the Gaussian model with a physical environment is not attempted; "emptiness" and the slogan are
used as a label for the algebra of §3, not as a mathematical object; and the one-parameter family
of forced sections (η ∈ (0,1)) leaves the scale: no identification with D is made.

**Roadmap.** §2–§4 give the frame (set-up, three layers, propositions, including the derived
observer and the sharing model). §5 is the main body: §5.1–5.6 and §5.9 the symmetric equiangular
model (S3: the evidence D, the resolution law, the discord), §5.7–5.8 and §5.10–5.11 the
resolution geometry (S4–S5: the Gaussian family, the duality, the 1-form, the section
classification), and §5.12 what the frame does not cover. §6 relates the frame to
the literature, §7 the Lean development, §8 the numerical checks, §9–§10 limitations and open
problems, §11 the revision log with its referee passes.

## 2. Setting

Let 𝓐 = End(ℋ) with dim ℋ = d < ∞; a state is a density matrix ρ on ℋ; a measurement context is a
POVM. We write p_x = Tr(ρ M_x). No assumption about observers, agents or probabilities beyond
Born's rule is made.

**Lemma 1.1 (SIC identity; [known]).** Let {Π_x}, x = 1..d², be a SIC-POVM: Π_x = |ψ_x⟩⟨ψ_x|,
Tr Π_x Π_y = 1/3 for x ≠ y (d = 2), ∑_x Π_x = d·I. Then for every state ρ,
  ρ = (d+1) ∑_x p_x Π_x − I,  p_x = (1/d) Tr(ρ Π_x),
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
| 0 | (𝓐, ρ, {M_x}) | form = p = (Tr ρM_x)_x; ρ ↦ p injective (image the Bloch ball) for informationally complete contexts |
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

**Definition O (repeatable readout; Lüders instrument).** A POVM M is *repeatable* if an immediate
re-measurement of the same POVM — implemented, as in the rest of this paper, by the Lüders
instrument with Kraus operators K_x = √M_x — reproduces the first outcome:
  P(same) = ∑_x Tr(M_x ρ M_x) = ∑_x Tr(ρ M_x²) = 1  (= Tr ρ when Tr ρ = 1).
We restrict Definition O to the Lüders instrument. "Repeatability" for a general instrument
(K_x ≠ √M_x implementing the same POVM) is a different notion and is outside the scope of this
paper; in particular the non-orthogonal repeatable measurements of quant-ph/0310041 belong to that
other notion (and are infinite-dimensional).

**Fact 4.1 ([proved here]; Lüders instrument, any dimension).** If P(same) = 1 for every state,
the POVM is projective.
*Proof.* P(same) = Tr(ρ Σ_x M_x²); requiring this to equal Tr ρ for all ρ gives Σ_x M_x² = I =
Σ_x M_x, i.e. Σ_x (M_x − M_x²) = 0. For 0 ≤ M_x ≤ I each term is non-negative,
M_x − M_x² = M_x^{1/2}(I − M_x)M_x^{1/2} ≥ 0, so M_x² = M_x for all x. ∎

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
the plateau is I/H(S) = 1. These entries are the d = 2 evaluation of the closed form proved in
Theorem 5.2. (Any deviation above 1 at large ℓ is the standard purification rise.)

**Proposition 4.3 (accessibility of the empty part; [numeric], analytic formula matched to 10⁻¹²).**
Let ρ_{01} be the off-diagonal block of ρ_{S F_ℓ} in the pointer basis. Then
  ‖ρ_{01}‖_★ = ½ c^{m−ℓ},   so   max_{‖O‖≤1} |Tr(ρ_{S F_ℓ}(X_S ⊗ O))| = c^{m−ℓ}.

| ℓ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| ‖ρ_{01}‖_★ = ½c^{m−ℓ} | 3.63e−3 | 6.72e−3 | 1.24e−2 | 2.30e−2 | 4.26e−2 | 7.89e−2 | 0.146 | 0.270 | 0.500 |

(The accessibility signal 2‖ρ_{01}‖_★ = c^{m−ℓ} is twice these entries: 7.26e−3 … 1.000.)

and Tr(ρ_S X) = c^m = 0.00392. So the X-content is present globally (it purifies at ℓ = m) but
decays as c^{m−ℓ}: it is exponentially small for fragments with m − ℓ ≫ 1 (a single fragment,
ℓ = 1, sees c^{m−1} = c⁸ = 7.26 × 10⁻³), while at ℓ = m − 1 the value c = 0.54 is not small. The
statement "exponentially small" is therefore to be read with m − ℓ ≫ 1.

### 4.4 Concentration of the pooled form

**Proposition 4.4 ([standard Chernoff bound; numeric]).** Each fragment independently outputs the
correct pointer value with error p_e = (1 − √(1 − c²))/2 (Helstrom). The majority vote over m
fragments fails (wrong majority, or a tie for even m) with probability at most
  exp(−m D(½‖p_e)) = c^m,   where   D(½‖p_e) = −½ ln(4 p_e(1 − p_e)) = −ln c.
The exponent is D(½‖p_e), not D(p_e‖½): for p_e < ½,
P(errors ≥ m/2) ≤ exp(−m inf_{q ≥ ½} D(q‖p_e)) = exp(−m D(½‖p_e)).

Numbers (θ = 1.0, p_e = 0.0792645, D(½‖p_e) = 0.61563 nats, e^{−mD} = c^m):

| m | 1 | 4 | 9 | 25 | 81 |
|---|---|---|---|---|---|
| P(no correct majority) | 7.926e−2 | 3.383e−2 | 3.002e−4 | 1.015e−8 | 6.191e−24 |
| c^m (Chernoff bound) | 5.403e−1 | 8.522e−2 | 3.924e−3 | 2.070e−7 | 2.206e−22 |

For m = 4 the failure splits into P(wrong majority) = 1.874e−3 and P(tie) = 3.196e−2. Two disjoint
observers (4 and 5 fragments; a 2–2 tie counts as "no decision", not as agreement) produce
outcomes that agree with probability 0.9619 = P(both right) + P(both wrong) =
0.9662·0.9956 + 0.00187·0.00441.

*Reading.* "The most probable form is the one that gets shared" is a theorem with an explicit
rate: failure is exponential in m with exponent −ln c, which is exactly the decay rate c^{m} of
the unshareable coherence in Proposition 4.3. In the equiangular model this is the same number D = −ln c; no geometric identification with a
cutoff is claimed (clause (c) withdrawn, v7.5).

### 4.5 The pointer algebra is read off from the interaction (the factorisation is not)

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
distinguishability is a theorem; the model is an illustration, not a proof. The direction agrees
with the record-based arrow obtained by unifying decoherent histories with QD (Strasberg 2026,
arXiv:2610.09845).

### 4.7 Dimension from the shared kernel

Given a shared kernel K (a symmetric positive matrix on the set of forms) with eigenvalues λ_n,
define the counting function N(μ) = #{n : −ln λ_n ≤ μ} and the spectral dimension
d_s = 2 d ln N / d ln μ. For the heat kernel of a d-dimensional torus, λ_n = exp(−t|n|²), so
N(μ) = #{n ∈ ℤ^d : |n|² ≤ μ} and d_s = d (Weyl's law) — *[known]*.

*[numeric]* lattice counts over ℤ^d, μ ∈ [200, 1800]: fitted d_s = 0.9951 (d = 1), 1.9965 (d = 2),
2.9996 (d = 3).

## 5. The consensus–spectral principle (CSP): what is proved, and what remains

**Principle (CSP; [programme]).** *Reality (for a given algebra, state, factorisation and dynamics)
is the family of forms whose log-pool over independent fragments concentrates. The speed of
concentration is the redundancy R; the residual of one fragment's record is e^{−D}. The geometry of
the shared world is the spectral geometry of the shared kernel cut at a relative depth η of the
top eigenvalue — the cutoff is a section, Thm 5.12.*

In v1 of this paper the resolution statement was a conjecture. It is now a theorem under one explicit
hypothesis (a) plus the pooling and cutoff prescriptions of Theorem 5.8 and Theorem 5.12; what
remains conjectural is stated in §5.6.

Reading guide: §5.1–5.6 and §5.9 are the symmetric equiangular model (step S3: the evidence D, the
resolution law, the discord); §5.7–5.8 and §5.10–5.11 are the resolution geometry (steps S4–S5,
the main body: Gaussian family, the 1-form, the section classification); §5.8 (duality) is a side
result; §5.12 states what the frame does not cover.

### 5.1 The symmetric equiangular model M(d, m, c)

ℋ_S = ℂ^d, ℋ_E = (ℂ^d)^{⊗m}; unit vectors φ_1, …, φ_d with ⟨φ_s|φ_t⟩ = c ∈ (0,1) for s ≠ t
(equiangular), and

  |Ψ⟩ = d^{−1/2} Σ_{s=1}^d |s⟩ ⊗ |φ_s⟩^{⊗m},   F_ℓ = first ℓ fragments (0 ≤ ℓ ≤ m).

d = 2 is the model of §4.3 (c = cos θ). For d = 3 the triple exists for every c ∈ [0,1]:
φ_s = a|0⟩ + b(ω^s|1⟩ + ω^{2s}|2⟩), a = √((1+2c)/3), b = √((1−c)/3), ω = e^{2πi/3}.

### 5.2 Closed form for the redundancy curve

**Theorem 5.2 ([proved here]).** In M(d, m, c), for every 0 ≤ ℓ ≤ m,

  I(S : F_ℓ) = H_d(c^m) + H_d(c^ℓ) − H_d(c^{m−ℓ}),

where H_d(v) := −p₊ log₂ p₊ − (d−1) p₋ log₂ p₋,  p₊ = (1 + (d−1)v)/d,  p₋ = (1 − v)/d is the
entropy of the equiangular state with overlap v (H_2(v) = h((1+v)/2)).

*Proof.* Three spectra. (i) ρ_S = Tr_E |Ψ⟩⟨Ψ| = d^{−1}[(1 − c^m) I + c^m J] (J = all-ones), because
⟨φ_s^{⊗m}|φ_t^{⊗m}⟩ = c^m for s ≠ t; its eigenvalues are (1 + (d−1)c^m)/d once and (1 − c^m)/d
(d−1) times, so S(ρ_S) = H_d(c^m). (ii) ρ_{F_ℓ} = d^{−1} Σ_s |φ_s^{⊗ℓ}⟩⟨φ_s^{⊗ℓ}|, whose Gram
matrix G_{st} = c^{ℓ(1−δ_{st})} = (1 − c^ℓ) I + c^ℓ J, so the spectrum of ρ_{F_ℓ} is d^{−1} ×
spec(G) and S(ρ_{F_ℓ}) = H_d(c^ℓ). (iii) ρ_{S F_ℓ} = d^{−1} Σ_{s,t} c^{(m−ℓ)(1−δ_{st})} |ψ_s⟩⟨ψ_t|
with ψ_s = |s⟩ ⊗ |φ_s^{⊗ℓ}⟩ orthonormal (⟨s|t⟩ = 0 for s ≠ t); hence ρ_{S F_ℓ} is unitarily
equivalent to d^{−1}[(1 − c^{m−ℓ}) I + c^{m−ℓ} J] ⊕ 0 (the orthogonal complement of
span{ψ_1, …, ψ_d} inside S ⊗ F_ℓ is in the kernel), and S(ρ_{S F_ℓ}) = H_d(c^{m−ℓ}). Then
I = S(S) + S(F_ℓ) − S(SF_ℓ). ∎

*Check (numeric, `RESULTS.txt` P11).* Formula vs direct density-matrix computation:
(d, m, θ) = (2, 9, 1.0): max deviation 5.1e−14; (3, 4, 1.0): 3.6e−15; (3, 3, 0.7): 8.9e−16.
The table of §4.3 is exactly this formula evaluated at d = 2, c = cos 1.0.

### 5.3 Deficit, and the redundancy–evidence law

**Theorem 5.3 ([proved here, asymptotic]).** With δ_ℓ := 1 − I(S:F_ℓ)/log₂ d and D := ln(1/c),

  log₂ d − I(S:F_ℓ) = A₂ (c^{2ℓ} − c^{2(m−ℓ)} + c^{2m}) − A₃ (c^{3ℓ} − c^{3(m−ℓ)} + c^{3m})
                       + O(c^{4ℓ} + c^{4(m−ℓ)}),

with A₂ = (d−1)/(2 ln 2) and A₃ = (d−1)(d−2)/(6 ln 2) (A₃ = 0 at d = 2). Consequently, for
δ → 0 with m ≫ 2ℓ_c,

  ℓ* := min{ℓ : δ_ℓ ≤ δ} = ℓ_c + O(1),   ℓ_c = ln[ (d−1) / (2 δ ln 2 · log₂ d) ] / (2D),

and R_δ := m/ℓ* = 2mD / ln[(d−1)/(2δ ln 2 log₂ d)] · (1 + o(1)).

*Proof.* The entropy of the spectrum of Theorem 5.2 expands as
H_d(v) = log₂ d − A₂ v² + A₃ v³ + O(v⁴) as v → 0 (Taylor expansion of the two eigenvalues
p₊, p₋); inserting v = c^ℓ, c^{m−ℓ}, c^m into Theorem 5.2 gives the displayed expansion. ∎

*Check (numeric).* (d, m, ℓ) = (2, 9, 3): exact δ = 0.017586 vs expansion 0.017511 (+0.4%);
(3, 6, 3): 0.000559 vs 0.000559; (3, 6, 2): 0.066777 vs 0.064159 (+3.9%); (4, 8, 2): 0.079939 vs
0.073663 (+7.9%). On the grid d ∈ {2, 3, 4}, δ ∈ {0.1, 0.05, 0.01, 0.002}, m ∈ {9, 16, 25, 49,
100, 400} (72 points) one has |ℓ* − ℓ_c| ≤ 1 in 72/72. The stronger rule ℓ* = ⌈ℓ_c⌉ is **false**
in general: at d = 3, m = 100, δ = 0.075 one has ℓ_c = 2.027 but δ_2 = 0.0727 ≤ δ, so ℓ* = 2
(this is the price of the O(c^{3ℓ}) term and is recorded in `RESULTS.txt` P11).

### 5.4 The entrywise noise floor is a theorem in this family

**Theorem 5.4 ([proved here]).** In M(d, m, c), let p_e = (1 − √(1 − c²))/2 be the single-fragment
Helstrom error. Then

  D(½‖p_e) = −ln c   exactly,   and the m-fragment form-overlap K_{st} := |⟨φ_s^{⊗m}|φ_t^{⊗m}⟩|
  equals 1 for s = t and c^m = e^{−m D(½‖p_e)} for s ≠ t.

For d = 2 the kernel K = [[1, c^m], [c^m, 1]] has eigenvalues 1 ± c^m (*[Lean]* `k2_eig_plus`,
`k2_eig_minus`).

*Proof.* 4 p_e (1 − p_e) = 1 − (1 − c²) = c², hence D(½‖p_e) = −½ ln(4 p_e(1 − p_e)) = −ln c. The
overlap is ⟨φ_s|φ_t⟩^m = c^m. ∎

*What this does and does not say.* It identifies the **entrywise** overlap of two distinct forms
after m fragments with e^{−mD}. It does **not** by itself produce an eigenvalue cutoff of a
*geometric* kernel: the d of §5.1 is the number of pointer forms, whereas the torus dimension d_s
of §5.5 is a property of a kernel on the form set (the shared kernel K_{st} of M(d, m, c) is the
featureless matrix (1 − c^m)I + c^m J, whose eigenvalues are 1 + (d−1)c^m and 1 − c^m — it carries
no geometry). For mixed fragment states the factorisation K_{st} = ∏_k F_k(s,t) is the
multiplicativity of fidelity for tensor products (standard), F_k = |⟨e_k(s)|e_k(t)⟩| in the pure
case.

### 5.5 Counting: the resolution law (given a geometric kernel)

**Theorem 5.5 ([proved here]; lattice count).** Let K be the heat kernel of a flat torus of
dimension d_s (eigenvalues λ_n = e^{−t μ_n}, μ_n = |n|², n ∈ ℤ^{d_s}, t the diffusion-time unit),
independent of the d of §5.1. Then

  N(ε) := #{n : λ_n ≥ ε} = v_{d_s} (ln(1/ε)/t)^{d_s/2} + O((ln(1/ε)/t)^{(d_s−1)/2}),
  v_{d_s} = π^{d_s/2}/Γ(d_s/2 + 1).

*Proof.* N(ε) = #{n : |n|² ≤ R²} with R² = ln(1/ε)/t; the number of lattice points in a ball of
radius R in ℝ^{d_s} differs from v_{d_s} R^{d_s} by O(R^{d_s−1}) (boundary layer). ∎

**Corollary 5.6 (resolution–redundancy law; conditional on (a), on the pooling of Theorem 5.8, and
on the cutoff section).** Suppose the shared kernel on forms is of flat-torus heat-kernel type
(eigenvalues e^{−t|n|²}, hypothesis (a) of §5.6), the m-fragment pooled kernel has time t/m
(Theorem 5.8), and the cutoff is taken at a fixed *relative depth* η ∈ (0,1) of the top eigenvalue
(§5.11, Theorem 5.12). Then the threshold is e^{−(t/m)|n|²} ≥ η, i.e. |n|² ≤ m ln(1/η)/t, and

  N_cells = v_{d_s} (m ln(1/η)/t)^{d_s/2} + O((m ln(1/η)/t)^{(d_s−1)/2}).

*Units.* With the convention k = 2πn of §5.7–5.11 the same count reads
v_{d_s}(m ln(1/η)/(4π²t))^{d_s/2} (Theorem 5.12 (iii)); the two differ only by 4π² in t.

*Reading.* No per-pair evidence D appears: after the withdrawal of Conjecture 5.7 (b)–(c) the law
is a statement about a heat-kernel-type kernel (a), the pooling t ↦ t/m (Theorem 5.8) and the
relative-depth section (Theorem 5.12). The D-form v_{d_s}(mD/t)^{d_s/2} of v1–v7 is **not** a
specialization: the equiangular model has no geometric kernel and a geometric kernel has no
common D (v7.5). The numbers below are kept as the v1 arithmetic check only (t = 1, with mD as a
label).

*Check (numeric).* d_s fitted from the lattice count: 0.9951 / 1.9965 / 2.9996 (d_s = 1, 2, 3)
(§4.7, `RESULTS.txt` P5). Lattice count sup_R |N(R) − v_{d_s} R^{d_s}|/R^{d_s−1} = 0.95 (d_s = 2),
0.69 (d_s = 3) over R ∈ {4, …, 39} (P11). The v1 table is reproduced (t = 1): N_cells = 9, 21, 45 for
d_s = 2 at mD = 2.46, 5.54, 15.39 against v_{d_s}(mD)^{d_s/2} = 7.74, 17.41, 48.35.

| d_s | mD = 2.46 (m = 4) | mD = 5.54 (m = 9) | mD = 15.39 (m = 25) | v_{d_s} (mD)^{d_s/2} at mD = 15.39 |
|---|---|---|---|---|
| 1 | 3 | 5 | 7 | 7.85 |
| 2 | 9 | 21 | 45 | 48.35 |
| 3 | 19 | 57 | 251 | 252.91 |

(counts with t = 1; ratios to the volume formula 0.89–1.21).

### 5.6 What remains conjectural (and the falsifiable part)

**Conjecture 5.7 (residual; [conjecture]).** For a physically realised environment: (a) the shared
kernel on the set of forms is of flat-torus heat-kernel type (some d_s, t). Clauses (b) and (c)
are withdrawn: (c) — the eigenvalue cutoff is at the same scale ε = e^{−mD} — fails by
Theorem 5.12 (value section: apparent dimension 2d), and (b) — a common per-pair evidence
D_{ss'} = D(½‖p_e) — is incompatible with (a) for L ≥ 3 (the note below: a geometric kernel has
D_{xy} ∝ distance²); (b) survives only in the equiangular model as the constant D of
Theorem 5.4. Status: (a) is postulated in Theorem 5.5 and realised by an interaction only in the
Gaussian/line model of the note below.

Update (v4–v5). §5.7 shows that for a Gaussian readout the pooled kernel stays Gaussian with time
t/m (Thm 5.8) — a consistency of the family, not a derivation of (a) — §5.8 shows that the two
natural counts of a resolution are dual (Thm 5.9), §5.9 gives the discord of M(d, m, c) with the
measurement on S (Lemma 5.10), and §5.10 (Thm 5.11) puts the cutoff and the scope change on one
footing: they are two coordinates of the single variable z = m ln(N^d/(ε Z_m)), d ln N = (d/2)
d ln z. Treating the cutoff as a section v(m) (§5.11, Thm 5.12) classes the readings by the
apparent dimension: the fixed relative depth (v = const) is the section with d_s^{app} = d and
reproduces Cor 5.6; the value cutoff ε = e^{−mD} of (c) has d_s^{app} = 2d; a fixed absolute
threshold drifts. So (c) is not retained. Still open: (a) as a derivation (see the note below: realised only in
the Gaussian/line model); (b) is withdrawn.

**A concrete interaction model (v7.5): (a) holds; the common-D clause fails.** Let the pointer be a
particle on L sites (x = 0,…,L−1) and let m bosonic fragments start in |0⟩; the controlled
displacement U = exp(Σ_x |x⟩⟨x| ⊗ Σ_k (α_x a_k† − α_x* a_k)) with α_x = κ x prepares
|x⟩|0⟩^{⊗m} ↦ |x⟩|α_x⟩^{⊗m}. Then (i) ⟨α_x|α_y⟩ = exp(−κ²(x−y)²/2), so the pooled shared kernel is
K_m(x,y) = exp(−mκ²(x−y)²/2) = G_{t/m}(x,y) with t = 1/(2κ²): a Gaussian (heat-kernel-type) shared
kernel is *produced by an interaction* in this model, and Theorem 5.8's t ↦ t/m holds by
construction. This is the line version (α_x = κx, open chain), not a flat torus, so (a) is
realised here only in the Gaussian/line sense; (ii) the per-pair evidence
D_{xy} = −ln⟨α_x|α_y⟩ = κ²(x−y)²/2 is not common (κ = 0.4: 0.08, 0.32, 0.72 for |x−y| = 1, 2, 3).
So (b) fails as soon as the kernel is geometric (L ≥ 3): a heat-kernel-type kernel has
D_{xy} ∝ (x−y)² by construction, and "common D" is *incompatible* with (a). (b) holds only in
the equiangular model, where D is the constant −ln c (Theorem 5.4). What remains of (b) is the
notation D_{xy} := −ln K(x,y), a definition and not a hypothesis. Neither Theorem 5.11 nor 5.12
uses a common D. Check: P15 (13 [OK]).
Still missing, and unchanged from v1: (i) no derivation of the variational form
Π* = argmax_Π [Σ_k I(S:f_k(Π)) − λ|Π|]; (ii) the factorisation is an input (§4.5 covers one
interaction only).

**Falsifiability.** Corollary 5.6 predicts, in a model that satisfies (a) with the cutoff taken as
the relative-depth section (§5.11) and with both the shared kernel and the redundancy measurable
independently,
N_cells = v_{d_s} (m ln(1/η)/t)^{d_s/2} (1 + O((m ln(1/η)/t)^{−1/2})): exponentially many modes
above the noise floor, or saturation of N_cells for large m, would refute it.

### 5.7 The Gaussian family: pooling acts as time rescaling

Let the forms be points of the unit torus and let the single-fragment pointer states be Gaussian,
ψ_x(u) ∝ e^{−(u−x)²/(2t)}, so that |⟨ψ_x|ψ_y⟩| = G_t(x,y) := e^{−|x−y|²/(4t)}. This kernel is
**postulated at m = 1**; the theorem below says the family is closed under pooling (nothing is
derived about how the Gaussian arises).

**Theorem 5.8 ([proved here]).** (i) For all m ≥ 1 and x, y ∈ ℝ^d, (G_t(x,y))^m = G_{t/m}(x,y):
pooling m identical Gaussian fragments is the same Gaussian kernel with the time rescaled
t ↦ t/m. In the periodised Fourier picture the kernel has coefficients
(4πt)^{d/2} e^{−4π²t|k|²}; pooling multiplies kernel values, i.e. convolves coefficients, and
the result is the coefficient family of G_{t/m}, (4π(t/m))^{d/2} e^{−4π²(t/m)|k|²} (Gaussians add
variances).

(ii) Band-limited torus: N^d modes n ∈ {−N/2,…,N/2−1}^d,
G_{jl} = Z^{−1} Σ_n e^{−t(2πn)²} e^{2πi n·(j−l)/N},  Z = Σ_n e^{−t(2πn)²}
(diagonal 1; eigenvalues (N^d/Z)e^{−t(2πn)²}). The eigenvalues of the entrywise power G^{∘m} are

  λ^{(m)}_k = N^{−d(m−1)} Σ_{n_1+…+n_m ≡ k (mod N)} Π_i (N^d/Z) e^{−t(2πn_i)²}
            ≃ (N^d/Z_m) e^{−(t/m)(2πk)²},   Z_m := Σ_n e^{−(t/m)(2πn)²},

where ≃ means equality up to the Poisson-summation aliasing of the discrete Gaussian and the band
truncation |n| ≤ N/2.

*Proof.* (i) is the exponent identity e^{−m|r|²/(4t)} = e^{−|r|²/(4t/m)}. (ii) The DFT of an
entrywise product is a (circular) convolution, with factor N^{−d(m−1)}; discrete Gaussians
e^{−a|n|²} (a = 4π²t) are closed under convolution up to Poisson aliasing:
Σ_{Σn_i = k} e^{−aΣ|n_i|²} = e^{−(a/m)|k|²}·(θ-sum), the θ-sum being a factor that depends on k
only through the aliasing terms. ∎

*Check (numeric, `RESULTS.txt` P12).* (i) to 5.6e−17, 1.1e−16, 2.2e−16 for m = 2, 3, 5 (random
points and t). (ii) N = 128, t = 0.004: the eigenvalues of G^{∘m} match (N/Z_m)e^{−(t/m)(2πn)²}
with relative deviation 3.7e−16 (m = 1), 7.4e−16 (m = 4), 1.7e−15 (m = 9); a direct check of the
convolution gives 1.1e−13 at m = 2 (consistent with the aliasing estimate 2e^{−1/(8t)} ≈ 5e−14)
and ≤ 5e−16 for m = 3, 4, 9. Mode counts at ε = 1e−4: 17, 35, 51 (exactly
#{n : (N/Z_m)e^{−(t/m)(2πn)²} ≥ ε}); 2-D (N = 32): 261, 899, 1024 against the infinite-lattice
formula 261, 895, 1024 — the 4-mode difference at m = 4 is the band cutoff |n| ≤ 16, and 1024 is
the saturation of all 32² modes.

*What this does not show (and a sharpened obstruction).* Geometry is postulated at m = 1; pooling
only rescales t, so hypothesis (a) of Conjecture 5.7 is **not** derived. Worse, in this model the
fragment count enters twice: through t ↦ t/m and — if one imposes the identification (c),
ε = e^{−mD} — through ln(1/ε) = mD. The mode count is
  N(ε) = v_d (m ln(1/ε)/(4π²t))^{d/2} + O(…),
which at ln(1/ε) = mD becomes v_d (m²D/(4π²t))^{d/2} ∝ m^{d}, whereas Corollary 5.6 (restated in
η, §5.5) gives v_{d_s}(m ln(1/η)/t)^{d_s/2} ∝ m^{d_s/2}.

**What §5.10–5.11 add (and what they do not).** Theorem 5.11 puts (m, ε) into one variable
z = m(u + a_m): the surviving mode set depends on (m, ε) only through z, with a transport law and
a Weyl law N = v_d(z/(4π²t))^{d/2}. Written with the relative depth v := u + a_m (threshold in
units of λ_max^{(m)}), the count is N = v_d(m v/(4π²t))^{d/2}, so the apparent dimension is
d_s^{app} = d(1 + d ln v/d ln m) (Thm 5.12): the fixed relative depth v = const gives exactly
d_s^{app} = d, which is the form of Corollary 5.6 (d_s = d, up to (4π²)^{−d/2}); the value rule
ε = e^{−mD} of (c) is the section v = mD + a_m with d_s^{app} → 2d; a fixed absolute threshold
(u = D) is the drifting section d(1 − (d/2)/(D + a_m)). So (c) is not retained, and the frame of
Corollary 5.6 is the relative-depth section.

### 5.8 Two countings of a resolution, and a duality

A resolution can be counted in Fourier (modes with λ_n ≥ ε, the count of §5.5) or in position
(ε-separated cells: maximal sets with pairwise G_t ≤ ε). They move in opposite directions.

**Theorem 5.9 ([proved here], leading order).** Let r_ε := 2√(t ln(1/ε)) and assume the domain
r_ε ≤ 1 (i.e. ln(1/ε) ≤ 1/(4t)) and ln(1/ε) ≫ 1.
(i) n_mode(ε) := #{n ∈ ℤ^d : e^{−4π²t|n|²} ≥ ε} = v_d (ln(1/ε)/(4π²t))^{d/2} (1+o(1)).
(ii) n_pack(ε) := max{#S : x, x' ∈ S, x ≠ x' ⇒ G_t(x,x') ≤ ε} satisfies
  (2/r_ε)^d / (2^d v_d) ≤ n_pack(ε) ≤ (2/r_ε)^d / v_d.
(iii) Consequently
  (4πt)^{−d} ≤ n_mode(ε) · n_pack(ε) ≤ (2πt)^{−d}
(d = 1, t = 0.004: the window is [19.9, 39.8]), independent of ε.

*Proof.* G_t(x,x') ≤ ε ⟺ |x−x'| ≥ r_ε. Balls of radius r_ε/2 around the points of an
ε-separated set are disjoint in the unit torus (r_ε ≤ 1) → n_pack ≤ 1/(v_d (r_ε/2)^d); a greedy
packing covers the torus by balls of radius r_ε → n_pack ≥ 1/(v_d r_ε^d). n_mode is Theorem 5.5.
Inserting (i), (ii) and using (2/r_ε)^d = (t ln(1/ε))^{−d/2} gives (iii). ∎

*Check (numeric, P12).* t = 0.004, d = 1: ε = 1e−2 … 1e−8 gives mode 11, 13, 15, 19, 21 and
packing 3, 3, 2, 2, 1; products 33, 39, 30, 38, 21 inside [19.9, 39.8]. *Reading:* resolution is
a seesaw — the product of the two natural counts is fixed by t alone — so CSP must say which count
it means (v1–v3 used the mode count only), and any statement about "the number of cells of the
shared world" has to be restated in the chosen count.

### 5.9 A discord quantity (with the direction of measurement made explicit)

**Lemma 5.10 ([proved here]; discord with the measurement on S).** In M(d, m, c), let
D(F_ℓ | S) := I(S:F_ℓ) − max_{measurements on S} J be the discord whose measurement is on the
system side, where J = H(F_ℓ) − Σ_s p_s H(F_ℓ | s). Then
  D(F_ℓ | S) = H_d(c^m) − H_d(c^{m−ℓ})   (0 ≤ ℓ ≤ m).

*Proof.* Measuring S in the pointer basis gives p_s = 1/d and conditional states |φ_s^{⊗ℓ}⟩ of F_ℓ,
which are pure; hence J = H(F_ℓ), which is the maximum of J over measurements on S (J ≤ H(F_ℓ)
always). Thus D = I − H(F_ℓ) = H(S) − H(SF_ℓ) = H_d(c^m) − H_d(c^{m−ℓ}). ∎

*Check (numeric, P12).* Numeric I − H(F_ℓ) equals the formula to 1e−12 for d = 2 (m = 9) and
d = 3 (m = 4, m = 3); values for d = 2, m = 9, ℓ = 1…8: 2.7e−5, 1.2e−4, 4.4e−4, 1.5e−3, 5.2e−3,
1.8e−2, 6.2e−2, 0.222.

*Warning about the direction.* D(S|F_ℓ) — the discord with the measurement on F_ℓ — is a
different quantity. At d = 2, m = 9, ℓ = 1 a grid search over projective measurements on F_1
reaches J = 0.6003, whereas the pointer measurement on S reaches H(F_1) = 0.77775; hence
D(S|F_1) ≤ 0.1775 (the search only lowers the bound, so this is an upper bound). We have no
matching lower bound for D(S|F_1) (that would require an upper bound on J over all POVMs on F_1),
so we do not claim that it exceeds D(F_1|S) = 2.7e−5; the two definitions coincide only if some
measurement on F_1 saturates J = H(F_1). The candidate reading "空 = discord" therefore has to
specify the direction of measurement; we leave that open.

### 5.10 The resolution 1-form: cutoff and scope change as coordinates of one variable

Set-up: the Gaussian band-limited model of §5.7, in its ideal eigenvalue formula
λ^{(m)}_n = (N^d/Z_m) e^{−(t/m)|2πn|²} (itself ≃ up to Poisson aliasing and the band cutoff,
Thm 5.8(ii)); S_m is pooling (t ↦ t/m) and C_ε the external cutoff (keep modes with λ ≥ ε). Write

  u := ln(1/ε),  a_m := ln(N^d/Z_m) = a_1 − (d/2) ln m + O(1),  z := m (u + a_m).

**Theorem 5.11 ([proved here]; resolution 1-form, in the ideal eigenvalue formula).**
(i) *One variable.* The surviving mode set of the pooled kernel truncated at ε is
{n : λ^{(m)}_n ≥ ε} = {n : t|2πn|² ≤ z}. Hence the surviving mode set — and every count built on
it — depends on (m, ε) only through z.
(ii) *Transport law.* With z0 = ln(N^d/(ε_1 Z_1)), the prescription
ε(m) = (N^d/Z_m) e^{−z0/m} keeps the surviving mode set fixed for every m. (ε ↦ ε^{1/m} alone
omits the normalisation N^d/Z_m and does not transport: the counts drift.) The transport fixes
the *mode set*, not the eigenvalue values: those change both through the exponent t ↦ t/m and
through the normalisation N^d/Z_m.
(iii) *Cell count and derivative.* N(ε, m) = #{n : |n|² ≤ z/(4π²t)} = v_d (z/(4π²t))^{d/2}(1+o(1))
as z → ∞ (while z stays below the band saturation); at fixed u,
∂lnN/∂lnm = (d/2)(1 − (d/2)/(u + a_m)) → d/2 for u + a_m ≫ d/2; at fixed m,
∂lnN/∂lnu = (d/2)·u/(u + a_m) → d/2 for u ≫ |a_m|; along z = const both vanish.
(iv) *Frame dictionary.* The m-scaling depends on which cutoff prescription is chosen; writing
v := u + a_m (the threshold in units of λ_max^{(m)}, the "relative depth", §5.11) makes the
classification one-parameter:

| prescription | v | z | N (leading order) |
|---|---|---|---|
| fixed relative depth v = D (ε = η λ_max^{(m)}) | D | mD | ∝ m^{d/2} — the frame of Cor 5.6 (d_s = d, up to (4π²)^{−d/2}) |
| fixed absolute threshold u = D | D + a_m | m(D + a_m) | (m(D + a_m))^{d/2}; local exponent (d/2)(1 − (d/2)/(D + a_m)) — drifts |
| pooled-overlap value ε = e^{−mD} (= c^m, Thm 5.4) — identification (c) | mD + a_m | m(mD + a_m) | ∝ m^d asymptotically (mD ≫ \|a_m\|) |
| transported along z (z = z0) | z0/m | z0 | constant (same mode set) |

So the 1-form does **not** pick a prescription: it exhibits the v4 mismatch as a genuine fork,
not an algebraic error. Identification (c) as stated in Conjecture 5.7 — a *spectral* cutoff at
the *value* e^{−mD} — is the value row and gives ∝ m^d, which disagrees with Corollary 5.6's
m^{d_s/2} (the relative-depth row). In the Gaussian model (c) and Cor 5.6 therefore cannot both
hold; §5.11 turns the table into a one-parameter classification by the apparent dimension
(d_s^{app} = d(1 + d ln v/d ln m); the relative-depth row is the one with d_s^{app} ≡ d, the
value row has d_s^{app} → 2d, the absolute row drifts) and (c) is not retained.

*Check (numeric, P13: 19 [OK], ideal eigenvalue formula, t = 0.004, N = 128, d = 1).* (i) 12/12 pairs
(m = 1, 2, 4, 9 × ε = 1e−2, 1e−4, 1e−6): the surviving sets equal {n : t(2πn)² ≤ z} exactly.
(ii) the exact transport keeps N = 11 for m = 1…49 (D = 1 and 2), while the naive ε ↦ ε^{1/m}
drifts 11 → 43. (iii) Weyl: |N/v_1(z/(4π²t))^{1/2} − 1| ≤ 5.6e−2 on the 12 points; the fixed-u
exponent fitted over m = 1…25 at ε = 1e−4 is 0.488, while the derivative formula
(1/2)(1 − 0.5/(u + a_m)) gives 0.480 at u + a_m = 12.6 (m = 1) — consistent within the fit spread;
the value-frame local exponent is 0.779 at m ≤ 25 (asymptote d = 1).

*Reading.* Cutoff and scope change are the two coordinate axes of the single variable z; the
derivative of the description along either axis is ∂_{ln z} with eigenvalue d/2 (half the
dimension of the form space), and the connection is flat up to the coordinate shift a_m = −(d/2) ln m + O(1). What
the 1-form does not do is decide *which* cutoff the shared world has — that is the fork of (iv).

### 5.11 Treating the cutoff as a variable: sections, apparent dimension, and the forced rule

If the cutoff is not a constant but a rule ε(m) — in the dimensionless variable a *section*
v: m ↦ v(m), where v(m) := ln(λ_max^{(m)}/ε(m)) = u(m) + a_m is the threshold measured in units of
the top eigenvalue λ_max^{(m)} = N^d/Z_m — the 1-form of Theorem 5.11 says everything:

  z(m) = m v(m),   N(m) = v_d (m v(m)/(4π²t))^{d/2} (1 + o(1)).

Define the **apparent resolution dimension** d_s^{app}(m) := 2 d ln N / d ln m.

**Theorem 5.12 ([proved here]).**
(i) For any section v(m), d_s^{app}(m) = d (1 + d ln v / d ln m); for a power law v ∝ m^α,
d_s^{app} = d (1 + α).
(ii) *[Forcing]* d_s^{app} is a constant d_s for all m iff v(m) ∝ m^{(d_s − d)/d}. In particular
d_s^{app} = d (the actual dimension of the form space) ⇔ v = const ⇔ the threshold is a fixed
*relative* depth of the spectrum, ε = η λ_max^{(m)}.
(iii) In the forced section N = v_d (m ln(1/η)/(4π²t))^{d/2} — the functional form of Corollary
5.6 with d_s = d, up to the constant (4π²)^{−d/2}. No identification with D is made (the
common-D clause is withdrawn, v7.5).
(iv) The other prescriptions are other sections: transported v ∝ 1/m → d_s^{app} = 0; value rule
v = mD + a_m → d_s^{app} = d + d(mD − d/2)/v → 2d asymptotically; absolute fixed threshold
v = D + a_m → d_s^{app} = d (1 − (d/2)/v), not constant.

*Domain.* All of (i)–(iv) are in the ideal eigenvalue formula of Thm 5.8(ii) and in the Weyl
window v(m) > 0, 4π²t ≪ m v(m) ≪ π²t N² (no band saturation); with finite N the "for all m"
statements are meant inside this window. The forced section of (ii) is a one-parameter family,
ε = η λ_max^{(m)} with η ∈ (0,1) (no identification with D is made).

*Consequence.* The fixed absolute threshold was never a mathematical necessity: it is one
section, and its apparent dimension drifts. The unique section whose apparent dimension is a
scope-independent d is the fixed *relative* depth — the threshold must be measured in units of
λ_max^{(m)} = N^d/Z_m ∝ m^{−d/2}, which is exactly what an absolute threshold fails to do. The
value rule (c) is the section whose apparent dimension is 2d.

*Check (numeric, P14: 10 [OK]; t = 0.004, N = 128, d = 1 unless stated; slope of ln N vs ln m
over m = 1, 2, 4, 9).* Power-law scan: v = 3 → 0.490 and v = 10 → 0.511 (α = 0, predicted 0.5);
v = 2m → 1.008 (α = 1, predicted 1); v = 2√m → 0.774 (0.75); v = 2/√m → 0.281 (0.25); v = 10/m →
0.000 (0); absolute v = 1 + a_m → 0.402 (formula ≈ 0.43); value v = 0.5m + a_m → 0.651 (asymptote
1). d = 2, relative sections v = 1, 3 → 0.986, 0.997 (d/2 = 1).

*Reading.* With the cutoff as a variable, the "fork" becomes a one-parameter family of sections
indexed by the weight w = d ln v / d ln m; the invariants are z and the map w ↦ d_s^{app} = d(1+w).
Demanding that the shared world's apparent dimension be scope-independent and equal to the actual
dimension fixes w = 0, i.e. the relative threshold — the only section that refers to no absolute
threshold scale.

### 5.12 What the frame does not cover: "the unconfirmable"

Objection: if the "empty" part of a state is unmeasurable, the frame speaks about what it cannot
check, and the discussion is unfinished. Three statements, all inside the frame.

(i) *Unshareable is not unmeasurable.* Layer 0 identifies a state with its statistics on an
informationally complete POVM; nothing in a state is unmeasurable in principle. What layer 1
calls empty is a gauge orbit *relative to fragments*: it has no redundancy, not no observability.
It is accessible to a joint measurement on system + environment (Proposition 4.3), not to one
fragment; and the discord of Lemma 5.10 is an information-theoretic quantity with a specified
measurement side, not a measured observable. So the frame posits no unobservable entity.

(ii) *On the geometry's side the gauge orbit is outside the domain of the shared kernel.* It
contributes nothing to K, hence nothing to N(ε), to d_s or to the cell count. Calling it a
"fibre of zero size" is a picture, not a claim: the frame defines no metric on it.

(iii) *The frame's own boundary is the two degenerate ends of the 1-form.* Every geometric
quantity of §5.10–5.11 is a function of z = m ln(N^d/(ε Z_m)) inside the ideal eigenvalue formula
and with 0 < ε < λ_max^{(m)} = N^d/Z_m (v > 0). As z → 0 (m → 0 with Z_m → 1, or η → 1) one gets N = 1: one cell, no
geometry. As z → ∞ (ε → 0, or m → ∞) one gets saturation, N = N^d: every mode resolved, again no
coarse geometry. Both ends lie outside the Weyl window. So a shared world exists only for
0 < η < 1 and 0 < m < ∞ — only relative to a cut. (Check: P16, 2 [OK]: N = 1 at z = 0, N = N^d at
saturation.)

*Consequence.* The frame does not answer "what the unconfirmable is"; it locates where its own
quantities degenerate. It claims neither that spacetime emerges from the unconfirmable nor that
the unconfirmable is nothing: "empty" names the exclusion from the shared kernel (ii), while the
absence of a carrier behind the statistics is (i). A statement about what a world without any
external cut *is* would need a quantity not defined relative to m, ε and the factorisation; the
frame has none (limitation 10).

## 6. Related work and what is not new

| reference | content | relation to this note |
|---|---|---|
| Strasberg, arXiv:2610.09845 (2026) | unifies decoherent histories and QD through "redundant records of the past" | used as the basis for the arrow (the record arrow is theirs) |
| Maity, Onggadinata, Koh, arXiv:2608.03944 (2026) | exact QEC–QD trade-off (no-go) | limits how much redundancy is available; CSP takes R as given |
| LeMaitre, Perche, arXiv:2611.03596 (2026) | the planner of a model-based RL agent develops the null structure of Minkowski spacetime after training on quantum-information tasks | an agent's predictive model is the mechanism; CSP does not use an agent |
| Butterfield, Vanzella, arXiv:2610.17225 (2026) | quantum reference frames via tetrads | a relational re-description of frames; our layer-1 quotient is a similar bookkeeping move, not the same result |
| Zurek 2009; Ollivier–Poulin–Riedel 2004 | quantum Darwinism | the source of the redundancy plateau of §4.3 |
| Barnum et al. 1996 | no-broadcasting | basis of "shareable = commuting" |
| Renes–Blume-Kohout–Scott–Caves 2004 | SIC-POVMs | basis of Lemma 1.1 |
| quant-ph/0310041 | non-orthogonal perfectly repeatable measurements exist in infinite dimension (a different notion of repeatability) | outside our Lüders scope (Definition O) |
| Korbicz, *Quantum* 5, 571 (2021) (arXiv:2007.04276) | review of objectivity: QD, spectrum broadcast structures (SBS), strong QD | the states of §5.1 are SBS states; their redundancy definitions are the ones used here |
| Chisholm, Innocenti, Palma, *Quantum* 7, 1074 (2023) (arXiv:2211.09150) | "The meaning of redundancy and consensus in quantum objectivity" | definitions of redundancy/consensus; our pooling I(S:F_ℓ) follows them |
| Le, Olaya-Castro, *PRL* 122, 010403 (2019) (arXiv:1803.08936) | strong quantum Darwinism + strong independence ⟺ SBS | characterises the class of states used in §5.1 (spectrum-broadcast form, equiangular conditional states) |
| Blume-Kohout, Zurek, *PRL* 101, 240405 (2008) (arXiv:0704.3615) | QD in quantum Brownian motion: the vacuum as a witness | the closest existing continuous-variable (Gaussian) case; our controlled-displacement model of §5.6 is a L-site pointer variant of it |
| Zhu, Salice, Touil et al., arXiv:2504.00781 (2025) | observation of QD with superconducting circuits | an experimental platform for the plateau measurements of P1/P3 in `tests-ja.md` |
| Ryan, Paternostro, Campbell, arXiv:2011.13385 | QD in a structured spin environment | a candidate model for measuring the kernel type (a) numerically |
| Don, Tran, Ho, arXiv:2610.07568 (2026) | QD through apparatus-mediated environmental recording | apparatus-record redundancy; not used here |
| Benedetti, Henson, arXiv:0911.0401; Calcagni, Eichhorn, Saueressig, arXiv:1304.7247 | spectral geometry / spectral dimension as a probe of quantum spacetime | origin of the spectral-dimension reading of §4.7 and Theorem 5.5 |

Not new: Lemma 1.1, Proposition 4.4 (Chernoff), §4.7 (Weyl's law), the QD
plateau of §4.3 as phenomenon. The frame's organisation, the observer derivation of §4.1, the
accessibility formula of Proposition 4.3, Theorems 5.2–5.5 (the closed-form redundancy curve and
the conditional resolution law), the main body Theorems 5.8–5.12 (pooling = time rescaling,
duality, the resolution 1-form, the section classification), and the Lean development are
offered as the contribution.

## 7. Formal verification (Lean 4, no Mathlib)

Directory `lean/`, project `kushiki` (Lean 4.37.1, single import `Init.Data.Rat`). Build:
`lake build` → "Build completed successfully". Axioms: `#print axioms` for all 15 theorems lists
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
| `k2_eig_plus` | 2-form overlap kernel `[[1,a],[a,1]]`: `K·(1,1) = (1+a)(1,1)` | 5.4 |
| `k2_eig_minus` | `K·(1,−1) = (1−a)(1,−1)` | 5.4 |
| `k2_hpow` | entrywise (Hadamard) power: `hpow (k2 a) m = k2 (a^m)` — pooling multiplies the overlap | 5.4 (used in 5.8) |

Scope notes: the development works over `Int` (2 × 2 matrices) and `isoX` is instantiated only at
`t = 0` and `t = 1`; the general-t identity `Σ_x tr(ρ M_x²) = (1 + t²)/2 · tr ρ` for `M_s = (I ± tX)/2`
is checked numerically at t = ½ in the script (one [OK]), not in Lean. The entropy statements
(Theorem 5.2), the threshold law (Theorem 5.3), the Gaussian identity (Theorem 5.8), the
duality (Theorem 5.9), the discord (Lemma 5.10), the resolution 1-form (Theorem 5.11) and the
section classification (Theorem 5.12) are not formalised: logarithms, real exponentials and entropies are not in the core library. The axiom report lists all 15 theorems (`LEAN_AXIOMS.txt`).

**Not formalised** (and why): the no-broadcasting theorem and the Choi-type theorem (Fact 4.1 in
general) need operator/spectral theory beyond what the core library provides; the entropy plateau
and everything numeric is checked by the Python script instead; the operator-algebra language of
layer 1 is not formalised at all.

## 8. Numerical verification summary

`python3 verify_shared_form.py` (numpy only) → exit 0, **122 [OK] / 0 [FAIL]** (log in
`RESULTS.txt`). Groups: P1 (3 checks), P2 (2), P3 (6), P4 (3), P5 (6), P6 (1), P7 (4), P8 (2),
P9 (1), P10 (1), P11 (17: closed form (3), D identity (3), pooled overlap (1), deficit expansion
(6), threshold law on a 72-point grid (1), ceiling-rule counterexample (1), lattice-count error
bound (2)), P12 (32: Gaussian pooling (3), torus spectrum and mode counts (7), 2-D counts (3), discrete
Gaussian convolution (4), duality (1), discord (13), discord-direction (1)), P13 (19: 1-form reduction
(12), Weyl law in z (1), resolution derivative (1), exact transport and naive drift (4), value-frame
exponent (1)), P14 (10: power-law sections (6), absolute section (1), value section (1), d = 2 relative
sections (2)), P15 (13: coherent-fragment model, kernel = G_{t/m} and per-pair D not common), P16 (2: the two
degenerate ends of z — N = 1 at z = 0 and saturation at N^d).

## 9. Limitations (stated plainly)

1. Every "emergent" statement is a **model computation**; no theorem about generic interactions is
   proved.
2. Theorem 5.2 (closed form) and Theorem 5.4 (entrywise noise floor) are proved in the symmetric
   equiangular model only; Theorem 5.8 shows that the Gaussian family is closed under pooling
   (time t/m) but the geometry is postulated at m = 1. Theorem 5.11 (ideal eigenvalue formula)
   shows that identification (c) and Corollary 5.6 give different m-scalings (m^d against
   m^{d/2}): the Gaussian model does not support both, and (c) is not retained. Theorem 5.12 classifies
   cutoff rules as sections of the resolution 1-form: the fixed relative depth is the section
   with a scope-independent apparent dimension equal to d (value rule: 2d; absolute threshold:
   drifting). What remains open
   is a derivation of a geometric kernel from a generic interaction ((a)); the common-D clause is withdrawn and no identification with D is made. The factorisation
   is still an input.
3. The variational form Π* of CSP is not tested; λ is not calibrated.
4. The factorisation ℋ_S ⊗ ℋ_{E_1} ⊗ … is still an input; §4.5 is a single instance.
5. The arrow is limited to CP-divisible semigroups; in general coherences need not decay
   monotonically.
6. Definition O is restricted to the Lüders instrument. With general instruments the notion of
   repeatability differs (non-orthogonal repeatable measurements exist in infinite dimension,
   quant-ph/0310041); that case is not treated here.
7. The Chernoff exponent is D(½‖p_e) = −ln c; for even m a tie counts as failure. (A first draft
   used the weaker D(p_e‖½) = 0.4162 and mislabelled a 2–2 tie as agreement; corrected in v2.)
8. The frame is a *frame*, not a derivation of quantum theory: state, algebra, factorisation and
   dynamics are inputs.
9. Theological/Buddhist vocabulary ("form", "emptiness") is bookkeeping. No claim is made that the
   Heart Sūtra states this formal content; the correspondence is a reading, offered as such.
10. Nothing is said about what the unconfirmable "is": the frame only locates where its own
    quantities (z, N(ε), d_s) degenerate — m → 0 (or η → 1) and ε → 0 (or m → ∞) (§5.12). A quantity that does not
    refer to m, ε and the factorisation is not available here.

## 10. Open problems

1. Derive the factorisation (and thus the pointer algebra) from (𝓐, ρ, H) alone.
2. Prove or refute Conjecture 5.7 (a) in a model where the shared kernel and the redundancy are
   measurable independently (e.g. a spin lattice
   with a dephasing environment, shared kernel from the two-point correlations); extend Theorem
   5.2 to non-equiangular overlaps and mixed fragments (the mixed-fragment case needs fidelity
   multiplicativity plus an entropy statement).
3. Derive, in a general (non-Gaussian) model, the transport law of Theorem 5.11(ii) from the
   geometry of the fragments' posteriors (in the Gaussian model identification (c) as stated is
   not retained, §5.10 (iv)).
4. Turn the variational form of CSP into a theorem for a family of coarse-grainings.
5. Extend the Lean development: operator theory (finite-dimensional Hilbert space), the general
   repeatability theorem, and the entropy statements.
6. Choose which of the two conjugate counts CSP should call "number of cells" — the mode count
   (grows as ε → 0) or the ε-packing count (shrinks as ε → 0); Theorem 5.9 shows their product is
   fixed by t, and Theorem 5.11 shows the cutoff and the scope change sit in one variable z.
7. Generalise the controlled-displacement example of §5.6 (which realises a Gaussian kernel on a
   line) to a flat-torus kernel of dimension d_s, and check whether its z-coordinate can be
   compared with the relative-depth argument m ln(1/η) (open; no identification with D is made).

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
- Fact 4.1 (repeatable Lüders readout ⇒ projective) is proved in the text; we do not attribute it
  to a specific paper.
- Korbicz, J. K. Roads to objectivity: quantum Darwinism, spectrum broadcast structures, and
  strong quantum Darwinism — a review. *Quantum* 5, 571 (2021); arXiv:2007.04276.
- Chisholm, D. A., Innocenti, L., Palma, G. M. The meaning of redundancy and consensus in quantum
  objectivity. *Quantum* 7, 1074 (2023); arXiv:2211.09150.
- Le, T. P., Olaya-Castro, A. Strong quantum Darwinism and strong independence are equivalent to
  spectrum broadcast structure. *Phys. Rev. Lett.* 122, 010403 (2019); arXiv:1803.08936.
- Blume-Kohout, R., Zurek, W. H. Quantum Darwinism in quantum Brownian motion: the vacuum as a
  witness. *Phys. Rev. Lett.* 101, 240405 (2008); arXiv:0704.3615.
- Zhu, Z., Salice, K., Touil, A. et al. Observation of quantum Darwinism and the origin of
  classicality with superconducting circuits. arXiv:2504.00781 (2025).
- Ryan, E., Paternostro, M., Campbell, S. Quantum Darwinism in a structured spin environment.
  arXiv:2011.13385.
- Don, T. P. H., Tran, L. N., Ho, L. B. Quantum Darwinism through apparatus-mediated environmental
  recording. arXiv:2610.07568 (2026).
- Benedetti, D., Henson, J. Spectral geometry as a probe of quantum spacetime. arXiv:0911.0401.
- Calcagni, G., Eichhorn, A., Saueressig, F. Probing the quantum nature of spacetime by diffusion.
  arXiv:1304.7247.

## 11. Revision log (v1 → v8), including the QC that produced it

QC performed on v1 (before this revision): an LLM referee reading only the paper, the numerical
script/log and the Lean file (Agy/Gemini, ~350 s, verdict **B: revision required**), plus a
numerical QC service that scored the summary and six atomic claims (JEV; overall "sound" verdict
bad, atomic claims all leaning true: 0.63–0.92).

Changes made in v2, keyed to the referee's numbered items:

| referee point | what was wrong in v1 | v2 |
|---|---|---|
| (1) Chernoff exponent | used `D(p_e‖½) = 0.4162`, a valid but weak bound, and §5 built `mD` on it | exponent switched to the sharp `D(½‖p_e) = −ln c = 0.61563`; bound is now `c^m`, matching Prop. 4.3 exactly; `mD` values in §5 redone (2.46, 5.54, 15.39 for m = 4, 9, 25) |
| (2) even-m ties | `m = 4` counted a 2–2 tie as success, inflating the 4|5 agreement to 0.9937 | tie counted as failure: P(fail) = 3.383e−2 at m = 4 (tie 3.196e−2, wrong 1.874e−3), 4|5 agreement 0.9619; script now prints P(wrong), P(tie), P(fail) separately |
| (3) instrument assumption | "repeatable POVM ⇒ projective" was stated without specifying the instrument | Definition O restricted to the Lüders instrument; Fact 4.1 now proved in three lines (`Σ(M_x − M_x²) = 0`, each term ≥ 0); general instruments declared out of scope |
| (4) Lemma 1.1 coefficient | wrote `ρ = d(d+1)Σp_xΠ_x − I` | corrected to `ρ = (d+1)Σp_xΠ_x − I` (the code always used 3 for d = 2) |
| (5) Prop. 4.3 overclaim | "exponentially small in every proper fragment" | qualified: needs `m − ℓ ≫ 1`; at `ℓ = m − 1` the value is `c = 0.54`; a single fragment sees `c^{m−1} = 7.26e−3` |
| (6) §5 scaling | dropped the diffusion-time unit `t`, wrote equality with mixed `d`, `d_s` | `N_cells ≍ C (mD/t)^{d_s/2}`; table with `mD` from the corrected `D`; ratios 0.89–1.21; status fixed to "counting only" |
| (7) text and Lean scope | "bijection" for ρ ↦ p; §4.5 title claimed the factorisation; loose attributions; Lean described as covering the general statements | "injective, image the Bloch ball"; §4.5 renamed; LeMaitre–Perche and Butterfield–Vanzella rows reworded; `Int`/t = 0,1 scope and 12 theorems stated; the always-true assertion in the script replaced by a real one |

Known remaining issues after v2: the items of §9 — in particular the cutoff identification
`ε = e^{−mD}` (Conjecture 5.1) and the factorisation as an input are untouched.

### Second QC pass (v2 → v2.1)

A second referee pass over the same files (same setup, ~180 s) returned **B (still revision
required)** with four leftovers, all corrected here:

| leftover | fix |
|---|---|
| abstract still used `D(p_e‖½)` and said "projective in finite dimension (*known*)" | abstract now uses `D(½‖p_e) = −ln c`, `N_cells ≍ C (mD/t)^{d_s/2}`, and marks Fact 4.1 *proved here* (Lüders) |
| `c^{m−1}` quoted as 8.4e−3 | corrected to `c⁸ = 7.26e−3` (§4.3, §11) |
| general-t identity in the §7 scope note | corrected from `(1+3t²)/2·tr ρ` to `(1+t²)/2·tr ρ`; now checked in the script at t = ½ (29th `[OK]`) |
| §3 table said "bijective"; status line said v1 | "injective (image the Bloch ball)"; status v2 |

Numbers after this pass: 29 numerical checks, all `[OK]`.

### Third pass (v2.1 → confirmed)

A short confirmation pass over the same files returned **A (revision complete, nothing left)**:
all four leftovers above confirmed fixed, and the `[OK]` count in §8 matches `RESULTS.txt`
(29). The JEV numerical QC (a different, non-conversational judge) scored the v1 summary and the
v2 summary: v1 "sound = major error" 0.51, "novelty = overstated" 0.62, "ready" 0.92 (early);
v2 "sound = some leap" 0.41 (sound 0.23 / major error 0.36), "novelty = overstated" 0.53,
"ready" 0.88 (early); the six atomic claims scored 0.63–0.92 (true-leaning). JEV's residual
objections are the unproved cutoff of Conjecture 5.1 and the strength of the novelty wording.

### v3: the conjecture becomes theorems (v2.1 → v3)

After the QC passes of v2.1, the v1 conjecture (redundancy–resolution) was attacked directly.
New results (proved here, checked numerically, two of them in Lean):

| result | content | status |
|---|---|---|
| Theorem 5.2 | closed form I(S:F_ℓ) = H_d(c^m) + H_d(c^ℓ) − H_d(c^{m−ℓ}) in the symmetric equiangular model | proved; 3 numeric instances to 5e−14 |
| Theorem 5.3 | deficit expansion (quadratic + cubic) and threshold law ℓ* = ℓ_c + O(1), R_δ ≈ 2mD/ln[…] as δ → 0 | proved (asymptotic); 72/72 grid points with |ℓ*−ℓ_c| ≤ 1; ceiling rule has a counterexample |
| Theorem 5.4 | D(½‖p_e) = −ln c; entrywise form-overlap = c^m = e^{−mD}; kernel eigenvalues 1 ± c^m (v3.1: entrywise only — the eigenvalue-cutoff identification is Conjecture 5.7(c)) | proved; eigenvalues in Lean |
| Theorem 5.5, Cor 5.6 | N(ε) = v_{d_s}(ln(1/ε)/t)^{d_s/2} + O((ln(1/ε)/t)^{(d_s−1)/2}) (lattice count); N_cells = v_{d_s}(mD/t)^{d_s/2} + O(…) | proved (boundary-layer bound); numeric sup |N−v_{d_s}R^{d_s}|/R^{d_s−1} = 0.95 (d_s=2), 0.69 (d_s=3) |
| Conjecture 5.7 | a physically realised environment's kernel is of this type | still open |

Also: Lean 12 → 14 theorems; script 29 → 46 checks ([OK]); the residual weaknesses of §9 were
rewritten accordingly.

### QC of v3 (Agy pass → v3.1)

A referee pass over v3 (reading the paper, script, RESULTS and Lean file; ~260 s) returned **B**
with three findings, all incorporated:

| finding | fix |
|---|---|
| `d` of M(d, m, c) (number of forms) vs `d` of the torus (dimension) conflated; Thm 5.4 derives an *entrywise* overlap, not an eigenvalue cutoff | §5.4–5.6 rewritten: torus dimension renamed `d_s`, Thm 5.4 explicitly scoped to entrywise overlaps, Conjecture 5.7 restated with (a)–(c) and the bridge (c) declared unproved |
| Thm 5.3 remainder wrong: for d ≥ 3 the cubic term A₃ = (d−1)(d−2)/(6 ln 2) is present, so the remainder is O(v³), not O(v⁴); the ceiling rule ℓ* = ⌈ℓ_c⌉ fails | expansion given with A₂, A₃; theorem weakened to ℓ* = ℓ_c + O(1); counterexample d = 3, m = 100, δ = 0.075 (ℓ_c = 2.027, ℓ* = 2) recorded in RESULTS |
| script bug (stale `m = 3` printed as c^m for m = 9), stale theorem numbers, §5.5 cross-ref, one wrong number pair | fixed: c^9 = 0.003924 printed; labels 5.2/5.3/5.4; cross-refs; (3,6,3) numbers replaced by the recomputed 0.000559 / 0.000559; new checks for the cubic term and the counterexample |

### v4: Gaussian pooling, duality, discord (v3.1 → v4), with its QC

| result | content | status |
|---|---|---|
| Theorem 5.8 (Gaussian pooling) | (G_t(x,y))^m = G_{t/m}(x,y): pooling m identical Gaussian fragments rescales time t ↦ t/m; band-limited torus: eigenvalues of G^{∘m} ≃ (N^d/Z_m)e^{−(t/m)(2πn)²}; mode count v_d(m ln(1/ε)/(4π²t))^{d/2} | proved (i); (ii) up to Poisson aliasing and the band cutoff (measured 1.1e−13 at m = 2, ≤4.4e−16 for m ≥ 3); counts 17/35/51 and 261/899/1024 (899 vs 895 = band cutoff; 1024 = saturation) |
| Theorem 5.9 (resolution duality) | with r_ε = 2√(t ln(1/ε)) ≤ 1: n_pack ∈ [(2/r_ε)^d/(2^d v_d), (2/r_ε)^d/v_d] and (4πt)^{−d} ≤ n_mode·n_pack ≤ (2πt)^{−d} | proved (ball volume + greedy); numeric 33/39/30/38/21 inside [19.9, 39.8] at t = 0.004, d = 1 |
| Lemma 5.10 (discord, measurement on S) | D(F_ℓ\|S) = H_d(c^m) − H_d(c^{m−ℓ}) in M(d, m, c) | proved; numeric to 1e−12 (2.7e−5 … 0.222 for d = 2, m = 9) |
| Lean | `k2_hpow`: entrywise (Hadamard) power of the 2-form kernel = k2 (a^m) (pooling; Thm 5.4, used in 5.8) | 15 theorems, no sorry |

**QC of v4 (Agy pass → v4.1).** A referee pass over v4 (~250 s) returned **B** with four findings,
all incorporated:

| finding | fix |
|---|---|
| discord direction reversed: measuring S yields D(F_ℓ\|S), not D(S\|F_ℓ) | Lemma 5.10 relabelled to D(F_ℓ \| S); the paper now states that D(S\|F_ℓ) is a different quantity (a projective search on F_1 at d = 2, m = 9, ℓ = 1 reaches J = 0.6003 → D(S\|F_1) ≤ 0.1775 (no lower bound claimed)); "空 = discord" marked a candidate whose direction matters |
| Thm 5.9: v_d written where it cancels; domain missing | (iii) restated as the window (4πt)^{−d} ≤ product ≤ (2πt)^{−d}; domain r_ε ≤ 1 (ln(1/ε) ≤ 1/(4t)) and ln(1/ε) ≫ 1 made explicit |
| Thm 5.8(ii) claimed exact; error terms and the N^{−d(m−1)} convolution factor missing | (ii) restated with ≃ (aliasing + band cutoff), the exact convolution formula written out, and the 2-D discrepancies explained (band cutoff, saturation) |
| overclaim: "pooling produces geometry, (a) is no longer independent" | retracted: G_t is postulated at m = 1; pooling only rescales t; moreover imposing ε = e^{−mD} gives N ∝ m^{d} against m^{d/2} of Cor 5.6 — a new sharpened obstruction recorded in §5.7 and referred to Conjecture 5.7 |

New checks: 46 → 78 ([OK]). Lean: 14 → 15 theorems.

**v4.2 (final QC state).** Two further Agy passes: first returned B on (i) the direction of the
inequality for the projective-grid discord bound (now stated as the upper bound D(S|F_1) ≤ 0.1775,
with no lower bound claimed; the "much larger" wording removed), (ii) convolution deviations not
present in the script (now `conv deviation` lines: m = 2 → 1.1e−13, m = 3, 4, 9 → ≤ 4.4e−16;
78 [OK]), (iii) the identification ε = e^{−mD} mislabelled as (b) (now (c)), (iv) §9 leftover and
P12 breakdown (32); the final short pass returned **A (no items left)**.


### v5: the resolution 1-form — cutoff and scope change as two coordinates of one variable

Following the "higher-level" branch: the external cutoff C_ε and the scope change S_m (pooling)
are treated as two operations on the same object, and the question asked is which combination
leaves the description unchanged. The answer is one variable z; and the variable shows that the
v4 obstruction is a fork, not a frame confusion.

| result | content | status |
|---|---|---|
| Theorem 5.11 (resolution 1-form) | u := ln(1/ε), a_m := ln(N^d/Z_m) = a_1 − (d/2) ln m + O(1), z := m(u + a_m). (i) {λ^{(m)}_n ≥ ε} = {n : t\|2πn\|² ≤ z}. (ii) transport ε(m) = (N^d/Z_m)e^{−z0/m} keeps the surviving mode set fixed (not the eigenvalue values); the naive ε ↦ ε^{1/m} drifts. (iii) N = v_d(z/(4π²t))^{d/2}(1+o(1)) (Weyl in z); ∂lnN/∂lnm\|_u = (d/2)(1 − (d/2)/(u + a_m)) → d/2 for u + a_m ≫ d/2; ∂lnN/∂lnu\|_m = (d/2) u/(u + a_m) → d/2 for u ≫ \|a_m\|; along z = const both 0. (iv) frame dictionary (updated in v6 with v = u + a_m): relative depth v = D → m^{d/2} (the frame of Cor 5.6); absolute u = D → (m(D + a_m))^{d/2}, local exponent (d/2)(1 − (d/2)/(D + a_m)) (drifts); value u = mD → m^d asymptotically; transported → const | proved in the ideal eigenvalue formula of Thm 5.8(ii) (itself ≃ up to aliasing and band cutoff) + 19 checks (P13) |

Key numbers (t = 0.004, N = 128, d = 1): the set identity holds for all 12 pairs (m = 1, 2, 4, 9 ×
ε = 1e−2, 1e−4, 1e−6); exact transport keeps N = 11 for m = 1…49 (D = 1, 2) while the naive rule
drifts 11 → 43; Weyl |N/v_1(z/(4π²t))^{1/2} − 1| ≤ 5.6e−2; fitted fixed-threshold exponent 0.488
(derivative formula 0.480 at m = 1); value-frame local exponent 0.779 at m ≤ 25. New checks: 78 → 97 ([OK]).

Consequence (recorded as a fork, not a resolution): the 1-form organises the three readings of
the cutoff, and it shows that identification (c) as stated (a spectral cutoff at the value
e^{−mD}) gives ∝ m^d while Corollary 5.6 gives ∝ m^{d/2}; they cannot both hold in the Gaussian
model. So (c) is **not** retained. The derivations ∂_{ln z} with eigenvalue d/2 stand, with the
normalisation a_m = −(d/2) ln m + O(1) as the only obstruction to exact commutation. Open: (a),
(b), and the choice of §5.10 (iv).

**QC of v5 (Agy pass → v5.1, ~210 s, B).** Findings, all incorporated: (1) a_m sign — now
a_m = a_1 − (d/2) ln m + O(1) (Z_m ∝ m^{d/2}); (2) the "frame resolution of the v4 obstruction"
was an overclaim (the three prescriptions are three different cutoffs) — retracted, the fork is
recorded instead and (c) is no longer retained; (3) exactness — (i)–(iv) are proved in the ideal
eigenvalue formula (which is ≃ by Thm 5.8(ii)), the transport fixes the mode set and not the
eigenvalue values; (4) wording — no holonomy claim, derivative formulas and their domains
written out, §7 and §10 updated (Thm 5.11 not formalised in Lean; 15 theorems unchanged).


### v6: the cutoff as a variable — sections and apparent dimension

Following the request to treat the cutoff as a variable rather than a constant: a cutoff rule is
a section v: m ↦ v(m) of the resolution 1-form (v = ln(λ_max^{(m)}/ε) = u + a_m, the threshold in
units of the top eigenvalue). The apparent resolution dimension d_s^{app} := 2 d ln N / d ln m is
then a function of the section's weight w = d ln v / d ln m.

| result | content | status |
|---|---|---|
| Theorem 5.12 | (i) d_s^{app} = d(1 + w), = d(1 + α) for v ∝ m^α. (ii) d_s^{app} ≡ const d_s ⟺ v ∝ m^{(d_s−d)/d}; d_s^{app} = d ⟺ v = const (relative depth ε = η λ_max^{(m)}, λ_max = N^d/Z_m). (iii) in that section N = v_d(m ln(1/η)/(4π²t))^{d/2} = Cor 5.6's form with d_s = d. (iv) transported v ∝ 1/m → 0; value rule v = mD + a_m → 2d asymptotically; absolute v = D + a_m → d(1 − (d/2)/v), not constant | proved + 10 checks (P14) |

Numbers (t = 0.004, N = 128, d = 1; slope of ln N vs ln m over m = 1, 2, 4, 9): v = 3 → 0.490,
v = 10 → 0.511 (α = 0, pred 0.5); v = 2m → 1.008 (α = 1); v = 2√m → 0.774; v = 2/√m → 0.281;
v = 10/m → 0.000; absolute v = 1 + a_m → 0.402 (formula ≈ 0.43); value v = 0.5m + a_m → 0.651
(asymptote 1); d = 2 relative sections → 0.986, 0.997 (d/2 = 1). New checks: 97 → 107 ([OK]).

Consequence: the fixed absolute threshold is one section among a one-parameter family, not a
mathematical necessity; the unique section whose apparent dimension is scope-independent and equal
to the actual dimension d is the fixed relative depth (the threshold measured in units of
λ_max^{(m)} ∝ m^{−d/2}); the value rule (c) is the section with apparent dimension 2d.

**QC of v6 (Agy pass → v6.1, ~150 s, B).** Findings, all incorporated: (1) the value-rule
coefficient in (iv) was wrong by a factor 2 — now d_s^{app} = d + d(mD − d/2)/v → 2d; (2) §5.10(iv)
said "fixed spectral threshold u = D → m^{d/2}", contradicting §5.11 — now the table separates the
fixed *relative* depth (the Cor 5.6 frame) from the fixed absolute threshold (drifts), and the
abstract/§5.6/§5.7/§9 wording follows; (3) the "exactly the form of Cor 5.6" was qualified (up to
(4π²)^{−d/2}, with ln(1/η) playing the role of D, the correspondence itself not identified with
D(½‖p_e)); (4) the domain of (i)–(iv) is stated (ideal eigenvalue formula; v > 0, 4π²t ≪ mv ≪
π²tN²; finite-N saturation; forced section is a one-parameter family η ∈ (0,1)); (5) §7 lists
Thm 5.12 among the statements not formalised in Lean (15 theorems unchanged).


### v7: the main argument assembled (S1–S5)

v4–v6 added results as appendices to the v3 structure; v7 reorganises the front of the paper so
the main body is visible:

- **Abstract** now leads with the thesis: the geometry of the shared world is the eigenvalue of
  ∂_{ln z} on a one-variable space of descriptions (the resolution 1-form), whose two coordinates
  are the cutoff and the redundancy.
- **§1** is the argument in five steps — S1 form is a probability vector; S2 only commuting form
  is shareable; S3 agreeing is pooling (Chernoff rate, Proposition 4.4; evidence D, Theorem 5.4);
  S4 resolution is one variable (Theorem 5.11); S5 which cutoff is a section and the dimension is
  the eigenvalue (Theorem 5.12) — with a **main-results table** (5.2–5.12 and Conjecture 5.7 with
  status), an explicit "what is not claimed" list, and a roadmap.
- **§5** carries a reading guide: §5.1–5.6 and §5.9 are the symmetric equiangular model (S3), and
  §5.7–5.8 with §5.10–5.11 the resolution geometry (S4–S5, the main body); §5.8 (duality) is a side
  result.
- No statement, theorem number, status, numerical check (107 [OK]) or Lean theorem (15) changed.


**QC of v7 (Agy pass → v7.1, B → A).** The structure pass returned **B** on: (i) two abstract
overclaims — the projective-readout sentence lacked the Lüders-instrument qualifier, and the
closed form was attributed to 5.2–5.5 together with Cor 5.6 (5.5–5.6 are torus-conditional) —
now "Lüders-instrument readout is necessarily projective, proved here; only the 2×2 core is
Lean" and "Cor 5.6 given a flat-torus heat kernel; the closed form for the equiangular model is
Thm 5.2–5.4"; (ii) the main-results row for 5.5/5.6 now names the relative-depth section of
Thm 5.12 (value rule (c) → 2d, not retained); (iii) stale (c) (ε = e^{−mD}) in the §5 principle
statement, in §5.6 (Conjecture 5.7 clause (c) withdrawn; Falsifiability now (a)–(b) with the
relative-depth section) and in the §6 contribution sentence; (iv) the reading-guide ranges (§5.9
is equiangular), S2/S3/S4 caveats, §9.2 and the §11 title. The confirmation pass returned **A**
with four minor items (roadmap range, ln(1/η) ↔ D note, 2×2 Lean qualifier, status), all applied.
107 checks and 15 Lean theorems unchanged.


### v7.3: meta-audit of the title and the abstract (packaging)

A hostile meta-referee (Agy, packaging-only pass, ~235 s, verdict **B**) attacked the title and the
abstract; JEV gave title-overclaim 0.71, abstract-overclaim 0.83, readability 0.12.

Findings and what changed:

| finding | fix |
|---|---|
| title named a minor item ("self-reproducing readout") and a conditional "law", and omitted the main body (1-form, cutoff sections); the Kūshiki label is a liability for a referee | new title: **"The Kūshiki Frame: shared form, the resolution 1-form, and cutoff sections"** (label kept, subtitle accurate; the auditor's label-free alternatives "Redundancy and Cutoff Sections in Idealised Quantum Darwinism" / "Resolution 1-Forms and Cutoff Sections for Gaussian Kernels" are recorded here for a journal submission) |
| abstract generalised ∂_{ln z} (a theorem inside the Gaussian band-limited idealisation only), hid the open items, called the transport "exact" without the idealisation, said "observers are derived" | abstract rewritten (~235 words): bookkeeping → (i) frame without an observer → (ii) idealised resolution geometry with model qualifiers, explicit "open" list, "Buddhist vocabulary is a label"; a **Plain description** block added for non-specialists |
| after the first rewrite: "a Lüders readout is necessarily projective" dropped "repeatable"; "observer is derived" (the factorisation is an input, so: defined); d/2 needs the Weyl window; v(m), η ∈ (0,1), asymptotic 2d unstated; Lean covers a few 2×2 instances only | all fixed (confirmation pass **A**) |

JEV after the rewrite: title-overclaim 0.80, abstract-overclaim 0.75, readability 0.14 (the last is
a floor for the instrument); numbers unchanged (107 checks, 15 Lean theorems).


### v7.5: an interaction model that realises (a) and refutes (b) as stated; and a test plan

Following the question of how the claims could be tested, a first *in-silico* experiment was run:
the controlled-displacement model of §5.6 (pointer on L sites, m bosonic fragments in the vacuum,
U = exp(Σ_x |x⟩⟨x| ⊗ Σ_k (α_x a_k† − α_x* a_k)), α_x = κx) gives coherent fragment states with
⟨α_x|α_y⟩ = exp(−κ²(x−y)²/2).

| result | content | status |
|---|---|---|
| (a) realised | K_m(x,y) = exp(−mκ²(x−y)²/2) = G_{t/m}(x,y), t = 1/(2κ²): a heat-kernel-type shared kernel produced by an interaction, with Thm 5.8's t ↦ t/m by construction | in-silico (P15) |
| (b) refuted and withdrawn | D_{xy} = −ln⟨α_x|α_y⟩ = κ²(x−y)²/2 is not common (κ=0.4: 0.08, 0.32, 0.72 for |x−y|=1,2,3): a geometric kernel with L ≥ 3 has D_{xy} ∝ distance², incompatible with 'common D'; (b) withdrawn from Conjecture 5.7 (holds only in the equiangular model, as the constant D) | analytic + numeric |
| test plan | 9 testable predictions (P1–P9), protocols on CV platforms (controlled displacement + homodyne tomography), an equiangular broadcast-state protocol for Thm 5.2, re-analysis of existing QD data, falsification table, cost ordering | `tests-ja.md` (Japanese) |

New checks: 107 → 120 ([OK]; P15 = 13). Lean unchanged (15 theorems).

**QC of v7.5 (Agy pass).** Findings, all incorporated: (i) "(a) realised" was overclaimed — the
model gives a Gaussian kernel on an open chain (α_x = κx), not a flat torus, so (a) is realised
only in the Gaussian/line sense; (ii) "the replacement (b′) D_{xy} := −ln K(x,y)" is a definition,
not a hypothesis, and (a) with L ≥ 3 is incompatible with a common D — so (b) is withdrawn from
Conjecture 5.7 together with (c), and the Falsifiability paragraph now speaks of (a) only;
(iii) §1 table and §9.2 follow. 120 [OK] (P15 = 13), Lean 15, status v7.5.


### v8: what the withdrawals change — the theory re-checked, and the literature re-read

After (b) and (c) were withdrawn (v7.5), the remaining conjecture is only (a). Re-checking the
dependency of every result:

| result | depends on | status after the withdrawals |
|---|---|---|
| 5.2, 5.3, 5.4, 5.10 (equiangular model) | the model M(d, m, c) only | unchanged |
| 5.5 (lattice count) | heat kernel | unchanged (definition-level) |
| Cor 5.6 | (a) + pooling t ↦ t/m (5.8) + the relative-depth section (5.12) | **restated in η** — N = v_{d_s}(m ln(1/η)/t)^{d_s/2}(1+o(1)); no D appears. The D-form of v1–v7 is not a specialization (no geometric kernel in the equiangular model, no common D in a geometric one) |
| §5.7, Thm 5.8, 5.9, 5.11, 5.12 | the Gaussian readout and the 1-form only | unchanged |
| Conjecture 5.7 | — | only (a) remains |

So the "resolution–redundancy law" is a statement about a heat-kernel-type shared kernel and a
relative-depth cutoff; the evidence D is a property of the equiangular model, not of the law.

Literature re-read (added to §6 and the references): the states of §5.1 are spectrum broadcast
structures (Korbicz, Quantum 5, 571 (2021); Le–Olaya-Castro, PRL 122, 010403 (2019)); redundancy
and consensus are distinct notions and our pooling I(S:F_ℓ) follows the standard redundancy
(Chisholm–Innocenti–Palma, Quantum 7, 1074 (2023)); the closest existing continuous-variable case
is QD in quantum Brownian motion (Blume-Kohout–Zurek, PRL 101, 240405 (2008)) where the
environment is Gaussian — our controlled-displacement example (§5.6) is a L-site pointer variant of
it; QD with superconducting circuits (arXiv:2504.00781) and structured spin environments
(arXiv:2011.13385) are the natural places to measure I(S:F_ℓ) and the kernel type (a); the
spectral-dimension reading of §4.7 / Theorem 5.5 follows the spectral-geometry literature
(arXiv:0911.0401, arXiv:1304.7247).

**QC of v8 (Agy pass → v8.1).** The pass returned **B** with: Cor 5.6 did not display the pooling
step (Thm 5.8 must be cited: with 5.5 and ε = ηλ_max alone m does not appear) and a 4π²
convention difference against Thm 5.12(iii); the "D-reading" sentence was an incoherent
substitution (no geometric kernel in the equiangular model, no common D in a geometric one) — now
removed and the D-form labelled as *not* a specialization; §1 table, §5.6 Falsifiability and §10
item 7 still used mD — now in η; the v8 dependency table omitted 5.10 / mislabelled the row;
citations lacked authors. All fixed (authors verified against the arXiv/journal pages: Korbicz;
Chisholm–Innocenti–Palma; Le–Olaya-Castro; Blume-Kohout–Zurek; Zhu–Salice–Touil et al.;
Ryan–Paternostro–Campbell; Don–Tran–Ho; Benedetti–Henson; Calcagni–Eichhorn–Saueressig).


### v8.2: the unconfirmable — a section that states what the frame does not say

Prompted by the objection that an "unmeasurable probabilistic existence" would leave the
discussion unfinished, §5.12 was added: (i) unshareable ≠ unmeasurable (layer 0; Prop 4.3;
discord is operational with a specified measurement direction); (ii) from the geometry's side the
gauge orbit is a fibre of zero size — no kernel, no cells, no d_s; (iii) the frame's own boundary
is the two degenerate ends of the 1-form: m → 0 gives z → 0, N = 1 (no cells); ε → 0 gives
z → ∞, N → N^d (saturation); a shared world exists only for 0 < m < ∞, 0 < η < 1. Limitations
item 10 and the "what is not claimed" list record that the frame has no quantity that does not
refer to m, ε and the factorisation. Check: P16 (2 [OK]); total 120 → 122.

**QC of v8.2 (Agy pass).** Findings, all incorporated: (a) Prop 4.3 is a joint measurement on
system + environment, not "the environment alone"; and the discord of Lemma 5.10 is an
information-theoretic quantity with a specified measurement side, not a measured observable —
wording fixed; (b) "fibre of zero size / no metric weight" was an undefined metaphor — replaced by
"outside the domain of the shared kernel (contributes nothing to K, N(ε), d_s)"; (c) the two ends
need the domain caveats (ideal eigenvalue formula, ε ≤ N^d, v > 0, continuous m with Z_m → 1;
η → 1 and m → ∞ named as well, both outside the Weyl window); (d) §9 item 10 says "degenerate",
not "undefined". 122 [OK] (P16 = 2).


### v8.3: whole-paper audit, and the meaning re-checked

An adversarial whole-paper audit (Agy, ~225 s, verdict **B**) of v8.2 found stale (c)-remnants
(§4.4 "coherence floor … same number"; Theorem 5.12 (iii) "playing the role of D"), the §5 header
still saying "two explicit hypotheses", §10.2 "both sides", the P16 entry missing in §8, the
domain in §5.12 (iii) written "ε ≤ N^d" (correct: 0 < ε < λ_max^{(m)} = N^d/Z_m), the §11 table
"5.7" confused with Conjecture 5.7, the §1 and §5 roadmaps missing §5.12 — and, the substantive
point, that the §1 "Thesis" and the abstract's opening sentence were still stated without scope.

*Meaning after the withdrawals.* The paper now claims four things and nothing else:
(i) a frame without an observer (§3–§4: Fact 4.1 — a repeatable Lüders readout is projective;
an observer is defined, the factorisation is an input);
(ii) closed forms in the symmetric equiangular (spectrum-broadcast) model: Thm 5.2, 5.3, 5.4, 5.10;
(iii) the Gaussian readout idealisation: pooling t ↦ t/m (5.8), the mode/packing duality (5.9),
the 1-form z and ∂_{ln z} with eigenvalue d/2 (5.11), the section classification (5.12), the
conditional law in η (Cor 5.6), and one interaction model realising a Gaussian/line kernel (§5.6);
(iv) what the frame does not cover (§5.12).
The reading "form is emptiness, emptiness is form" is only a label; every geometry statement is
scoped to the idealised Gaussian-torus model.

Changes: the abstract opens with "We study what independent fragments of a quantum system can
share, in two idealised models; 'form is emptiness, emptiness is form' is used only as a label …";
§1's "Thesis" is retitled "Thesis (scoped)" and limited to the idealised Gaussian-torus model;
Theorem 5.12 (iii) now says no identification with D is made; §4.4's sentence is kept in the
equiangular model only; §10.2 is about (a) only; domain, P16 entry, roadmaps, table label fixed.
