import Init.Data.Rat
set_option linter.unusedVariables false
abbrev M := Bool → Bool → Rat
def mul (A B : M) : M := fun i j => A i true * B true j + A i false * B false j
def tr (A : M) : Rat := A true true + A false false
def QZ : Bool → M := fun s i j => if i = j ∧ i = s then 1 else 0
def Wp : M := fun _ _ => 1
def Wm : M := fun i j => match i, j with | true, true => 1 | false, false => 1 | _, _ => -1
def dephZ (r : M) : M := fun i j => (mul (mul (QZ true) r) (QZ true)) i j + (mul (mul (QZ false) r) (QZ false)) i j
def dephX4 (r : M) : M := fun i j => (mul (mul Wp r) Wp) i j + (mul (mul Wm r) Wm) i j
def ρ : M := fun i j => match i, j with | true, true => 1 | true, false => 4 | false, true => 3 | false, false => 1

example (i j : Bool) : dephX4 (dephZ ρ) i j = (if i = j then tr ρ + tr ρ else 0) := by
  cases i <;> cases j <;>
  simp [dephX4, dephZ, mul, QZ, Wp, Wm, tr, ρ, Rat.add_mul, Rat.mul_add, Rat.mul_comm, Rat.mul_assoc,
        Rat.add_assoc, Rat.add_comm, Rat.mul_one, Rat.one_mul, Rat.mul_zero, Rat.zero_mul, Rat.add_zero, Rat.zero_add,
        Rat.neg_mul, Rat.mul_neg, Rat.add_neg_cancel, Rat.neg_add_cancel, Rat.sub_eq_add_neg] <;> try native_decide
