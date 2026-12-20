import Init.Data.Rat
abbrev Mat := Bool → Bool → Int
def mul (A B : Mat) : Mat := fun i j => A i true * B true j + A i false * B false j
def tr (A : Mat) : Int := A true true + A false false
def projZ : Bool → Mat := fun s i j => if i = j ∧ i = s then 1 else 0
def coher (c : Int) (r : Mat) : Mat := fun i j => if i = j then r i j else c * r i j
theorem coher_comp (c₁ c₂ : Int) (r : Mat) : coher c₁ (coher c₂ r) = coher (c₁ * c₂) r := by
  funext i j
  cases i <;> cases j <;> simp [coher, Int.mul_assoc, Int.mul_comm] <;> trace_state
  all_goals sorry
#check @Int.mul_assoc
#check @Int.mul_left_comm
