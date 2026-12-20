# 依頼：寝落ち用 解説ASMR動画（ちび・ゆっくり動画風）の制作を始める

このセッションの目的は、`H:/AIPlanning/research/shared-form-spectral/` の論文「空色フレーム v8.3」の
一般向け解説を、ちび立ち絵＋ゆっくり動画のパイプラインで、寝落ち用のASMR読み上げ動画（15分前後・16:9）にすることです。

## 最初に読むもの（この順）
1. スキル `yukkuri-chibi-video`（工程・落とし穴・命名・検品リール）
2. `asmr/tts_lines.tsv`（台本：79行・6幕・話者ミゼリア・`pause_after_seconds`・`caption`）
3. `asmr/characters-chibi.md`（ちび仕様：2キャラ・パレット・表情4種・生成プロンプト骨・命名）
4. `asmr/README.md`（台本の根拠と照合ゲート3点）
5. `paper.md` の Abstract / §1「Thesis (scoped)」/ §5.11–5.12 / §9（台本の主張と一致させる）
6. 既存の作業場：`H:/AIPlanning/軌道水族館/統合SF企画01/船体設計01/10分作品01/10_ゆっくり動画/`
   （`scripts/demo01.json` の書式、`build_yukkuri.py`、`prepare_alpha.py`、`work/alpha_asset/`）。
   新素材はここに混ぜず、`shared-form-spectral/asmr/` 配下に置き、台帳に実測を記録する。

## 制約（必ず守る）
- **課金前に見積り→本人承認**。画像生成は 2キャラ×4表情×2解像度の本数と CR を先に出し、Sjinn Unlimited 優先
  （Higgsfield は予算承認時のみ）。WS のサービス起動/停止は本人の管理パネル操作（勝手に触らない）。
- **台本は論文 v8.3 の状態に一致**：撤回した予想 (b)(c) は「撤回した」と明言、モデル内の定理は「理想化した箱の中では」、
  「色即是空／空即是色」はラベル。台本に無い主張を足さない。
- **寝落ち用**：0.8倍速基準、突発音なし、リミッタ、行ごと -19 LUFS・TP -1.8 目安、環境音は -40dB 以下の薄い空気。
- **透過素材**：白ハロー禁止（縁RGBブリード、数値で判定）。2体は同じ倍率で体高を正規化。素材は台帳に記録。
- 投稿・公開は本人の承認のみ。リポジトリは public・MIT（`amphibians-o/kushiki-frame`、main）。

## 手順（この順で）
0. **未決3点を先に確認**：相方（黒衣の祈祷師）の名前／2人読みにするか（ミゼリア語り＋相方の相槌）／
   声の実体（`H:/AIPlanning/voice-model/out/char_samples/` の luna・vivian 参照声 か VOICEVOX 等のローカルTTS）。
1. 画像生成の見積り → 承認 → ちび立ち絵 2体×4表情（idle/talk/smile/closed）×480p/720p。
2. 透過 `.mov`（qtrle/RGBA）→ 縁RGBブリード → bbox 台帳 → 体高の正規化 → 検品リール1本（mp4）を本人に提示。
3. TTS：`tts_lines.tsv` の `text` を行ごと wav に（台本は読み下し済み、記号を読まない）。
   `pause_after_seconds` で連結し、`audio_qc.py` で gate。
4. 台本 JSON（`scripts/*.json` 形式：`chars` `bg` `chars_per_sec` `lines[speaker,text,act,dur,audio]`）へ変換。
   16:9（1920×1080）・暗色背景・`asmr/title.svg` をタイトルに。
5. `build_yukkuri.py` 系で組立 → 試聴用 mp4 → 状態タグ照合（Agy 監査1回）→ 本人承認 → 公開。
6. 完了後：`asmr/` に成果物・台帳・実測（解像度/fps/秒/バイト）を記録し、`git commit` / `git push`。

## 最初に返すこと
- 未決3点への選択肢と推奨（1行ずつ）
- 画像生成の見積り表（本数・CR）
- 実行順と承認ポイント

（このファイルは `asmr/NEXT_SESSION_PROMPT.md`。同じ内容を新セッションの最初のメッセージに貼れば開始できる。）
