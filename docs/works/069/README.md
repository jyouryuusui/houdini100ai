# 069 The Magnetic Pilgrimage

![最終作品](../../assets/works/069/final.webp)

## 制作の狙い
2つの極を結ぶ曲線で、磁力線を連想させる立体場をつくる。

- 技術・観察点: 2つの極をつなぐ24本の曲線で、磁力線を思わせる立体場を制作した。電磁場ソルバーではない。
- この作例から学ぶこと: 二つの極をつなぐ線をたどると、見えない場の方向がどこで伝わるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Magnetic Pilgrimage。最終: The Magnetic Pilgrimage。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Linear 91% source but display brighter and warm traces clearer; full-size inspected, cool curved traces retain depth, negative space intentional.

表示輝度比 1.57（最終／Mantra原版）。最終レンダー実測 10.39 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **57**。Manager 9 / Object 7 / Sop 30 / Driver 3 / Vop 5 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/WORLD（取込対象） | 23 | material×5, attribcreate::2.0×5, python×3, polywire×3, null×2 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/VOID（取込対象） | 2 | sphere×1, material×1 |
| /obj/TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 6 | 材質割当 |
| attribcreate::2.0 | 5 | ノードのパラメータ・接続先を確認 |
| python | 3 | Pythonによるカスタム処理 |
| polywire | 3 | ノードのパラメータ・接続先を確認 |
| sphere | 3 | 球状形状 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| xform | 2 | 配置・回転・スケールの調整 |
| add | 2 | 点・線の生成／接続 |
| copytopoints::2.0 | 1 | 点属性を使った複製配置 |
| merge | 1 | 複数の構造を合成 |
| control | 1 | ノードのパラメータ・接続先を確認 |
| file | 1 | 外部ジオメトリを読み込む |

### 形状の工夫を確認できる実際の接続例
- `/obj/WORLD/HEAD_SPHERE, /obj/WORLD/BORIS_PARTICLE_HISTORY` → `/obj/WORLD/CURRENT_PARTICLES`（copytopoints::2.0）。点属性を使った複製配置。
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `(入力なし)` → `/obj/WORLD/ANALYTIC_DIPOLE_STREAMLINES`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/WORLD /obj/VOID /obj/COOL_KEY /obj/GOLD_RIM /obj/CORE_REFLECTION_FILL02 /obj/CAM_HERO`
- Force Objects: `/obj/WORLD /obj/VOID /obj/COOL_KEY /obj/GOLD_RIM /obj/CORE_REFLECTION_FILL02 /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/OBSIDIAN`（principledshader::2.0）
- `/mat/FIELD`（principledshader::2.0）
- `/mat/PARTICLES`（principledshader::2.0）
- `/mat/ENGRAVING`（principledshader::2.0）
- `/mat/VOID`（principledshader::2.0）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 97。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 2件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000393、平均表示輝度比 0.999980。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
