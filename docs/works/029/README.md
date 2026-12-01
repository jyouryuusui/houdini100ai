# 029 The Frozen Fabric Fall

![最終作品](../../assets/works/029/final.webp)

## 制作の狙い
梁から垂れた面の輪郭で、止まった形に布の重さを感じさせる。

- 技術・観察点: 7枚の垂れ下がる布状曲面と上部梁・支持柱を制作した。布シミュレーションではない。
- この作例から学ぶこと: 落下するような面を止めたとき、布らしい方向性と重みがシルエットに残るか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Frozen Fabric Fall。最終: The Frozen Fabric Fall。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Graphite frame and warm pedestal, cloth colors restored; 95.3% source display.

表示輝度比 0.95（最終／Mantra原版）。最終レンダー実測 6.20 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **400**。Manager 9 / Object 13 / Sop 354 / Driver 2 / Vop 16 / Lop 6。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/TEXTILE029（取込対象） | 145 | material×56, torus×27, attribexpression×16, box×14, add×9 |
| /obj/CAM_T029（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/ASSET（履歴等） | 191 | color×42, material×42, xform×28, box×24, polybevel::3.0×24 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/T029_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 99 | 材質割当 |
| color | 42 | 色属性の設定 |
| box | 38 | 基礎プリミティブ |
| add | 31 | 点・線の生成／接続 |
| xform | 30 | 配置・回転・スケールの調整 |
| torus | 27 | 環状形状 |
| polybevel::3.0 | 24 | エッジを面取りし反射の輪郭を作る |
| attribexpression | 16 | ノードのパラメータ・接続先を確認 |
| polywire | 13 | ノードのパラメータ・接続先を確認 |
| merge | 7 | 複数の構造を合成 |
| tube | 6 | 円筒・管状形状 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| normal | 4 | 法線の調整 |
| polyextrude::2.0 | 4 | 面から厚みや立体を形成 |
| file | 2 | 外部ジオメトリを読み込む |
| sphere | 1 | 球状形状 |
| grid | 1 | 平面・格子 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_T029/file1`（file）。外部ジオメトリを読み込む。
- `/obj/TEXTILE029/CLOTH_ASSEMBLY` → `/obj/TEXTILE029/CLOTH_NORMALS`（normal）。法線の調整。
- `/obj/TEXTILE029/PARAM_GRID` → `/obj/TEXTILE029/THICKNESS_PROBE`（polyextrude::2.0）。面から厚みや立体を形成。

### Scene Importの実指定
- Objects: `/obj/ASSET /obj/BACKGROUND /obj/TEXTILE029 /obj/KEY /obj/FILL /obj/RIM /obj/CAM_T029`
- Force Objects: `/obj/ASSET /obj/BACKGROUND /obj/TEXTILE029 /obj/KEY /obj/FILL /obj/RIM /obj/CAM_T029`
- Exclude Objects: `ASSET`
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
- `/mat/T029_CLOTH`（principledshader::2.0）
- `/mat/T029_THREAD`（principledshader::2.0）
- `/mat/T029_STEEL`（principledshader::2.0）
- `/mat/T029_BRASS`（principledshader::2.0）
- `/mat/T029_BASE`（principledshader::2.0）
- `/mat/T029_WALL`（principledshader::2.0）
- `/mat/T029_FLOOR`（principledshader::2.0）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/TARGETED_FINISH_V017 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/NATIVE_LIGHT_RECOVERY_V013 [pythonscript]
/stage/NATIVE_LIGHT_RECOVERY_V013 → /stage/EXACT_SOURCE_SKY_RAY_VISIBILITY_V016 [pythonscript]
/stage/EXACT_SOURCE_SKY_RAY_VISIBILITY_V016 → /stage/TARGETED_FINISH_V017 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 1。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 2件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.003106、平均表示輝度比 1.000030。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
