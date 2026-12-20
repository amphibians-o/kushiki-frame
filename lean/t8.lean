import Init.Data.Rat
abbrev Mat := Bool → Bool → Int
def mul (A B : Mat) : Mat := fun i j => A i true * B true j + A i false * B false j
def tr (A : Mat) : Int := A true true + A false false
def projZ : Bool → Mat := fun s i j => if i = j ∧ i = s then 1 else 0
def Wp : Mat := fun _ _ => 1
def Wm : Mat := fun i j => match i, j with | true, true => 1 | false, false => 1 | _, _ => -1
def dephZ (r : Mat) : Mat := fun i j => mul (mul (projZ true) r) (projZ true) i j + mul (mul (projZ false) r) (projZ false) i j
def dephX4 (r : Mat) : Mat := fun i j => mul (mul Wp r) Wp i j + mul (mul Wm r) Wm i j
example (r : Mat) (i j : Bool) : dephX4 (dephZ r) i j = (if i = j then tr r + tr r else 0) := by
  cases i <;> cases j <;>
  simp [mul, tr, dephZ, dephX4, projZ, Wp, Wm, Int.add_mul, Int.mul_add, Int.mul_comm, Int.mul_assoc,
        Int.add_assoc, Int.add_comm, Int.mul_one, Int.one_mul, Int.mul_zero, Int.zero_mul, Int.add_zero, Int.zero_add,
        Int.neg_mul, Int.mul_neg, Int.add_neg_cancel_left, Int.neg_add_cancel_left, Int.sub_eq_add_neg] <;> omega
