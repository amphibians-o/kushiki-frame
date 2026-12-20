import Init.Data.Rat
abbrev Mat := Bool → Bool → Int
def mul (A B : Mat) : Mat := fun i j => A i true * B true j + A i false * B false j
def tr (A : Mat) : Int := A true true + A false false
def projZ : Bool → Mat := fun s i j => if i = j ∧ i = s then 1 else 0
def Wp : Mat := fun _ _ => 1
def Wm : Mat := fun i j => match i, j with | true, true => 1 | false, false => 1 | _, _ => -1
def dephZ (r : Mat) : Mat := fun i j => mul (mul (projZ true) r) (projZ true) i j + mul (mul (projZ false) r) (projZ false) i j
def dephX4 (r : Mat) : Mat := fun i j => mul (mul Wp r) Wp i j + mul (mul Wm r) Wm i j
def coher (c : Int) (r : Mat) : Mat := fun i j => if i = j then r i j else c * r i j
macro "kring" : tactic => `(tactic| (
  simp [mul, tr, dephZ, dephX4, projZ, Wp, Wm, coher,
    Int.add_mul, Int.mul_add, Int.mul_comm, Int.mul_assoc, Int.mul_left_comm, Int.add_assoc, Int.add_comm,
    Int.mul_one, Int.one_mul, Int.mul_zero, Int.zero_mul, Int.add_zero, Int.zero_add,
    Int.neg_mul, Int.mul_neg, Int.add_neg_cancel_left, Int.neg_add_cancel_left, Int.sub_eq_add_neg]
  <;> omega))
theorem coher_comp (c₁ c₂ : Int) (r : Mat) : coher c₁ (coher c₂ r) = coher (c₁ * c₂) r := by
  funext i j
  cases i <;> cases j <;> kring
theorem fixZ_offdiag {r : Mat} (h : dephZ r = r) : r true false = 0 ∧ r false true = 0 := by
  have h1 : dephZ r true false = r true false := congrFun (congrFun h true) false
  have h2 : dephZ r false true = r false true := congrFun (congrFun h false) true
  constructor
  · rw [← h1]; kring
  · rw [← h2]; kring
theorem dephX4_diag (a d : Int) :
    dephX4 (fun i j => if i = j then (if i then a else d) else 0) true true = (a + d) + (a + d) := by kring
theorem fixZ_fixX_diag {r : Mat} (hz : dephZ r = r)
    (hx : dephX4 r = fun i j => if i = j then 4 * r i j else 0) : r true true = r false false := by
  have ho := (fixZ_offdiag hz).1
  have ho2 := (fixZ_offdiag hz).2
  have hdiag : r = fun i j => if i = j then (if i then r true true else r false false) else 0 := by
    funext i j
    cases i <;> cases j <;> simp [ho, ho2]
  have h1 : dephX4 r true true = 4 * r true true := by
    rw [congrFun (congrFun hx true) true]; rfl
  rw [hdiag] at h1
  have h2 := dephX4_diag (r true true) (r false false)
  rw [h2] at h1
  trace_state
  omega
