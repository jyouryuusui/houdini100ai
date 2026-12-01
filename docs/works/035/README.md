# 035 The Tension Garden

![最終作品](../../assets/works/035/final.webp)

## 制作の狙い
放射状に並ぶ曲面膜を、支柱と端点の関係が読める形にする。

- 技術・観察点: 6枚の双曲放物面状の膜を放射配置し、端部を支える柱を制作した。
- この作例から学ぶこと: 張力を思わせる面の張りと、支点から離れた部分の変化を見分けられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Tension Garden。最終: The Tension Garden。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 暗く寂しい周囲。構造維持、均等で自然な補助物
- メッシュ干渉・貫通を回避し美しく配置
- まだメッシュが干渉してめり込む

### 最終のルック判断（AIレビュー記録）
Brightness 102% source, separated sails and color distinction preserved, softer floor shadow and sage continuity. Full-resolution output rechecked, source dimensions exact; no new geometry or framing artifacts.

表示輝度比 1.02（最終／Mantra原版）。最終レンダー実測 8.13 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **482**。Manager 9 / Object 46 / Sop 381 / Driver 4 / Vop 39 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CAM_TENSION_TRUE_CLEARANCE（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/TENSION_SAIL_1_CLOTH（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_1_STRUCTURE（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_1_FOOTINGS（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_2_CLOTH（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_2_STRUCTURE（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_2_FOOTINGS（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_3_CLOTH（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_3_STRUCTURE（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_3_FOOTINGS（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_4_CLOTH（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_4_STRUCTURE（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_4_FOOTINGS（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_5_CLOTH（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_5_STRUCTURE（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_5_FOOTINGS（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_6_CLOTH（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_6_STRUCTURE（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_SAIL_6_FOOTINGS（取込対象） | 2 | stash×1, normal×1 |
| /obj/TENSION_ISOLATED_ACCENT_1（取込対象） | 1 | stash×1 |
| /obj/TENSION_ISOLATED_ACCENT_2（取込対象） | 1 | stash×1 |
| /obj/TENSION_ISOLATED_ACCENT_3（取込対象） | 1 | stash×1 |
| /obj/TENSION_ISOLATED_ACCENT_4（取込対象） | 1 | stash×1 |
| /obj/TENSION_ISOLATED_ACCENT_5（取込対象） | 1 | stash×1 |
| /obj/TENSION_ISOLATED_ACCENT_6（取込対象） | 1 | stash×1 |
| /obj/TENSION_SAGE_CONTINUOUS_GROUND（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 196 | color×43, material×43, xform×37, box×24, polybevel::3.0×24 |
| /obj/TENSION_STUDY（履歴等） | 119 | xform×49, tube×36, box×12, null×5, merge×5 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/REVIEW035_TENSIONCOURT03_ART（履歴等） | 3 | python×2, file×1 |
| /obj/REVIEW035_TENSIONCOURT03_CAM（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/ACCENT035_GEOMETRY（履歴等） | 1 | stash×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| xform | 89 | 配置・回転・スケールの調整 |
| tube | 48 | 円筒・管状形状 |
| material | 47 | 材質割当 |
| color | 46 | 色属性の設定 |
| box | 36 | 基礎プリミティブ |
| stash | 26 | HIP内に保存したジオメトリを再利用 |
| polybevel::3.0 | 24 | エッジを面取りし反射の輪郭を作る |
| normal | 23 | 法線の調整 |
| add | 14 | 点・線の生成／接続 |
| merge | 8 | 複数の構造を合成 |
| null | 7 | ノードのパラメータ・接続先を確認 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| file | 4 | 外部ジオメトリを読み込む |
| python | 2 | Pythonによるカスタム処理 |
| sphere | 1 | 球状形状 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| reverse | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_TENSION_TRUE_CLEARANCE/file1`（file）。外部ジオメトリを読み込む。
- `/obj/TENSION_SAIL_1_CLOTH/MESH` → `/obj/TENSION_SAIL_1_CLOTH/FINISHED_SURFACE`（normal）。法線の調整。
- `(入力なし)` → `/obj/TENSION_ISOLATED_ACCENT_1/MESH`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/TENSION_SAIL_1_CLOTH /obj/TENSION_SAIL_1_STRUCTURE /obj/TENSION_SAIL_1_FOOTINGS /obj/TENSION_SAIL_2_CLOTH /obj/TENSION_SAIL_2_STRUCTURE /obj/TENSION_SAIL_2_FOOTINGS /obj/TENSION_SAIL_3_CLOTH /obj/TENSION_SAIL_3_STRUCTURE /obj/TENSION_SAIL_3_FOOTINGS /obj/TENSION_SAIL_4_CLOTH /obj/TENSION_SAIL_4_STRUCTURE /obj/TENSION_SAIL_4_FOOTINGS /obj/TENSION_SAIL_5_CLOTH /obj/TENSION_SAIL_5_STRUCTURE /obj/TENSION_SAIL_5_FOOTINGS /obj/TENSION_SAIL_6_CLOTH /obj/TENSION_SAIL_6_STRUCTURE /obj/TENSION_SAIL_6_FOOTINGS /obj/TENSION_ISOLATED_ACCENT_1 /obj/TENSION_ISOLATED_ACCENT_2 /obj/TENSION_ISOLATED_ACCENT_3 /obj/TENSION_ISOLATED_ACCENT_4 /obj/TENSION_ISOLATED_ACCENT_5 /obj/TENSION_ISOLATED_ACCENT_6 /obj/TENSION_SAGE_CONTINUOUS_GROUND /obj/TENSION_CLEAR05_L0 /obj/TENSION_CLEAR05_L1 /obj/TENSION_CLEAR05_L2 /obj/CAM_TENSION_TRUE_CLEARANCE`
- Force Objects: `/obj/TENSION_SAIL_1_CLOTH /obj/TENSION_SAIL_1_STRUCTURE /obj/TENSION_SAIL_1_FOOTINGS /obj/TENSION_SAIL_2_CLOTH /obj/TENSION_SAIL_2_STRUCTURE /obj/TENSION_SAIL_2_FOOTINGS /obj/TENSION_SAIL_3_CLOTH /obj/TENSION_SAIL_3_STRUCTURE /obj/TENSION_SAIL_3_FOOTINGS /obj/TENSION_SAIL_4_CLOTH /obj/TENSION_SAIL_4_STRUCTURE /obj/TENSION_SAIL_4_FOOTINGS /obj/TENSION_SAIL_5_CLOTH /obj/TENSION_SAIL_5_STRUCTURE /obj/TENSION_SAIL_5_FOOTINGS /obj/TENSION_SAIL_6_CLOTH /obj/TENSION_SAIL_6_STRUCTURE /obj/TENSION_SAIL_6_FOOTINGS /obj/TENSION_ISOLATED_ACCENT_1 /obj/TENSION_ISOLATED_ACCENT_2 /obj/TENSION_ISOLATED_ACCENT_3 /obj/TENSION_ISOLATED_ACCENT_4 /obj/TENSION_ISOLATED_ACCENT_5 /obj/TENSION_ISOLATED_ACCENT_6 /obj/TENSION_SAGE_CONTINUOUS_GROUND /obj/TENSION_CLEAR05_L0 /obj/TENSION_CLEAR05_L1 /obj/TENSION_CLEAR05_L2 /obj/CAM_TENSION_TRUE_CLEARANCE`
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
- `/mat/TENSION_SATIN_BRONZE`（principledshader::2.0）
- `/mat/REVIEW035_TENSIONCOURT03_FLOOR_MATERIAL`（principledshader::2.0）
- `/mat/ACCENT035_STONE`（principledshader::2.0）
- `/mat/ACCENT035_LEAF`（principledshader::2.0）
- `/mat/ACCENT035_STEM`（principledshader::2.0）
- `/mat/TENSION_SAIL_1_CLOTH_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_1_STRUCTURE_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_1_FOOTINGS_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_2_CLOTH_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_2_STRUCTURE_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_2_FOOTINGS_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_3_CLOTH_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_3_STRUCTURE_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_3_FOOTINGS_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_4_CLOTH_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_4_STRUCTURE_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_4_FOOTINGS_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_5_CLOTH_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_5_STRUCTURE_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_5_FOOTINGS_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_6_CLOTH_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_6_STRUCTURE_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAIL_6_FOOTINGS_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_ISOLATED_ACCENT_1_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_ISOLATED_ACCENT_2_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_ISOLATED_ACCENT_3_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_ISOLATED_ACCENT_4_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_ISOLATED_ACCENT_5_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_ISOLATED_ACCENT_6_MATERIAL`（principledshader::2.0）
- `/mat/TENSION_SAGE_CONTINUOUS_GROUND_MATERIAL`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 23件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001773、平均表示輝度比 0.999979。
配布コピーのUSDステージ検査: PASS（212 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- matte_F1.geo (2,334,279 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
