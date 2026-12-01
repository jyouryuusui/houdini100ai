# 034 Metal Tide Observatory

![最終作品](../../assets/works/034/final.webp)

## 制作の狙い
金属帯を高さの違う波として並べ、硬い材のうねりを見せる。

- 技術・観察点: 22枚の金属帯を異なる高さの波として並べ、観測柱を添えた。
- この作例から学ぶこと: 布のようにうねる面を金属のようにも見せるとき、素材感はどの要素で変わるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Metal Tide Observatory。最終: Metal Tide Observatory。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- メインほぼ維持。黒い余白に小さなアクセント

### 最終のルック判断（AIレビュー記録）
Exact source luminance, smoother ribbon saddle and richer metal specular roll; base plate visible.

表示輝度比 1.00（最終／Mantra原版）。最終レンダー実測 7.70 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **289**。Manager 9 / Object 19 / Sop 240 / Driver 3 / Vop 15 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/REVIEW034_SATINWAVE02_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/REVIEW034_SATINWAVE02_ART（取込対象） | 2 | file×1, python×1 |
| /obj/REVIEW034_SATINWAVE02_FLOOR（取込対象） | 1 | python×1 |
| /obj/ACCENT034_GEOMETRY（取込対象） | 1 | stash×1 |
| /obj/ACCENT034_GRADIENT（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 210 | color×51, material×51, xform×27, box×24, polybevel::3.0×24 |
| /obj/TIDE_STUDY（履歴等） | 9 | null×3, normal×2, object_merge×1, reverse×1, polyextrude::2.0×1 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 53 | 材質割当 |
| color | 51 | 色属性の設定 |
| add | 29 | 点・線の生成／接続 |
| xform | 29 | 配置・回転・スケールの調整 |
| box | 24 | 基礎プリミティブ |
| polybevel::3.0 | 24 | エッジを面取りし反射の輪郭を作る |
| null | 5 | ノードのパラメータ・接続先を確認 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| sphere | 3 | 球状形状 |
| merge | 3 | 複数の構造を合成 |
| normal | 3 | 法線の調整 |
| file | 3 | 外部ジオメトリを読み込む |
| tube | 2 | 円筒・管状形状 |
| python | 2 | Pythonによるカスタム処理 |
| stash | 2 | HIP内に保存したジオメトリを再利用 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| reverse | 1 | ノードのパラメータ・接続先を確認 |
| polyextrude::2.0 | 1 | 面から厚みや立体を形成 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/REVIEW034_SATINWAVE02_ART/FROZEN_ARCHIVE_F1`（file）。外部ジオメトリを読み込む。
- `/obj/REVIEW034_SATINWAVE02_ART/FROZEN_ARCHIVE_F1` → `/obj/REVIEW034_SATINWAVE02_ART/PRESERVE_AUTHORED_HERO`（python）。Pythonによるカスタム処理。
- `(入力なし)` → `/obj/ACCENT034_GEOMETRY/SCATTERED_ART_ACCENTS`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/REVIEW034_SATINWAVE02_ART /obj/REVIEW034_SATINWAVE02_FLOOR /obj/ACCENT034_GEOMETRY /obj/ACCENT034_GRADIENT /obj/REVIEW034_SATINWAVE02_L1 /obj/REVIEW034_SATINWAVE02_L2 /obj/REVIEW034_SATINWAVE02_L3 /obj/REVIEW034_SATINWAVE02_CAM`
- Force Objects: `/obj/REVIEW034_SATINWAVE02_ART /obj/REVIEW034_SATINWAVE02_FLOOR /obj/ACCENT034_GEOMETRY /obj/ACCENT034_GRADIENT /obj/REVIEW034_SATINWAVE02_L1 /obj/REVIEW034_SATINWAVE02_L2 /obj/REVIEW034_SATINWAVE02_L3 /obj/REVIEW034_SATINWAVE02_CAM`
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
- `/mat/TIDE_SATIN_BLUE`（principledshader::2.0）
- `/mat/REVIEW034_SATINWAVE02_FLOOR_MATERIAL`（principledshader::2.0）
- `/mat/ACCENT034_BRASS`（principledshader::2.0）
- `/mat/ACCENT034_DARK`（principledshader::2.0）
- `/mat/ACCENT034_IVORY`（principledshader::2.0）
- `/mat/ACCENT034_FIELD_MAT`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 3件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001056、平均表示輝度比 1.000001。
配布コピーのUSDステージ検査: PASS（60 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- satin_F1.geo (2,862,423 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
