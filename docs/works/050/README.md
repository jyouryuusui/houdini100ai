# 050 The Accretion Observatory

![最終作品](../../assets/works/050/final.webp)

## 制作の狙い
暗い中心と発光する軌道を対比し、観測装置からの視線をつくる。

- 技術・観察点: 暗い中心球を囲む14本の発光軌道と手前の観測装置を制作。降着円盤の視覚的造形である。
- この作例から学ぶこと: 中心へ集まる流れと観測側を分けて、天体の動きと建築の位置関係を読ませられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Accretion Observatory。最終: The Accretion Observatory。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Full resolution near exact source radiance and orange gradient, central dark shape, fine luminous rings and composition intact.

表示輝度比 1.00（最終／Mantra原版）。最終レンダー実測 12.64 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **78**。Manager 9 / Object 6 / Sop 57 / Driver 2 / Vop 1 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/RELATIVISTIC_IMAGE（取込対象） | 8 | attribwrangle×3, null×2, grid×1, attribcast×1, attribblur×1 |
| /obj/CAM_IMAGE（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/RAY_DIAGNOSTIC（履歴等） | 36 | attribwrangle×14, font×9, polywire×4, circle×2, merge×2 |
| /obj/SCIENTIFIC_TESTS（履歴等） | 5 | attribwrangle×2, grid×1, attribcast×1, null×1 |
| /obj/CAM_RAY_PATHS（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/OBSERVATORY（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| attribwrangle | 19 | VEXによる属性・形状処理 |
| font | 9 | ノードのパラメータ・接続先を確認 |
| null | 5 | ノードのパラメータ・接続先を確認 |
| add | 4 | 点・線の生成／接続 |
| polywire | 4 | ノードのパラメータ・接続先を確認 |
| grid | 3 | 平面・格子 |
| attribcast | 3 | ノードのパラメータ・接続先を確認 |
| file | 2 | 外部ジオメトリを読み込む |
| xform | 2 | 配置・回転・スケールの調整 |
| circle | 2 | ノードのパラメータ・接続先を確認 |
| merge | 2 | 複数の構造を合成 |
| control | 1 | ノードのパラメータ・接続先を確認 |
| attribblur | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/RELATIVISTIC_IMAGE/LENS_GLARE` → `/obj/RELATIVISTIC_IMAGE/COMPOSITE_RADIANCE`（attribwrangle）。VEXによる属性・形状処理。
- `(入力なし)` → `/obj/CAM_IMAGE/file1`（file）。外部ジオメトリを読み込む。

### Scene Importの実指定
- Objects: `/obj/RELATIVISTIC_IMAGE  /obj/CAM_IMAGE`
- Force Objects: `/obj/RELATIVISTIC_IMAGE  /obj/CAM_IMAGE`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/RADIANCE`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 1件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000286、平均表示輝度比 1.000006。

注意:
- フォントノードの参照名 Lato。別環境で表示差があれば Lato フォントを使用してください。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
