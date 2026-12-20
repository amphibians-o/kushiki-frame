# Referee task: v5 (Theorem 5.11, resolution 1-form) and the revised claim

Read ONLY `paper.md` (v5), `verify_shared_form.py`, `RESULTS.txt` here. No shell.

New/changed: §5.10 Theorem 5.11 + §5.7 revision + abstract + §8 (97 checks, P13=19) + §11 v5.
Referee adversarially:
1. Thm 5.11(i): with u=ln(1/eps), a_m=ln(N^d/Z_m), z=m(u+a_m): is the surviving set of the pooled kernel (eigenvalues (N^d/Z_m)e^{-(t/m)(2 pi n)^2} >= eps) exactly {n : t|2 pi n|^2 <= z}? Check the factor m.
2. Thm 5.11(ii): transport eps(m) = (N^d/Z_m)(eps1 Z1/N^d)^{1/m} = (N^d/Z_m)e^{-z0/m}; is that the exact z=const rule? Is the claim "in general eps -> eps^{1/m} alone drifts" right (it lacks N^d/Z_m)?
3. Thm 5.11(iii): N = v_d(z/(4 pi^2 t))^{d/2}(1+o(1)) as z->inf. Derivatives: at fixed u, d lnN/d lnm -> d/2? at fixed m, d lnN/dlnu -> d/2? Check with z = m(u+a_m) and a_m = (d/2) ln m + O(1).
4. Thm 5.11(iv) frame dictionary: fixed u=D -> N ∝ m^{d/2} matching Cor 5.6 (up to (2 pi)^{-d})? value frame u=mD -> z=m(mD+a_m) -> N ∝ m^d asymptotically for mD >> ln m? transported -> const? Is the "resolved as frame confusion" claim sound, or does something remain inconsistent?
5. §5.7 revision, abstract, §9 item 2, §8 counts (97, P13=19): consistent? Any numbers not in RESULTS? (P13 prints: 12 set [OK], Weyl 5.62e-02, exponent 0.488, transport 11, naive [11,13,17,23,33,43] and [11,15,17,23,35,43], value-frame 0.779.)
6. Any overclaim? Lean unchanged (15 theorems; Thm 5.11 not formalised — is that stated?).

## Output (Japanese, <= 800 chars)
1. 判定: A / B
2. 重大度順の指摘（番号つき）
3. 一行総評
