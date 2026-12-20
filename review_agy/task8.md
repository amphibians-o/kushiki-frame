# Referee task: new theorems in v3 of "The Kūshiki Frame"

Read ONLY `paper.md` (v3), `verify_shared_form.py`, `RESULTS.txt`, `Kushiki.lean`, `LEAN_AXIOMS.txt` in this directory. No shell commands.

v2 stated a conjecture (5.1). v3 claims Theorems 5.2-5.5 prove it under two explicit hypotheses. Referee the NEW mathematics only (sections 5.1-5.6), adversarially:

1. Theorem 5.2: check the three spectra (rho_S, rho_F_l, rho_SF_l). Is rho_SF_l really unitarily equivalent to d^{-1}[(1-c^{m-l}) I + c^{m-l} J]? Are the vectors psi_s orthonormal? Is the Gram matrix of {phi_s^{tensor l}} really (1-c^l) I + c^l J (real c, phases)? Check the d=2, l=1 case by hand against I = H_2(c^m)+H_2(c)-H_2(c^{m-1}) and against the numeric table in 4.3 (l=3: 0.98243).
2. Theorem 5.3: verify the expansion H_d(v) = log2 d - (d-1) v^2/(2 ln 2) + O(v^4) and the resulting coefficient (d-1)/(2 ln 2 log2 d). Check the stated validity condition (m >> 2 l_c) and whether "l* = ceil(l_c) in 40/40 grid points" is consistent with the m and delta values (the script prints mismatches if any).
3. Theorem 5.4: D(1/2||p_e) = -ln c for p_e = (1-sqrt(1-c^2))/2; pooled overlap c^m; eigenvalues 1 ± c^m.
4. Theorem 5.5: is |N(R) - v_d R^d| = O(R^{d-1}) correct for the lattice point count in a ball (give the argument)? Are the numbers (0.95, 0.69) plausible?
5. Residual: is Conjecture 5.7 now honestly scoped (what exactly remains unproved)? Does the abstract still overclaim? Does the Claim "the CSP cutoff is derived" need qualification (it is derived in the model M(d,m,c) only)?
6. Any NEW error introduced in v3 (formulas, cross-references, numbers: 43 checks, 14 Lean theorems).

## Output format (Japanese, 700-1300 characters)
1. 判定: A（新定理に問題なし）/ B（修正必須）
2. 重大度順の指摘（番号付き、式・数値を添える）
3. 正しい点
4. 一行総評
