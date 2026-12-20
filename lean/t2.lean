import Init.Data.Rat
abbrev M := Bool → Bool → Rat
def mul (A B : M) : M := fun i j => A i true * B true j + A i false * B false j
def tr (A : M) : Rat := A true true + A false false
def X2 : M := fun i j => if i = j then 0 else 1
def QZ : Bool → M := fun s i j => if i = j ∧ i = s then 1 else 0
def QX : Bool → M := fun s i j => (1 + (if s then 1 else -1) * X2 i j) / 2
def deph (Qs : Bool → M) (r : M) : M := fun i j =>
  (mul (mul (Qs true) r) (Qs true)) i j + (mul (mul (Qs false) r) (Qs false)) i j

set_option linter.unusedVariables false
example (a b c d : Rat) (i j : Bool) :
    deph QX (deph QZ (fun i j => match i, j with | true, true => a | true, false => b | false, true => c | false, false => d)) i j
    = (if i = j then (a + d) / 2 else 0) := by
  cases i <;> cases j <;>
  simp only [deph, mul, QX, QZ, X2, if_true, if_false, and_self, and_true, and_false, reduceCtorEq,
    Rat.add_mul, Rat.mul_add, Rat.mul_comm, Rat.mul_left_comm, Rat.mul_assoc, Rat.mul_one, Rat.one_mul,
    Rat.mul_zero, Rat.zero_mul, Rat.add_zero, Rat.zero_add, Rat.add_assoc, Rat.add_comm, Rat.add_left_comm,
    Rat.div_def, Rat.sub_eq_add_neg, Rat.neg_mul]
  all_goals sorry
