# 020 Blue Fault Cathedral

![最終作品](../../assets/works/020/final.webp)

## 制作の狙い
青い結晶壁の間を通る水路と飛び石で、谷の奥へ視線を導く。

- 技術・観察点: 青い結晶壁に挟まれた水路と飛び石を制作。谷の内部へ視線を導く配置にした。
- この作例から学ぶこと: 断層の青い空間を、自然の裂け目でありながら建築のようにも見せられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Blue Fault Cathedral。最終: Blue Fault Cathedral。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 岩と地面の境界・ポリゴンエッジを隠すほど岩スキャッターとアラインを増やす
- 川が直線、船が立方体

### 最終のルック判断（AIレビュー記録）
Meandering river, both hulls, sculpted rock strata and scattered ground details retained; stronger dark field and cool cliffs. Black far backdrop deliberate, not clipping or exposed edge.

表示輝度比 0.84（最終／Mantra原版）。最終レンダー実測 13.55 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **357**。Manager 9 / Object 29 / Sop 293 / Driver 6 / Vop 17 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CAM_MEANDERING_GORGE（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/FAULT_MEANDER_AUTHORED_ROCKS（取込対象） | 2 | stash×1, normal×1 |
| /obj/FAULT_MEANDER_AUTHORED_TALUS（取込対象） | 2 | stash×1, normal×1 |
| /obj/FAULT_SCULPTED_WOODEN_HULLS（取込対象） | 2 | stash×1, normal×1 |
| /obj/FAULT_HULL_INTERIORS_AND_SEATS（取込対象） | 2 | stash×1, normal×1 |
| /obj/FAULT_HULL_GUNWALES（取込対象） | 2 | stash×1, normal×1 |
| /obj/FAULT_SEAMLESS_DARK_VALLEY（取込対象） | 1 | stash×1 |
| /obj/FAULT_MEANDERING_BLUE_RIVER（取込対象） | 1 | stash×1 |
| /obj/FAULT_ORGANIC_RIVERBANK（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 245 | color×61, material×61, add×33, xform×29, box×28 |
| /obj/FAULT_STUDY（履歴等） | 9 | object_merge×1, blast×1, add×1, color×1, material×1 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_FAULT_GLACIALFISSURE02（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FAULT_GLACIALFISSURE02（履歴等） | 2 | object_merge×1, python×1 |
| /obj/FAULT_ROCK_STRATA_MULTISCALE（履歴等） | 2 | stash×1, normal×1 |
| /obj/FAULT_GLACIAL_SWEEP02（履歴等） | 1 | python×1 |
| /obj/GLACIAL_FRACTURE_TALUS（履歴等） | 1 | stash×1 |
| /obj/FAULT_WATER_AND_STEPPING_STONES_ONLY（履歴等） | 1 | stash×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 63 | 材質割当 |
| color | 62 | 色属性の設定 |
| add | 41 | 点・線の生成／接続 |
| xform | 33 | 配置・回転・スケールの調整 |
| box | 28 | 基礎プリミティブ |
| polybevel::3.0 | 27 | エッジを面取りし反射の輪郭を作る |
| stash | 11 | HIP内に保存したジオメトリを再利用 |
| normal | 8 | 法線の調整 |
| merge | 4 | 複数の構造を合成 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| null | 3 | ノードのパラメータ・接続先を確認 |
| file | 3 | 外部ジオメトリを読み込む |
| object_merge | 2 | ノードのパラメータ・接続先を確認 |
| python | 2 | Pythonによるカスタム処理 |
| sphere | 1 | 球状形状 |
| blast | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_MEANDERING_GORGE/file1`（file）。外部ジオメトリを読み込む。
- `/obj/FAULT_HULL_GUNWALES/MESH` → `/obj/FAULT_HULL_GUNWALES/HULL_SURFACE_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/FAULT_HULL_GUNWALES/MESH`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/FAULT_MEANDER_AUTHORED_ROCKS /obj/FAULT_MEANDER_AUTHORED_TALUS /obj/FAULT_MEANDERING_BLUE_RIVER /obj/FAULT_ORGANIC_RIVERBANK /obj/FAULT_SEAMLESS_DARK_VALLEY /obj/FAULT_SCULPTED_WOODEN_HULLS /obj/FAULT_HULL_INTERIORS_AND_SEATS /obj/FAULT_HULL_GUNWALES /obj/FAULT_GLACIAL_KEY02 /obj/FAULT_GLACIAL_FILL02 /obj/FAULT_GLACIAL_RIM02 /obj/CAM_MEANDERING_GORGE`
- Force Objects: `/obj/FAULT_MEANDER_AUTHORED_ROCKS /obj/FAULT_MEANDER_AUTHORED_TALUS /obj/FAULT_MEANDERING_BLUE_RIVER /obj/FAULT_ORGANIC_RIVERBANK /obj/FAULT_SEAMLESS_DARK_VALLEY /obj/FAULT_SCULPTED_WOODEN_HULLS /obj/FAULT_HULL_INTERIORS_AND_SEATS /obj/FAULT_HULL_GUNWALES /obj/FAULT_GLACIAL_KEY02 /obj/FAULT_GLACIAL_FILL02 /obj/FAULT_GLACIAL_RIM02 /obj/CAM_MEANDERING_GORGE`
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
- `/mat/FRACTURED_SLATE_AND_ICE`（principledshader::2.0）
- `/mat/FAULT_ROCK_STRATA_MULTISCALE_MATERIAL`（principledshader::2.0）
- `/mat/FAULT_SEAMLESS_DARK_VALLEY_MATERIAL`（principledshader::2.0）
- `/mat/FAULT_MEANDERING_BLUE_RIVER_MATERIAL`（principledshader::2.0）
- `/mat/FAULT_ORGANIC_RIVERBANK_MATERIAL`（principledshader::2.0）
- `/mat/FAULT_SCULPTED_WOODEN_HULLS_MATERIAL`（principledshader::2.0）
- `/mat/FAULT_HULL_INTERIORS_AND_SEATS_MATERIAL`（principledshader::2.0）
- `/mat/FAULT_HULL_GUNWALES_MATERIAL`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 32件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001927、平均表示輝度比 0.999979。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
