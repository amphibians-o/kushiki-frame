# Referee task: "The Kūshiki Frame" (working paper v1, unpublished)

You are a careful referee for a theoretical-physics / quantum-information working paper.

Read ONLY these files in this directory (relative names):
- `paper.md` — the paper under review (English, unpublished draft);
- `verify_shared_form.py` — the numerical checker (numpy only); `RESULTS.txt` — its recorded output (28 [OK], 0 [FAIL]);
- `Kushiki.lean` — the Lean 4 development (Lean core only, no Mathlib); `LEAN_BUILD.txt`, `LEAN_AXIOMS.txt` — its build log and axiom report.
Do not open anything outside this directory. Do not run shell commands; reason from the text.

## What to check (find errors, hidden assumptions, overclaims)

1. Definition O and Fact 4.1: is `P(same) = Σ_x Tr(M_x ρ M_x) = Σ_x Tr(ρ M_x²)` correct for a POVM, and is the formula used in the Lean `psum` consistent with it (the normalisation `P(same) = psum/4` for `M_s = isoX t s /2`)? Check `psum_isoX_one`, `psum_isoX_zero`, `psum_projZ` numerically at ρ = the maximally mixed state and at a generic state, and check the lean statements against these values.
2. Proposition 4.3 (accessibility): ρ_{01} of ρ_{S F_ℓ}; is `‖ρ_{01}‖_★ = ½ c^{m−ℓ}` right for the symmetric cq state? Is `max_{‖O‖≤1} |Tr(ρ(X⊗O))| = 2‖ρ_{01}‖_★ = c^{m−ℓ}` right, and is the claim that this is "exponentially small for every proper fragment" consistent with the ℓ = m value?
3. Proposition 4.2: D_X(D_Z ρ) = (Tr ρ/2) I for a qubit (with the paper's convention D_X scaled by 4 = dephX4). Is the "fixed by both ⇒ scalar" statement correct with the paper's definitions of fixed (dephZ r = r and dephX4 r = 4r)? Look for an off-by-factor error between `dephX4` (4·D_X) and the Lean statement `dephX4 r = fun i j => 4 * r i j`.
4. Numerics of §4.3–4.4: is R_δ = m/ℓ* consistent with the definition `I(S:F_ℓ)/H(S) ≥ 1−δ` and the table (ℓ* = 3 for 5%, ℓ* = 4 for 1%)? Is the Chernoff bound `P(majority wrong) ≤ exp(−m D(p_e‖½))` valid with D taken in that direction (compare D(p_e‖½) with D(½‖p_e))? Check D = 0.4162 nats for p_e = 0.07926.
5. §4.7 / §5: is the definition `d_s = 2 d ln N / d ln μ` with N(μ)=#{n: |n|²≤μ} on Z^d really giving d_s = d (Weyl), and do the fitted values 0.995/1.997/3.000 match that? Is Conjecture 5.1 (N_cells = v_d (mD)^{d_s/2}) stated with the right status, or does the text overstate what the count actually checks?
6. §6 and the reference list: are the attributions supported by what the paper says (Strasberg 2610.09845; Maity et al. 2608.03944; LeMaitre–Perche 2611.03596; Butterfield–Vanzella 2610.17225; Barnum et al. 1996; Renes et al. 2004; quant-ph/0310041)? Flag any claim that goes beyond the cited title/abstract.
7. Any statement in the abstract or §1 that is stronger than what is proven or numerically checked; any ambiguous quantifier; any hidden assumption (e.g. the factorisation, the "pointer basis = Z", the trace-1 normalisation of ρ in the numerical script vs. the paper's ρ with Tr = 1).

## Output format (Japanese, 800–1400 characters total)

1. 判定: A（そのまま可）/ B（修正必須）/ C（主旨が崩れる）
2. 重大度順の指摘（番号付き、各1〜2文、式・数值を添える）
3. 正しい点と、修正不要と判断した点
4. 改善提案（具体的な書き換え案）
5. 一行総評
