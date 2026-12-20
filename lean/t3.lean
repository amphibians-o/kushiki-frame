import Init.Data.Rat
set_option linter.unusedVariables false
abbrev M := Bool → Bool → Rat
def mul (A B : M) : M := fun i j => A i true * B true j + A i false * B false j
def X2 : M := fun i j => if i = j then 0 else 1
def QZ : Bool → M := fun s i j => if i = j ∧ i = s then 1 else 0
def QX : Bool → M := fun s i j => (1 + (if s then 1 else -1) * X2 i j) / 2
def deph (Qs : Bool → M) (r : M) : M := fun i j =>
  (mul (mul (Qs true) r) (Qs true)) i j + (mul (mul (Qs false) r) (Qs false)) i j

example (a b c d : Rat) (i j : Bool) :
    deph QX (deph QZ (fun i j => match i, j with | true, true => a | true, false => b | false, true => c | false, false => d)) i j
    = (if i = j then (a + d) / 2 else 0) := by
  cases i <;> cases j <;>
  simp [deph, mul, QX, QZ, X2, Rat.add_mul, Rat.mul_add, Rat.mul_comm, Rat.mul_assoc,
    Rat.mul_one, Rat.one_mul, Rat.mul_zero, Rat.zero_mul, Rat.add_zero, Rat.zero_add,
    Rat.add_assoc, Rat.add_comm, Rat.div_def, Rat.sub_eq_add_neg, Rat.neg_mul,
    Rat.add_neg_cancel, Rat.neg_add_cancel, Rat.mul_inv_cancel]
