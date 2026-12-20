1. **判定: B（修正必須）**

対象: [paper.md](file:///<REPO>/review_agy/paper.md) / [verify_shared_form.py](file:///<REPO>/review_agy/verify_shared_form.py) / [RESULTS.txt](file:///<REPO>/review_agy/RESULTS.txt) / [Kushiki.lean](file:///<REPO>/review_agy/Kushiki.lean) / [LEAN_AXIOMS.txt](file:///<REPO>/review_agy/LEAN_AXIOMS.txt)

2. **重大度順の指摘**
- **Lemma 5.10（discord 向き逆転）**: S 測定で条件状態 |φ_s^{⊗ℓ}⟩ が純粋となり J≤H(F_ℓ) を飽和する論証は正当だが、計算量は S 測定の D(F_ℓ|S) であり D(S|F_ℓ)（F_ℓ 測定）ではない。d=2, m=9, ℓ=1 で後者は約 0.18 bit と 2.7×10⁻⁵ から数千倍乖離する。
- **Thm 5.9（v_d 誤記・適用域欠落）**: (i)(ii) の積で v_d は相殺し [1/(4πt)^d, 1/(2πt)^d]。v_d/(4πt)^d は誤り（d=1 のみ v₁=2 で偶然 1/(2πt)）。上界は r_ε≤1 を要し、ε→0 で n_pack=1・積発散となるため 4π²t≪ln(1/ε)≪1/(4t) の明記が必須（t=0.004, ε=10⁻⁸ は既に r_ε=0.543>0.5、コードも ε=10⁻²,10⁻⁸ を除外）。
- **Thm 5.8（近似明記・誤差と定数落ち）**: (ii) は m=1 で (N^d/Z)w_n に一致するが、m≥2 では k≢0 (mod m) で厳密にならず近似のみ。空間折返し誤差は O(m e^{-(m-1)/(4mt)})（m=2 最悪 O(e^{-1/(8t)})、検証は m=1,4,9 のみ）。有限 N の周波数折返し誤差 O(e^{-π²N²t/m}) も欠落し、N=32, m=4 の 899 vs 895（Nyquist 4 モード倍増）の原因。証明の畳み込み係数 1/N^{m-1} と (i) の定数 (4πt)^{d/2}↦(4πt/m)^{d/2} も欠落。
- **誇張（Abstract/§5.7/v4 log）**: 「pooling が幾何を生み仮定(a)が独立でなくなる」は過大。m=1 で既にガウス核 G_t を仮定しており t↦t/m の再スケールに過ぎない（ε=e^{-mD} 併用で m^d となり Cor 5.6 の m^{d/2} と不整合）。`k2_hpow` も Thm 5.8 より 5.4 相当。

3. **正しい点**
- Thm 5.8(i) の (G_t)^m = G_{t/m} と指数則、Thm 5.9 の貪欲下界と d=1 数値（33, 39, 30, 38, 21 vs 39.8）。
- d=2, m=9, ℓ=1 で H₂(c⁹)−H₂(c⁸) ≈ (c¹⁶−c¹⁸)/(2ln2) = 2.69×10⁻⁵（RESULTS の 2.7e-5 と一致）。
- 73 `[OK]`（P12=27）、Lean 15 定理（標準公理のみ・sorry 無し）、`k2_hpow`（`hpow (k2 a) m = k2 (ipow a m)`）と `ipow` 定義。

4. **一行総評**
数値・Lean 集計は正確だが、discord の向き逆転、Thm 5.9 の v_d 誤記・適用域欠落、Thm 5.8(ii) の O(e^{-π²N²t/m}) 欠落、仮定(a)解消の誇張は要修正。
