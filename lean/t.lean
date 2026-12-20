import Init.Data.Rat
abbrev M := Bool → Bool → Rat

def mul (A B : M) : M := fun i j => A i true * B true j + A i false * B false j
def tr (A : M) : Rat := A true true + A false false
def I2 : M := fun i j => if i = j then 1 else 0
def X2 : M := fun i j => if i = j then 0 else 1
def QZ : Bool → M := fun s i j => if i = j ∧ i = s then 1 else 0
def QX : Bool → M := fun s i j => (1 + (if s then 1 else -1) * X2 i j) / 2
def deph (Qs : Bool → M) (r : M) : M := fun i j =>
  (mul (mul (Qs true) r) (Qs true)) i j + (mul (mul (Qs false) r) (Qs false)) i j
def ρ : M := fun i j => match i, j with | true, true => 1 | true, false => 2 | false, true => 3 | false, false => 1

example (i j : Bool) : deph QX (deph QZ ρ) i j = (if i = j then tr ρ / 2 else 0) := by
  cases i <;> cases j <;> simp [deph, mul, QX, QZ, X2, tr, ρ]
