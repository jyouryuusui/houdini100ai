# 067 The Seashell Equation

![最終作品](../../assets/works/067/final.webp)

## 制作の狙い
拡大するらせんを、巻き始めから開口まで追える殻にする。

- 技術・観察点: 対数的に拡大する螺旋曲面で、開口部の広がる貝殻状構造を制作した。
- この作例から学ぶこと: 殻の巻きはじめと成長端を見比べ、数式の連続的な変化を形として追えるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Seashell Equation。最終: The Seashell Equation。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Retains shell opening, polished champagne surface, navy field and curved silhouette. Better highlights reveal dimensionality.

表示輝度比 1.04（最終／Mantra原版）。最終レンダー実測 4.59 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **193**。Manager 9 / Object 17 / Sop 150 / Driver 4 / Vop 10 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/SHELL_STUDY（取込対象） | 5 | object_merge×1, fuse::2.0×1, null×1, blast×1, python×1 |
| /obj/CAM_067_MIDNIGHTMOUTH01（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BG_067_MIDNIGHTMOUTH01（取込対象） | 1 | python×1 |
| /obj/ASSET（履歴等） | 125 | color×25, material×25, xform×23, box×20, polybevel::3.0×20 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_APERTURE（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 26 | 材質割当 |
| xform | 26 | 配置・回転・スケールの調整 |
| color | 25 | 色属性の設定 |
| box | 20 | 基礎プリミティブ |
| polybevel::3.0 | 20 | エッジを面取りし反射の輪郭を作る |
| add | 10 | 点・線の生成／接続 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| null | 3 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| file | 3 | 外部ジオメトリを読み込む |
| python | 2 | Pythonによるカスタム処理 |
| tube | 1 | 円筒・管状形状 |
| torus | 1 | 環状形状 |
| polywire | 1 | ノードのパラメータ・接続先を確認 |
| normal | 1 | 法線の調整 |
| sphere | 1 | 球状形状 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| fuse::2.0 | 1 | 近接点の結合 |
| blast | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_067_MIDNIGHTMOUTH01/file1`（file）。外部ジオメトリを読み込む。
- `/obj/SHELL_STUDY/SOURCE_OUT_UNCHANGED` → `/obj/SHELL_STUDY/WELD_ONLY_COLLAPSED_TIP`（fuse::2.0）。近接点の結合。
- `(入力なし)` → `/obj/BG_067_MIDNIGHTMOUTH01/MIDNIGHT067_SEAMLESS_FIELD`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/SHELL_STUDY /obj/BG_067_MIDNIGHTMOUTH01 /obj/MIDNIGHT067_WARM_KEY /obj/MIDNIGHT067_APERTURE_BOUNCE /obj/MIDNIGHT067_BLUE_RIM /obj/CAM_067_MIDNIGHTMOUTH01`
- Force Objects: `/obj/SHELL_STUDY /obj/BG_067_MIDNIGHTMOUTH01 /obj/MIDNIGHT067_WARM_KEY /obj/MIDNIGHT067_APERTURE_BOUNCE /obj/MIDNIGHT067_BLUE_RIM /obj/CAM_067_MIDNIGHTMOUTH01`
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
- `/mat/MIDNIGHT067_BACKDROP`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000457、平均表示輝度比 0.999964。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
