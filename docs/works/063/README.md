# 063 Catenoid of Two Horizons

![最終作品](../../assets/works/063/final.webp)

## 制作の狙い
中央がくびれるカテノイドを、上下へ開く曲面として展示する。

- 技術・観察点: 双曲線余弦からカテノイドを制作。くびれた回転曲面として展示した。
- この作例から学ぶこと: 砂時計のように絞れる曲面の上下で、どちらに開くのかを一つの構図で伝えられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Catenoid of Two Horizons。最終: Catenoid of Two Horizons。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Elegant translucent rainbow RGB approximation with physical graph retained; 124.9% source display.

表示輝度比 1.25（最終／Mantra原版）。最終レンダー実測 27.57 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **490**。Manager 9 / Object 16 / Sop 433 / Driver 1 / Vop 24 / Lop 7。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/EXPERIMENT_RIG（取込対象） | 381 | xform×92, color×91, material×91, box×80, polybevel::3.0×8 |
| /obj/GALLERY（取込対象） | 30 | box×6, xform×6, color×6, material×6, null×2 |
| /obj/BOUNDARY_RINGS（取込対象） | 4 | attribwrangle×1, normal×1, material×1, null×1 |
| /obj/CATENOID_FILM（取込対象） | 3 | attribwrangle×1, material×1, null×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/ART_DIRECTION（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_STRIP_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/COOL_STRIP_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/TOP_SOFT_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/REAR_WASH_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 99 | 材質割当 |
| xform | 99 | 配置・回転・スケールの調整 |
| color | 97 | 色属性の設定 |
| box | 86 | 基礎プリミティブ |
| polybevel::3.0 | 10 | エッジを面取りし反射の輪郭を作る |
| add | 7 | 点・線の生成／接続 |
| control | 6 | ノードのパラメータ・接続先を確認 |
| null | 6 | ノードのパラメータ・接続先を確認 |
| merge | 6 | 複数の構造を合成 |
| tube | 5 | 円筒・管状形状 |
| sphere | 4 | 球状形状 |
| normal | 3 | 法線の調整 |
| attribwrangle | 2 | VEXによる属性・形状処理 |
| torus | 2 | 環状形状 |
| file | 1 | 外部ジオメトリを読み込む |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/BOUNDARY_RINGS/PARAMETRIC_RINGS` → `/obj/BOUNDARY_RINGS/NORMALS`（normal）。法線の調整。
- `/obj/EXPERIMENT_RIG/BOX_0004` → `/obj/EXPERIMENT_RIG/BOX_0004_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/CATENOID_FILM /obj/BOUNDARY_RINGS /obj/EXPERIMENT_RIG /obj/GALLERY /obj/KEY_STRIP /obj/COOL_STRIP /obj/TOP_SOFT /obj/REAR_WASH /obj/GALLERY_AMBIENT /obj/CAM_HERO`
- Force Objects: `/obj/CATENOID_FILM /obj/BOUNDARY_RINGS /obj/EXPERIMENT_RIG /obj/GALLERY /obj/KEY_STRIP /obj/COOL_STRIP /obj/TOP_SOFT /obj/REAR_WASH /obj/GALLERY_AMBIENT /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/COHERENT_FILM`（materialbuilder）
- `/mat/BANK_GOLD`（principledshader::2.0）
- `/mat/BANK_METAL`（principledshader::2.0）
- `/mat/BANK_STONE`（principledshader::2.0）
- `/mat/BANK_CERAMIC`（principledshader::2.0）
- `/mat/BANK_WARM`（principledshader::2.0）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/TARGETED_FINISH_V017 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/PHYSICAL_THINFILM_PRIMVARS_V013 [pythonscript]
/stage/PHYSICAL_THINFILM_PRIMVARS_V013 → /stage/RGB_INTERFERENCE_APPROXIMATION_V015 [pythonscript]
/stage/RGB_INTERFERENCE_APPROXIMATION_V015 → /stage/RGB_INTERFERENCE_RESTRAINT_V016 [pythonscript]
/stage/RGB_INTERFERENCE_RESTRAINT_V016 → /stage/TARGETED_FINISH_V017 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 49。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 1件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.003512、平均表示輝度比 0.999975。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
