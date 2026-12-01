# 089 Chromatic Interference

![最終作品](../../assets/works/089/final.webp)

## 制作の狙い
街路の地殻変動から色彩の抽象表現へ転換する。

- 技術・観察点: 色を分離した波形と夕暮れの背景。
- この作例から学ぶこと: 主役・題材を見直した後の表現を比較する。
- 根拠の範囲: 最終作品の題材とレビューに基づく編集上の解説

## 初稿から最終へ
初稿: The Tectonic Street。最終: Chromatic Interference。作品番号で対応付けています。

題材変更があるため、同一形状のレンダラー比較ではありません。

### 人間からの主な指示（制作記録の要約）
- テーマと表現意図不明、再設計か驚く抽象美術

### 最終のルック判断（AIレビュー記録）
Color-separated wave restored, clean silhouette, dusk backdrop.

表示輝度比 0.92（最終／Mantra原版）。最終レンダー実測 6.30 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **493**。Manager 9 / Object 27 / Sop 431 / Driver 3 / Vop 20 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CAM_CHROMATIC_INTERFERENCE（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/INTERFERENCE_LAPIS_TIDAL_LAMELLAE（取込対象） | 2 | stash×1, normal×1 |
| /obj/INTERFERENCE_GOLD_LAMELLAE（取込対象） | 2 | stash×1, normal×1 |
| /obj/INTERFERENCE_SPECTRAL_VOID（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 400 | color×81, material×81, xform×71, box×70, polybevel::3.0×42 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/REVIEW089_CITYSLICE02_CAM（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/REVIEW089_CITYSLICE02_HERO（履歴等） | 2 | object_merge×1, normal×1 |
| /obj/REVIEW089_CITYSLICE02_ASPHALT（履歴等） | 1 | python×1 |
| /obj/REVIEW089_CITYSLICE02_ARCHITECTURE（履歴等） | 1 | python×1 |
| /obj/REVIEW089_CITYSLICE02_WINDOW（履歴等） | 1 | python×1 |
| /obj/REVIEW089_CITYSLICE02_CURB（履歴等） | 1 | python×1 |
| /obj/REVIEW089_CITYSLICE02_FAULT（履歴等） | 1 | python×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 82 | 材質割当 |
| color | 81 | 色属性の設定 |
| xform | 74 | 配置・回転・スケールの調整 |
| box | 70 | 基礎プリミティブ |
| polybevel::3.0 | 42 | エッジを面取りし反射の輪郭を作る |
| attribwrangle | 28 | VEXによる属性・形状処理 |
| add | 18 | 点・線の生成／接続 |
| polywire | 10 | ノードのパラメータ・接続先を確認 |
| python | 5 | Pythonによるカスタム処理 |
| normal | 4 | 法線の調整 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| file | 3 | 外部ジオメトリを読み込む |
| stash | 3 | HIP内に保存したジオメトリを再利用 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| sphere | 1 | 球状形状 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_CHROMATIC_INTERFERENCE/file1`（file）。外部ジオメトリを読み込む。
- `/obj/INTERFERENCE_GOLD_LAMELLAE/MESH` → `/obj/INTERFERENCE_GOLD_LAMELLAE/LAMELLAR_SURFACE_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/INTERFERENCE_GOLD_LAMELLAE/MESH`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/INTERFERENCE_LAPIS_TIDAL_LAMELLAE /obj/INTERFERENCE_GOLD_LAMELLAE /obj/INTERFERENCE_SPECTRAL_VOID /obj/INTERFERENCE_L0 /obj/INTERFERENCE_L1 /obj/INTERFERENCE_L2 /obj/CAM_CHROMATIC_INTERFERENCE`
- Force Objects: `/obj/INTERFERENCE_LAPIS_TIDAL_LAMELLAE /obj/INTERFERENCE_GOLD_LAMELLAE /obj/INTERFERENCE_SPECTRAL_VOID /obj/INTERFERENCE_L0 /obj/INTERFERENCE_L1 /obj/INTERFERENCE_L2 /obj/CAM_CHROMATIC_INTERFERENCE`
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
- `/mat/ASPHALT03`（principledshader::2.0）
- `/mat/FRACTURE_CORE03`（principledshader::2.0）
- `/mat/BUILDING04`（principledshader::2.0）
- `/mat/REVIEW089_CITYSLICE02_ASPHALT`（principledshader::2.0）
- `/mat/REVIEW089_CITYSLICE02_ARCHITECTURE`（principledshader::2.0）
- `/mat/REVIEW089_CITYSLICE02_WINDOW`（principledshader::2.0）
- `/mat/REVIEW089_CITYSLICE02_CURB`（principledshader::2.0）
- `/mat/REVIEW089_CITYSLICE02_FAULT`（principledshader::2.0）
- `/mat/INTERFERENCE_LAPIS_TIDAL_LAMELLAE_MATERIAL`（principledshader::2.0）
- `/mat/INTERFERENCE_GOLD_LAMELLAE_MATERIAL`（principledshader::2.0）
- `/mat/INTERFERENCE_SPECTRAL_VOID_MATERIAL`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 17件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000610、平均表示輝度比 0.999990。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
