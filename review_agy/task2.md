# Second-pass referee task: check the v2 revision of "The Kūshiki Frame"

Read ONLY the files in this directory: `paper.md` (v2), `verify_shared_form.py`, `RESULTS.txt`, `Kushiki.lean`, `LEAN_AXIOMS.txt`. Do not open anything outside it; do not run shell commands.

The v1 draft received these must-fix points. Paper §11 ("Revision log") claims each was addressed. Check the claims against the actual text and the numbers, and say whether each is fixed, partially fixed, or not fixed:

1. Chernoff exponent: v1 used D(p_e‖½); v2 claims the sharp exponent D(½‖p_e) = −ln c = 0.61563 nats and the bound e^{−mD} = c^m. Check the identity D(½‖p_e) = −ln c (with p_e = (1−√(1−c²))/2), and the numbers in the §4.4 table against the bound c^m.
2. Even-m ties: v2 claims m=4 gives P(fail)=3.383e−2 (tie 3.196e−2, wrong 1.874e−3) and 4|5 agreement 0.9619 (ties not counted as agreement). Check by hand.
3. Instrument assumption: Definition O is now restricted to the Lüders instrument and Fact 4.1 ("repeatable for all states ⇒ projective") has a proof (Σ(M_x − M_x²)=0, each term ≥ 0). Is the proof correct? Does the text properly disclaim the general-instrument case?
4. Lemma 1.1 coefficient: now ρ = (d+1)Σp_xΠ_x − I. Verify at d=2 on the maximally mixed state: p_x = 1/4, should give ρ = I/2.
5. Prop. 4.3 wording: now qualified by m − ℓ ≫ 1 (at ℓ = m−1 the value is c = 0.54; a single fragment sees c^{m−1} = 8.4e−3). Check.
6. §5 scaling: now N_cells ≍ C (mD/t)^{d_s/2}, with the table for mD = 2.46, 5.54, 15.39. Check the table entries (counts of lattice points of |n|² ≤ mD for d=2,3) and the volume numbers.
7. Details: "ρ ↦ p" is now "injective, image the Bloch ball"; §4.5 title; the reference rows; the Lean scope notes (Int, t=0,1, 12 theorems). Verify by a spot check that the Lean file really has 12 theorems, that no `sorry` appears, and that LEAN_AXIOMS.txt lists 12 theorems.

Also check only for *new* errors introduced by the revision (if none, say so). 

## Output format (Japanese, 600–1200 characters total)
1. 判定: A（修正完了）/ B（まだ修正が必要）/ C（悪化）
2. 各点の判定（1〜7、fixed / partial / not fixed と一行の根拠）
3. 新規の誤り（あれば）
4. 一行総評
