# Review task: plain-language explainer of the paper (for a non-expert reader)

Read ONLY `paper.md` (the paper, v2.1) and `guide-ja.md` (a Japanese plain-language explainer written for a lay reader) in this directory. No shell commands.

Check the explainer against the paper, in this order:

1. 正確さ: does every number, formula, status tag (既知/証明/Lean/数値/予想) and caveat in the explainer match the paper? Quote mismatches.
2. わかりやすさ: could a non-expert (no quantum mechanics) follow "what is claimed" and "how it was derived"? Name any sentence that only an expert can read, and any metaphor that misleads.
3. 誇張: any place where the explainer sounds more certain than the paper (e.g. presenting the conjecture as a result, or saying "証明" for a numerics-only point).
4. 査読ポイントの説明: are the QC facts (Agy B→B→A; JEV scores; what was wrong in v1 and how it was fixed) consistent with what the paper §11 says?

## Output format (Japanese, 500–1000 characters)
1. 判定: A（このまま渡せる）/ B（直すべき点がある）
2. 直すべき点（重大度順、explainer の該当文を引いて1〜2文）
3. 良い点（1〜2文）
4. 一行総評
