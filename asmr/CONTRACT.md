# CONTRACT — 3セッション分担と受け渡し（ASMR 解説動画）

リポジトリ：`amphibians-o/kushiki-frame`（public, MIT）。素材・台本は `asmr/` 配下。
**単一情報源**：台詞＝`asmr/tts_lines.tsv`、キャラ仕様＝`asmr/characters-chibi.md`、台帳＝`asmr/assets_db.json`、
場面JSON＝`asmr/scripts/kushiki_asmr.json`（下書きあり・79行・6幕・約2,640字）。

## セッション分担（書き込み先を分ける＝衝突しない）

| S | 担当 | 書く場所 | 受け渡す物 |
|---|---|---|---|
| S1（opening＋キャラ） | ちび立ち絵 2体（`miseria`,`noire`）× 表情4（idle/talk/smile/closed）× 2解像度、透過`.mov`、検品リール、相方の名前、OP（タイトルカードは `asmr/title.svg` を流用可） | `asmr/art/` | `art/manifest.json`（各素材の実測：解像度/fps/秒/bbox）、名前の決定、opening の冒頭5項目点検（`opening-promise-gate`） |
| S2（台本・推敲・音声） | 台本の最終化（`tts_lines.tsv` の編集はここだけ）、Agy 状態タグ照合、TTS（行ごと wav）、`pause_after_seconds` 連結、`audio_qc.py`、行尺の確定、2人読みの割り当て | `asmr/script/`（確定TSVコピー）・`asmr/audio/`・`asmr/scripts/kushiki_asmr.json`（audio/durを記入） | 確定 TSV、wav群（48k mono→masterはstereo）、`audio_qc`結果、JSONの `audio`,`dur` |
| S3（読み上げシーンアセット） | 背景（暗色・静）、幕見出しカード6枚、概念図カード（z の1変数／モード同心円／切断セクション）、シーンJSONの `bg`/layers 記入、字幕の見た目 | `asmr/scenes/`・`asmr/scripts/*.json` の scenes 部分 | シーンJSON、カード画像、実測 |
| （推奨・追加）S4 統合・QC・公開前 | `build_yukkuri.py` 系で組立（16:9・1920×1080・30fps）、口パク（`lip_cues.py`＋`talk`素材）、ミックス（-19 LUFS/TP-1.8、環境音-40dB以下）、`prepublish-video-qc-loop`、試聴mp4、`asmr/out/` | `asmr/out/` | 試聴mp4、QC記録、公開は本人承認 |

## 先に固定しておくこと（未決）

1. **相方の名前**（`noire` の表示名）：S1 か S2 の頭で決め、`assets_db.json` と台本に反映。
2. **2人読み**：するなら S2 が `speaker` を `miseria`/`noire` に割り当て、相槌を数行足す（状態タグ照合対象）。
3. **声の実体**：`H:/AIPlanning/voice-model/out/char_samples/` の luna・vivian 参照声 か VOICEVOX 等。規約確認、3行試聴→本番。
4. **尺**：現行 2,643字＋休符98秒 → 0.8倍速で **約12〜15分**。18〜20分にしたいなら S2 で +1,200〜1,800字（例：反証の考え方・用語ミニ辞典・もう一度の復唱）。

## 命名・規格（全セッション共通）

- キャラID：`miseria`／`noire`。幕ID：`01_導入 02_枠組み 03_等角 04_1形式 05_切断 06_おわり`。行ID：`L001–L079`。
- ファイル名：`ASSET_<CHAR>_<ACT>_<EXPR>_<RES>_<DUR>_V001`（例 `ASSET_MISERIA_IDLE_480P_5S_V001`）。
- 解像度 480×854 / 720×1280、キャンバス 1920×1080・30fps、音声は行ごと 48k mono、マスター stereo。
- 透過は qtrle/RGBA `.mov`、縁RGBブリード必須（白ハロー禁止・数値判定）、体高は同一倍率で正規化。
- 書き込み先を横断しない。`tts_lines.tsv` を触るのは S2 だけ（S1/S3 は読むだけ）。
- git：開始時に `git pull`、終了時に自分のフォルダだけ `git add` して commit/push（同じ時刻に複数セッションが push したら pull --rebase）。

## ゲート（順番）

1. **状態タグ照合**（S2、Agy）：撤回(b)(c)は「撤回した」、モデル内定理は「理想化した箱の中では」、色即是空はラベル。
2. **冒頭の約束**（S1、`opening-promise-gate`）：最初の単位で5項目を示す。
3. **音声**：`audio_qc.py`（LUFS/TP/clicks）、行尺と休符の照合。
4. **素材**：アルファ縁（白ハロー）・bbox・体高の数値ゲート。
5. **公開前**：`prepublish-video-qc-loop`（独立サブエージェントQC→直し→再QC）＋本人試聴。
6. **公開**：本人のみ。

## いま在るもの（状態）

- `asmr/tts_lines.tsv`：79行・6幕・2,643字・話者ミゼリア（`speaker`列は未割当）、`voice_status=unapproved`（幕順に整列済み）
- `asmr/characters-chibi.md`：2体のちび仕様・パレット・プロンプト骨
- `asmr/scripts/kushiki_asmr.json`：台本JSONの下書き（audio/dur は空）
- `asmr/assets_db.json`：キャラ台帳の骨（素材未登録、ゲート未）
- `asmr/title.svg`、`asmr/README.md`、`asmr/NEXT_SESSION_PROMPT.md`
- 未着手：画像生成、TTS、シーン、組立、QC
