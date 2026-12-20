# Referee task: new v4 results of "The Kūshiki Frame"

Read ONLY `paper.md` (v4), `verify_shared_form.py`, `RESULTS.txt`, `Kushiki.lean`, `LEAN_AXIOMS.txt` here. No shell commands.

New in v4: Theorem 5.8 (Gaussian pooling), Theorem 5.9 (resolution duality), Lemma 5.10 (discord), Lean `k2_hpow`. Referee these adversarially:

1. Thm 5.8(i): (G_t(x,y))^m = G_{t/m}(x,y) for G_t = e^{-|x-y|^2/(4t)}. Correct? Does the claimed Fourier statement (Hadamard product -> convolution of multipliers, e^{-4 pi^2 t |k|^2} -> e^{-4 pi^2 (t/m)|k|^2}) make sense (check the constant)?
2. Thm 5.8(ii): for the band-limited torus kernel G(j,l) = (1/Z) sum_n e^{-t (2 pi n)^2} e^{2 pi i n (j-l)/N} (eigenvalues (N/Z) w_n), the paper says G^{∘m} has eigenvalues (N^d/Z_m) e^{-(t/m)(2 pi n)^2} with Z_m = sum_n e^{-(t/m)(2 pi n)^2}. Is that exact or approximate? Check the normalization: at m=1 it must reduce to (N/Z)w_n; is the convolution of discrete Gaussians exactly a Gaussian (what about k not divisible by m)? State what error order is honest and whether the paper's "O(e^{-1/(8t)})" is right.
3. Thm 5.9: check the packing bounds (2/r_eps)^d/(2^d v_d) <= n_pack <= (2/r_eps)^d / v_d, the greedy argument, and the product statement v_d/(4 pi t)^d. Check the number in d=1: n_mode ~ sqrt(ln/t)/pi, n_pack = floor(1/r) -> product 1/(2 pi t) = 39.8 at t=0.004; RESULTS prints 33,39,30,38,21. OK?
4. Lemma 5.10: discord D(S|F_l) = H_d(c^m) - H_d(c^{m-l}). Is "measuring S in the pointer basis is optimal" justified (J <= H(F_l) always)? Are the conditional states pure? Check one value: d=2, m=9, l=1: H_2(c^9) - H_2(c^8) = ? (RESULTS says 2.7e-5.)
5. Counts: 73 [OK] (P12 = 27), 15 Lean theorems; does `k2_hpow` say hpow (k2 a) m = k2 (ipow a m) and is ipow the m-th power?
6. Any overclaim in the abstract / 5.7 (e.g. "hypothesis (a) is no longer independent") or in the v4 log.

## Output format (Japanese, 600-1200 characters)
1. 判定: A（問題なし）/ B（修正必須）
2. 重大度順の指摘
3. 正しい点
4. 一行総評
