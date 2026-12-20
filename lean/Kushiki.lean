import Init.Data.Rat

/-!
# Kushiki (空色) Lean core

Algebraic core of the *Kūshiki frame* (空色フレーム v1.1), formalised over `Int` with
2×2 matrices only.  Single import: `Init.Data.Rat`; **no Mathlib**.

Conventions
* `Mat := Bool → Bool → Int`, `true` = row/col 0, `false` = row/col 1.
* All maps are stated **unscaled** (integer coefficients): `dephX4 r = 4 × (X-dephasing)`,
  `isoX t` gives the unnormalised POVM elements `I ± t·X`, so the actual POVM is
  `M_s = isoX t s / 2` and its repeat probability is `psum r (isoX t) / 4`.
* Each theorem is labelled with the proposition of `theory.md` it formalises.

Checked by `lake build` (Lean 4.37.1, no dependencies).
-/

namespace Kushiki

set_option linter.unusedVariables false

/-- 2×2 integer matrices. -/
abbrev Mat := Bool → Bool → Int

def mul (A B : Mat) : Mat := fun i j => A i true * B true j + A i false * B false j

def tr (A : Mat) : Int := A true true + A false false

def id2 : Mat := fun i j => if i = j then 1 else 0

/-- σ_x -/
def X2 : Mat := fun i j => if i = j then 0 else 1

/-- Z-projectors `|0⟩⟨0|`, `|1⟩⟨1|` -/
def projZ : Bool → Mat := fun s i j => if i = j ∧ i = s then 1 else 0

/-- unnormalised X-projectors: `Wp = 2·|+⟩⟨+|`, `Wm = 2·|−⟩⟨−|` -/
def Wp : Mat := fun _ _ => 1

def Wm : Mat := fun i j => match i, j with
  | true, true => 1
  | false, false => 1
  | _, _ => -1

/-- Z-dephasing (a projection) -/
def dephZ (r : Mat) : Mat := fun i j =>
  mul (mul (projZ true) r) (projZ true) i j + mul (mul (projZ false) r) (projZ false) i j

/-- `4 ×` (X-dephasing) -/
def dephX4 (r : Mat) : Mat := fun i j =>
  mul (mul Wp r) Wp i j + mul (mul Wm r) Wm i j

/-- unnormalised 2-outcome X-POVM family: `M_s = (I + s·t·X)/2` has `2·M_s = isoX t s` -/
def isoX (t : Int) : Bool → Mat :=
  fun s i j => if i = j then 1 else (if s then t else -t)

/-- `Σ_x tr(ρ · M_x²)`: for a POVM element `M_x` this is the probability that an
immediate re-measurement with the same POVM repeats the outcome (since
`Tr(M_x ρ_x) · p_x = Tr(ρ M_x²)`). -/
def psum (r : Mat) (M : Bool → Mat) : Int :=
  let sq (A : Mat) : Mat := mul A A
  (mul r (sq (M true)) true true + mul r (sq (M true)) false false
    + mul r (sq (M false)) true true + mul r (sq (M false)) false false)

/-- one fragment multiplies every off-diagonal entry by `c` -/
def coher (c : Int) (r : Mat) : Mat := fun i j => if i = j then r i j else c * r i j

/-- matrix-vector product for `Mat` -/
def mv (A : Mat) (w : Bool → Int) : Bool → Int := fun i => A i true * w true + A i false * w false

/-- symmetric 2-form overlap kernel `K_ss = 1`, `K_ss' = a` -/
def k2 (a : Int) : Mat := fun i j => if i = j then 1 else a

def vones : Bool → Int := fun _ => 1

def valt : Bool → Int := fun i => if i then 1 else -1

/-- entrywise (Hadamard) product of two `Mat`: the pooling of two fragment kernels -/
def had (A B : Mat) : Mat := fun i j => A i j * B i j

/-- entrywise (Hadamard) power: pooling of `n` identical fragment kernels -/
def hpow (A : Mat) : Nat → Mat
  | 0 => fun _ _ => 1
  | n + 1 => had A (hpow A n)

/-- integer power by recursion (no library lemmas needed) -/
def ipow (L : Int) : Nat → Int
  | 0 => 1
  | n + 1 => L * ipow L n

/-- ring/linear cleanup for the 2×2 integer computations above -/
macro "kring" : tactic => `(tactic| (
  simp [mul, tr, dephZ, dephX4, projZ, Wp, Wm, X2, id2, psum, isoX, coher, mv, k2, vones, valt, had, hpow, ipow,
    Int.add_mul, Int.mul_add, Int.mul_comm, Int.mul_assoc, Int.mul_left_comm, Int.add_assoc, Int.add_comm,
    Int.mul_one, Int.one_mul, Int.mul_zero, Int.zero_mul, Int.add_zero, Int.zero_add,
    Int.neg_mul, Int.mul_neg, Int.add_neg_cancel_left, Int.neg_add_cancel_left, Int.sub_eq_add_neg]
  <;> omega))

/-- **P8, first half.**  Two mutually unbiased dephasings collapse the state to the
formless one: `D_X(D_Z ρ) = (tr ρ / 2)·I`, stated scaled by 4. -/
theorem dephX4_dephZ (r : Mat) (i j : Bool) :
    dephX4 (dephZ r) i j = (if i = j then tr r + tr r else 0) := by
  cases i <;> cases j <;> kring

/-- Z-dephasing is a projection (idempotent). -/
theorem dephZ_idem (r : Mat) : dephZ (dephZ r) = dephZ r := by
  funext i j
  cases i <;> cases j <;> kring

/-- A Z-fixed state has no coherences. -/
theorem fixZ_offdiag {r : Mat} (h : dephZ r = r) :
    r true false = 0 ∧ r false true = 0 := by
  have h1 : dephZ r true false = r true false := congrFun (congrFun h true) false
  have h2 : dephZ r false true = r false true := congrFun (congrFun h false) true
  constructor
  · rw [← h1]; kring
  · rw [← h2]; kring

/-- value of the (scaled) X-dephasing on a diagonal state -/
theorem dephX4_diag (a d : Int) :
    dephX4 (fun i j => if i = j then (if i then a else d) else 0) true true
      = (a + d) + (a + d) := by kring

/-- **P8, second half.**  A state fixed by both readouts (Z-fixed, and fixed by
`D_X`, i.e. `dephX4 r = 4·r`) is a scalar multiple of the identity: its diagonal
entries are equal. -/
theorem fixZ_fixX_diag {r : Mat} (hz : dephZ r = r)
    (hx : dephX4 r = fun i j => if i = j then 4 * r i j else 0) :
    r true true = r false false := by
  have ho := (fixZ_offdiag hz).1
  have ho2 := (fixZ_offdiag hz).2
  have hdiag : r = fun i j => if i = j then (if i then r true true else r false false) else 0 := by
    funext i j
    cases i <;> cases j <;> simp [ho, ho2]
  have h1 : dephX4 r true true = 4 * r true true := by
    rw [congrFun (congrFun hx true) true]; rfl
  rw [hdiag] at h1
  dsimp only at h1
  simp only [ite_true, ite_false] at h1
  have h2 := dephX4_diag (r true true) (r false false)
  rw [h2] at h1
  omega

/-- **P7 (projective case).**  For the Z-POVM (two orthogonal projectors) the
unnormalised repeat numerator equals the trace, i.e. `1` for `tr ρ = 1`. -/
theorem psum_projZ (r : Mat) : psum r projZ = tr r := by kring

/-- **P7 (t = 1).**  For the projective X-POVM (`M_s = |±⟩⟨±|`, i.e. `M_s = isoX 1 s / 2`)
the repeat numerator is `4·tr ρ`; with `P(same) = psum/4` this is `tr ρ` (= 1 at `tr ρ = 1`). -/
theorem psum_isoX_one (r : Mat) : psum r (isoX 1) = 4 * (r true true + r false false) := by kring

/-- **P7 (t = 0).**  For the non-projective POVM `M_s = I/2` (`M_s = isoX 0 s / 2`) the repeat
probability is `psum/4 = tr ρ / 2`, strictly below `tr ρ`: a valid POVM that cannot host a
self-reproducing (repeatable) readout. -/
theorem psum_isoX_zero (r : Mat) : psum r (isoX 0) = 2 * (r true true + r false false) := by kring

/-- **P3' / P6.**  One fragment multiplies every off-diagonal entry by `c`, and
composition of two such steps multiplies by the product. -/
theorem coher_comp (c₁ c₂ : Int) (r : Mat) : coher c₁ (coher c₂ r) = coher (c₁ * c₂) r := by
  funext i j
  cases i <;> cases j <;> kring

/-- `k` iterations of `coher c` -/
def coherN (c : Int) : Nat → Mat → Mat
  | 0, r => r
  | n + 1, r => coher c (coherN c n r)

/-- `k` fragments multiply the coherence by `c^k` (accessible coherence decays as `c^k`). -/
theorem coherN_pow (c : Int) (r : Mat) (k : Nat) : coherN c k r = coher (ipow c k) r := by
  induction k with
  | zero =>
    funext i j
    cases i <;> cases j <;> simp [coherN, coher, ipow]
  | succ k ih =>
    simp only [coherN, ih, coher_comp, ipow]

/-- **P10.**  The unnormalised belief after `n` self-updates is `(a·L₊^n, b·L₋^n)`:
log-pooling drives the posterior onto the more likely form. -/
def belief (a b Lp Lm : Int) : Nat → Int × Int
  | 0 => (a, b)
  | n + 1 => (Lp * (belief a b Lp Lm n).1, Lm * (belief a b Lp Lm n).2)

theorem belief_closed (a b Lp Lm : Int) (n : Nat) :
    belief a b Lp Lm n = (a * ipow Lp n, b * ipow Lm n) := by
  induction n with
  | zero => simp [belief, ipow]
  | succ n ih =>
    simp only [belief, ih, ipow, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]

/-- **P2 (gauge orbit).**  Dephasing in Z erases exactly the coherence and keeps the
diagonal: two states with equal diagonal have identical Z-statistics. -/
theorem dephZ_diag (a b : Int) (i j : Bool) :
    dephZ (fun x y => if x = y then (if x then a else b) else 0) i j
      = (if i = j then (if i then a else b) else 0) := by
  cases i <;> cases j <;> kring

/-- **Theorem 5.4 (spectrum of the 2-form overlap kernel).**  `K = [[1,a],[a,1]]` has the
eigenvector `(1,1)` with eigenvalue `1 + a`. -/
theorem k2_eig_plus (a : Int) : mv (k2 a) vones = fun _ => 1 + a := by
  funext i
  cases i <;> kring

/-- **Theorem 5.4 (continued).**  `(1,-1)` with eigenvalue `1 - a`; hence the two eigenvalues
of the 2-form overlap kernel are `1 ± a` (for `a = c^m` these are the two DFS modes). -/
theorem k2_eig_minus (a : Int) : mv (k2 a) valt = fun i => (if i then 1 else -1) * (1 - a) := by
  funext i
  cases i <;> kring

/-- **Theorem 5.4 / 5.8 (pooling = entrywise power).**  The `m`-fold Hadamard power of the 2-form
kernel `k2 a = [[1,a],[a,1]]` is `k2 (a^m)`: pooling `m` identical fragments raises the overlap
`a` to the `m`-th power and leaves the diagonal at 1. -/
theorem k2_hpow (a : Int) (m : Nat) : hpow (k2 a) m = k2 (ipow a m) := by
  induction m with
  | zero =>
    funext i j
    cases i <;> cases j <;> simp [hpow, k2, ipow]
  | succ m ih =>
    rw [hpow, ih]
    funext i j
    cases i <;> cases j <;> simp [had, k2, ipow]

end Kushiki
