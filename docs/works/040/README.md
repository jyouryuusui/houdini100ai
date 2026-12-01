# 040 Gyroscope Rescue Station

![最終作品](../../assets/works/040/final.webp)

## 制作の狙い
角度の異なるリングで発光する核を囲み、ジャイロの軸を見せる。

- 技術・観察点: 異なる角度の5つのジンバルリング、発光核、支持台を持つジャイロ装置を制作した。
- この作例から学ぶこと: 回転する枠の重なりから、軸の違いと方向感覚を読み分けられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Gyroscope Rescue Station。最終: Gyroscope Rescue Station。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Brightness near source, silver and gold rings legible and cyan center bright. Field more uniform than original but no major geometry or material regression. Full-resolution output rechecked, source dimensions exact; no new geometry or framing artifacts.

表示輝度比 1.03（最終／Mantra原版）。最終レンダー実測 6.94 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **255**。Manager 9 / Object 23 / Sop 203 / Driver 4 / Vop 13 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/INDIGO060_GYRO（取込対象） | 8 | null×2, object_merge×1, reverse×1, normal×1, material×1 |
| /obj/PREM040_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/PREM040_BG（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 167 | color×35, material×35, xform×34, box×22, polybevel::3.0×22 |
| /obj/GYRO_STUDY（履歴等） | 6 | null×2, object_merge×1, reverse×1, normal×1, material×1 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/INDIGO060_CAM（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/INDIGO060_STAGE（履歴等） | 1 | python×1 |
| /obj/INDIGO060_SKY（履歴等） | 1 | python×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 38 | 材質割当 |
| xform | 37 | 配置・回転・スケールの調整 |
| color | 35 | 色属性の設定 |
| box | 22 | 基礎プリミティブ |
| polybevel::3.0 | 22 | エッジを面取りし反射の輪郭を作る |
| add | 8 | 点・線の生成／接続 |
| torus | 7 | 環状形状 |
| null | 6 | ノードのパラメータ・接続先を確認 |
| tube | 4 | 円筒・管状形状 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| file | 4 | 外部ジオメトリを読み込む |
| merge | 3 | 複数の構造を合成 |
| normal | 3 | 法線の調整 |
| python | 3 | Pythonによるカスタム処理 |
| sphere | 2 | 球状形状 |
| object_merge | 2 | ノードのパラメータ・接続先を確認 |
| reverse | 2 | ノードのパラメータ・接続先を確認 |
| stash | 1 | HIP内に保存したジオメトリを再利用 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/INDIGO060_GYRO/FROZEN_SATIN_F1`（file）。外部ジオメトリを読み込む。
- `/obj/INDIGO060_GYRO/FIX_ONLY_GROUND_FACES` → `/obj/INDIGO060_GYRO/FIX_ONLY_GROUND_NORMALS`（normal）。法線の調整。
- `/obj/INDIGO060_GYRO/FROZEN_SATIN_F1` → `/obj/INDIGO060_GYRO/ONLY_RINGS_AND_CORE`（python）。Pythonによるカスタム処理。
- `(入力なし)` → `/obj/PREM040_BG/SURFACE`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/INDIGO060_GYRO /obj/PREM040_BG /obj/PREM040_KEY /obj/PREM040_FILL /obj/PREM040_RIM /obj/PREM040_CAM`
- Force Objects: `/obj/INDIGO060_GYRO /obj/PREM040_BG /obj/PREM040_KEY /obj/PREM040_FILL /obj/PREM040_RIM /obj/PREM040_CAM`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/BANK_STONE`（principledshader::2.0）
- `/mat/BANK_METAL`（principledshader::2.0）
- `/mat/BANK_GOLD`（principledshader::2.0）
- `/mat/BANK_CERAMIC`（principledshader::2.0）
- `/mat/BANK_ORGANIC`（principledshader::2.0）
- `/mat/BANK_WATER`（principledshader::2.0）
- `/mat/BANK_WARM`（principledshader::2.0）
- `/mat/BANK_COLD`（principledshader::2.0）
- `/mat/BANK_SKY`（principledshader::2.0）
- `/mat/GYRO_SATIN_ALLOY`（principledshader::2.0）
- `/mat/INDIGO060_DARK`（principledshader::2.0）
- `/mat/INDIGO060_FAR`（principledshader::2.0）
- `/mat/PREM040_BACKDROP`（principledshader::2.0）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 1。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 4件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000387、平均表示輝度比 0.999992。
配布コピーのUSDステージ検査: PASS（43 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- candidate.geo (1,947,046 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
