# 068 The Fourier Sanctuary

![最終作品](../../assets/works/068/final.webp)

## 制作の狙い
複数のフーリエ成分を、外周の起伏が読める放射状の面にする。

- 技術・観察点: 複数のフーリエ成分を重ねた放射状の膜を制作した。
- この作例から学ぶこと: 複数の波を重ねたとき、細かな揺れと全体の輪郭を分けて見せられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Fourier Sanctuary。最終: The Fourier Sanctuary。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Increased light reveals metal/teal shapes and polished floor reflections; shadow contrast remains.

表示輝度比 1.62（最終／Mantra原版）。最終レンダー実測 16.40 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **301**。Manager 9 / Object 11 / Sop 269 / Driver 1 / Vop 8 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/SANCTUARY（取込対象） | 244 | box×93, material×93, polybevel::3.0×55, merge×1, normal×1 |
| /obj/INSCRIPTIONS（取込対象） | 8 | font×6, merge×1, null×1 |
| /obj/HARMONIC_NAVE（取込対象） | 4 | null×2, attribwrangle×1, normal×1 |
| /obj/SIGNAL_EDGES（取込対象） | 4 | attribwrangle×1, polywire×1, normal×1, null×1 |
| /obj/LEFT_RETREAT（取込対象） | 4 | box×1, polybevel::3.0×1, material×1, normal×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/AIM（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| box | 94 | 基礎プリミティブ |
| material | 94 | 材質割当 |
| polybevel::3.0 | 56 | エッジを面取りし反射の輪郭を作る |
| font | 6 | ノードのパラメータ・接続先を確認 |
| null | 5 | ノードのパラメータ・接続先を確認 |
| normal | 4 | 法線の調整 |
| add | 2 | 点・線の生成／接続 |
| attribwrangle | 2 | VEXによる属性・形状処理 |
| merge | 2 | 複数の構造を合成 |
| control | 1 | ノードのパラメータ・接続先を確認 |
| file | 1 | 外部ジオメトリを読み込む |
| xform | 1 | 配置・回転・スケールの調整 |
| polywire | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/HARMONIC_NAVE/FOURIER_SERIES` → `/obj/HARMONIC_NAVE/CUSP_NORMALS`（normal）。法線の調整。
- `/obj/LEFT_RETREAT/WALL` → `/obj/LEFT_RETREAT/SOFT_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/HARMONIC_NAVE /obj/SIGNAL_EDGES /obj/SANCTUARY /obj/INSCRIPTIONS /obj/LEFT_RETREAT /obj/KEY /obj/WARM_RIM /obj/FRONT_FILL /obj/BACK_WASH /obj/CAM_HERO`
- Force Objects: `/obj/HARMONIC_NAVE /obj/SIGNAL_EDGES /obj/SANCTUARY /obj/INSCRIPTIONS /obj/LEFT_RETREAT /obj/KEY /obj/WARM_RIM /obj/FRONT_FILL /obj/BACK_WASH /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/PATINATED_TITANIUM`（principledshader::2.0）
- `/mat/PORCELAIN`（principledshader::2.0）
- `/mat/CHAMPAGNE`（principledshader::2.0）
- `/mat/BASALT`（principledshader::2.0）
- `/mat/OBSIDIAN`（principledshader::2.0）
- `/mat/DARK_WALL`（principledshader::2.0）
- `/mat/AMBER`（principledshader::2.0）
- `/mat/TEAL_LIGHT`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002127、平均表示輝度比 1.000045。

注意:
- フォントノードの参照名 Lato。別環境で表示差があれば Lato フォントを使用してください。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
