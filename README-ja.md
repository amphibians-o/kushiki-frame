# 空色フレーム — 作業場（v4: ガウス・プーリング／双対／discord を追加）

`<REPO>/` ・ 未公開 ・ 2026-12-20

## 成果物

| ファイル | 内容 |
|---|---|
| `paper.md` | 英語論文 v4（§5.7–5.9 に定理5.8・5.9・補題5.10 を追加。`paper-v1.md` は初稿） |
| `theory.md` | 日本語の理論メモ v1.1（論文より平易、層構成と式） |
| `verify_shared_form.py` + `RESULTS.txt` | 数値検証 107 アサーション（numpy のみ）・exit 0・107 [OK] / 0 [FAIL] |
| `lean/Kushiki.lean` | Lean 4.37.1・Mathlib なし（`Init.Data.Rat` のみ）・Int 上の 2×2 行列・定理 14 本 |
| `LEAN_BUILD.txt` / `LEAN_AXIOMS.txt` | `lake build` 成功 / 公理は propext・Classical.choice・Quot.sound のみ、sorry なし |
| `review_agy/` | Agy（Gemini）査読: `task.md` と結果 |
| `jev/` | JEV（api.typesafe.ai, jev-latest）QC: `payload.json` / `result.json` / `result_diag.json` |

## 再現

```
cd <REPO>
python3 verify_shared_form.py          # exit 0, 46 [OK]
cd lean && export PATH="$HOME/.elan/bin:$PATH" && lake build    # Build completed
```

## Lean が押さえた範囲（15 定理）

- P8: `dephX4_dephZ`（D_X∘D_Z = tr/2・I を 4 倍表示）, `dephZ_idem`, `fixZ_offdiag`, `dephX4_diag`, `fixZ_fixX_diag`
- P7: `psum_projZ`, `psum_isoX_one`（射影: P(same)=tr ρ）, `psum_isoX_zero`（M=I/2: P(same)=tr ρ/2）
- P6: `coher_comp`, `coherN_pow`（k 断片で off-diagonal が c^k 倍）
- P10: `belief_closed`（n 回更新の重み = (a·L₊^n, b·L₋^n)）
- P2: `dephZ_diag`
- 定理5.4: `k2_eig_plus`, `k2_eig_minus`（2形の重なりカーネル [[1,a],[a,1]] の固有値 1±a）
- 定理5.8: `k2_hpow`（要素ごと m 乗 hpow (k2 a) m = k2 (a^m)）

注：`psum` は Σ tr(ρ M_x²) で定義（自乗）。立方で書くと非射影 POVM の再現確率が食い違う（QC で修正済み）。
Lean が押さえないもの：no-broadcasting・Choi 型の一般定理・エントロピー量・スペクトル次元。

## QC

- **Agy（Gemini）査読 1回目**: `review_agy/task.md` → `agy_result.json`（判定 B。指摘7点: Chernoff 指数の向き、偶数タイ、Lüders 前提、SIC 係数、c^{m−ℓ} の過主張、t・C 落ち、細部）。
- **Agy 2回目**: `review_agy/task2.md` → `agy_result2.json`（判定 B。残り4点: 要旨の旧文、c^8 の誤算、一般 t の式、§3 の bijective）。全て修正 → `paper.md` §11 末尾。
- **JEV**: v1 `jev/result.json`（sound=重大な誤り 0.51 / novelty=過剰 0.62 / ready=早い 0.92）、v2 `jev/result_v2.json`（sound=一部に飛躍 0.41・重大な誤り 0.36、novelty=過剰 0.53、ready=早い 0.88）、原子命題 `jev/result_diag.json`（0.63〜0.92 で真寄り）。
- **Agy 3回目（確認）**: `review_agy/task3.md` → `agy_result3.json`（判定 **A（修正完了）**、残りなし）。
- 査読文の抜き出し: `review_agy/review_v1.md` / `review_v2.md` / `review_v3.md`。
- 反映の全記録: `paper.md` §11。
- 最終状態: 数値 29 [OK] / 0 [FAIL]、Lean 12 定理・sorry なし、Agy A、JEV 「一部に飛躍」（重大な誤り 0.36・健全 0.23）、JEV 「ready=早い 0.88」＝ 予想のカットオフ導出が最大の穴。

## 未解決（正直な残り）

1. 因子分解 (H_S⊗H_E) を (代数, ρ, H) から導けない（§4.5 は 1 例）。
2. 冗長度−解像度予想（N_cells ≍ C (mD/t)^{d_s/2}、D(½‖p_e)=−ln c）のカットオフ ε=e^{−mD} が未導出。
3. CSP の変分形 Π*=argmax[Σ_k I(S:f_k(Π))−λ|Π|] は未検証。
4. 結論はほぼ単一モデル（cq 対称状態・m=9）。


## v3.1 の中身（予想の解消）

- **定理5.2**（閉形式）: I(S:F_ℓ) = H_d(c^m)+H_d(c^ℓ)−H_d(c^{m−ℓ})（対称等角モデル M(d,m,c)）。証明は3スペクトル。数値 5e−14。
- **定理5.3**: 不足分の展開（A₂, A₃ の2次＋3次）と閾値則 ℓ* = ℓ_c + O(1)、R_δ ≈ 2mD/ln[…]。切り上げ ⌈ℓ_c⌉ は反例あり。
- **定理5.4**: D(½‖p_e) = −ln c、要素ごとの重なり c^m = e^{−mD}（固有値カットオフの導出ではないと明記）。
- **定理5.5・系5.6**: トーラス熱核の仮定の下で N_cells = v_{d_s}(mD/t)^{d_s/2}+O((mD/t)^{(d_s−1)/2})。
- **予想5.7（残余）**: (a) 幾何カーネルが熱核型 (b) 共通 D=D(½‖p_e) (c) 固有値の切れ目 e^{−mD}（(c) は未証明の橋）。

## QC（v3 系）

- Agy 査読 v3 → **B**（3点: d と d_s の混同・3次項欠落と切り上げ反例・スクリプトの m=3 バグ＋数値誤記）→ 全修正 → v3.1 → **A（修正完了）**（残りは履歴表の表記のみ→修正済）。
- JEV（定理別）: thm5.2 0.83 / thm5.3 0.65 / thm5.4 0.93 / thm5.5 0.72 / honest 0.84 / new 0.50。


## v4 の中身

- **定理5.8**（ガウス・プーリング）: (G_t(x,y))^m = G_{t/m}(x,y)。帯域制限で固有値 ≃ (N^d/Z_m)e^{−(t/m)(2πn)²}（エイリアス＋帯域まで）。数値 1e−15 一致（離散ガウス畳み込み 1.1e−13(m=2)・4.4e−16(m≥3)）、カウント 17/35/51。※幾何は m=1 で仮定のまま、ε=e^{−mD} を併課すると m^d で系5.6 と不整合（v4.1 で明記）。
- **定理5.9**（解像度の双対）: r_ε≤1 で (4πt)^{−d} ≤ モード数×パッキング数 ≤ (2πt)^{−d}（ε に依らない）。数値 33/39/30/38/21 ∈ [19.9,39.8]。
- **補題5.10**（discord、S 側測定）: D(F_ℓ|S)=H_d(c^m)−H_d(c^{m−ℓ})。逆向き D(S|F_ℓ)≤0.177（別物）。数値 1e−12 一致。
- 残り: 予想5.7 の (b)(c)、因子分解、変分形。JEV: thm5.8(i) 0.85 / thm5.8(ii) 0.48 / thm5.9 0.72 / lem5.10 0.76 / honest 0.45。

- v4.1: Agy 査読（v4→B: discord の向き逆転・定理5.9 の v_d 誤記と適用域・定理5.8 の近似と誤差項・(a)解消の誇張）→ 全修正。v4.1 確認パスは `review_agy/agy_result11.json`。
- v5.1: 定理5.11（解像度の1形式: z=m(u+a_m)、a_m=a_1−(d/2)ln m+O(1)、残存集合={t|2πn|²≤z}、輸送則、フレーム辞書）。分岐は fork として記録（(c) は採用せず）。Agy v5 パス B→修正、JEV: i 0.77 / ii 0.88 / iv 0.84 / honest 0.52。P13=19。
- v4.2: Agy 再確認（B: 不等号の向き・未収録数値・§9 残存・(c) 誤記）→ すべて修正。Agy 確認結果は `review_agy/agy_result12.json`。
- v6: 定理5.12（しきい値＝セクション v(m)、見かけの次元 d_s^app=2dlnN/dlnm=d(1+dlnv/dlnm)、一定 d_s ⟺ v∝m^{(d_s−d)/d}、d_s^app=d ⟺ v=const）。P14=10、計107 [OK]。JEV: i 0.93 / ii 0.83 / iii 0.69 / honest 0.55。
- v7.1: 本論を組み立て直し（§1 = 議論 S1–S5＋主結果表＋主張しないこと＋ロードマップ、§5 読み方ガイド、要旨を主張先頭に）。予想5.7 の (c) 撤回。Agy 最終 A。数値107 [OK]・Lean 15 のまま。旧版 paper-v6.md。
- v7.3: メタ監査（敵対的・パッケージのみ）→ タイトルを "The Kūshiki Frame: shared form, the resolution 1-form, and cutoff sections" に変更、要旨を ~235 語に書き直し（簿記→(i) 観測者なし枠→(ii) 理想化解像度幾何＋未解決リスト＋ラベル明記）、Plain description 追加。JEV: title-over 0.71→0.80、abs-over 0.83→0.75。ラベルなし代替題（Redundancy and Cutoff Sections in Idealised Quantum Darwinism / Resolution 1-Forms and Cutoff Sections for Gaussian Kernels）を §11 に記録。
- v8.1: 予想(b)(c)撤回後の再確認: 依存表、Cor 5.6 を η 書き直し（N=v_{d_s}(m ln(1/η)/t)^{d_s/2}、D は出ない。D 形は特殊化でないと明記）、§1 表/§5.6 反証/§10.7 を η 化、文献再読（Korbicz Quantum 5 571; Chisholm–Innocenti–Palma Quantum 7 1074; Le–Olaya-Castro PRL 122 010403; Blume-Kohout–Zurek PRL 101 240405; Zhu et al. 2504.00781; Ryan et al. 2011.13385; Don et al. 2610.07568; Benedetti–Henson 0911.0401; Calcagni–Eichhorn–Saueressig 1304.7247）。Agy v8 B→修正（v8.1）。120 [OK]・Lean 15。
