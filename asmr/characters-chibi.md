# ASMR キャラ・ちび（ゆっくり動画風）デザイン仕様 v1

対象：`asmr/tts_lines.tsv`（語り＝ミゼリア）。二人で読む場合は `speaker` 列に2人目を混ぜる。
答え：**別セッション推奨**——画像生成（課金）・透過切り出し・TTS・本編組立は `yukkuri-chibi-video` スキルの工程が長く、
素材フォルダ（`H:/AIPlanning/軌道水族館/…/10_ゆっくり動画/`）と同じ台詞JSON/pipeline を使うため。
このセッションでは仕様だけ固定した（下記）。

## 共通のちび規約（ゆっくり動画風）

- 2頭身（頭:体 ≒ 1:1）。頭頂余白 8%、足元 2% 切り。正面立ち、腕は体側に小さく、指は描かない。
- 顔：大きな楕円の目（ハイライト2点）、鼻なし、口は小さい（idle=閉じ／talk=小さく開き）。
- 線は 2〜3px の暗色（#14101c / #0b0b0f）、塗りはセル＋1段影。3D・写実の質感は出さない。
- 表情差分は 4 種：`idle` `talk`（口開き）`smile`（目を弧に）`closed`（目を閉じる／寝落ち演出）。
- 480p（縦 480×854）と 720p（720×1280）が基本枠。無音5秒・口パク有無で 1 本ずつ。
- 命名：`ASSET_<NAME>_<ACT>_480P_5S_V001`（既存 assets_db.json の命名に合わせる）。

## 1. ミゼリア・ラクリマ（MISERIA LACRIMA）＝語り

- 出典：黒翼教団・静寂の輪／下級祈とう師（メカニカル・オカルト）／18 歳・166cm／機械神アズクレアとの契約。
- ちび化の要点：**フードを頭にかぶったまま**、紫の光る片目レンズの機械環（ハロー）を頭上に小さく浮かせる。
  背の大円盤（機械環）は**小さな円を背中に1つ**だけ残す（細部は落とす）。両手に小さなオーブ（通常時・小さい球）。
- パレット：黒紫 #2a1a44／紫 #5a2d8c／淡白 #f2eef7／金 #c9a34e／発光紫 #a35bff。
- 服：黒紫のケープ＋白の前垂れ＋金の縁取りを3本だけの線に圧縮。
- 表情：`idle`＝静かな無表情／`smile`＝口角だけ上げる／`closed`＝目を閉じる（寝落ち用に必ず）／`talk`。
- 読み：ミゼリア。

## 2. 黒衣の祈祷師（名前は本人が与える）＝相方

- 出典：黒髪ロングのポニーテール、黒のドレス、白い襟とカフス、白百合のブローチ、胸元の細いリボン、赤い唇。
- ちび化の要点：**ポニーテールを1本のはっきりした帯**に、**白百合ブローチを小さい白の5弁**に。
  スリット＋ハイヒールは 2頭身では「黒い靴」に簡略化。手袋は黒、袖口だけ白。
- パレット：黒 #0b0b0f／白 #f4f4f0／肌 #f3e2dc／唇 #a3123a／髪 #0a0a0c／百合 #fbfbf6。
- 表情：`idle` `talk` `smile` `closed`。`smile` は淡く（口角だけ）。
- 配置：左＝ミゼリア、右＝相方（ゆっくり動画の定位置）。高さは同じに揃える（同じ倍率で正規化）。
- 読み：名前が決まったら `speaker` に追加（仮に **セレス** と呼ぶなら後で一括置換）。

## 生成プロンプト（共通の骨）

"Chibi 2-head proportion anime illustration, full body front standing, simple cel shading, thick dark outline,
no fingers, big eyes with 2 highlights, no nose, small mouth; [キャラ固有]; plain soft background (transparent-friendly),
centered, feet at bottom margin; 480x854, clean silhouette, no text, no watermark"
→ キャラ固有に：ミゼリア = "tattered dark-purple hooded cloak, small floating mechanical halo ring with purple lens,
tiny glowing orb in hands, gold trim lines, white tabard" ／ 相方 = "black floor-length gown with white collar and cuffs,
black gloves, white lily brooch at left lapel, high black ponytail ribbon, red lips, black pointed shoes".
（透過は生成後に `yukkuri-chibi-video` のアルファ経路：`alpha_mov_job.py` → 縁RGBブリード。白ハローは数値で判定。）

## 残り（次セッション）

1. 2 体 × 4 表情 × 2 解像度の生成（`sjinn-generation` / `cloud-media-generation`、課金前に本人承認）。
2. `prepare_alpha.py` 相当で透過・bbox 台帳、体高の正規化。
3. TTS（`asmr/tts_lines.tsv` の text → 行ごと wav、`pause_after_seconds` 連結）。
4. `build_yukkuri.py` 系で 16:9 に組む（台詞 JSON は `scripts/*.json` 形式へ変換）。
