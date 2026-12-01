# 039 The Iris Engine

![最終作品](../../assets/works/039/final.webp)

## 制作の狙い
重なる羽根の開口を拡大し、カメラの絞りを空間の形にする。

- 技術・観察点: 12枚の重なる羽根と外周リングで、カメラ絞りを巨大化した装置を制作した。
- この作例から学ぶこと: 絞り羽根の反復だけで、開口が連続的に変化する仕組みを読み取れるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Iris Engine。最終: The Iris Engine。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Full resolution high-key iris sculpture, 113% source brightness, pale petals/gold and center aperture preserved. No meaningful clipping or framing loss.

表示輝度比 1.13（最終／Mantra原版）。最終レンダー実測 16.65 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **192**。Manager 9 / Object 48 / Sop 124 / Driver 1 / Vop 7 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CAM_RING | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/BLADE_01 | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/BLADE_02 | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/BLADE_03 | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/BLADE_04 | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/BLADE_05 | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/BLADE_06 | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/FIXED_CHASSIS | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/LOWER_BEARING | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/PRISMATIC_GUIDES | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/SLIDING_SHOES | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/CAM_FOLLOWERS | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/DRIVE_HANDLE | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/HANDLE_INSERT | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/FASTENERS | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/WINDOW_TRIM | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/MECHANICAL_END_STOPS | 4 | attribwrangle×1, polybevel::3.0×1, normal×1, reverse×1 |
| /obj/CAM_HERO | 3 | add×1, file×1, xform×1 |
| /obj/CAM_PLAN | 3 | add×1, file×1, xform×1 |
| /obj/CAM_EXPLODED | 3 | add×1, file×1, xform×1 |
| /obj/SCALE_TICKS | 3 | attribwrangle×1, normal×1, reverse×1 |
| /obj/DISPLAY_BASE | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/BASE_SHADOW_GAP | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/STUDIO_FLOOR | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/RULER | 3 | attribwrangle×1, normal×1, reverse×1 |
| /obj/LEAF_ID_01 | 3 | xform×2, font×1 |
| /obj/LEAF_ID_02 | 3 | xform×2, font×1 |
| /obj/LEAF_ID_03 | 3 | xform×2, font×1 |
| /obj/LEAF_ID_04 | 3 | xform×2, font×1 |
| /obj/LEAF_ID_05 | 3 | xform×2, font×1 |
| /obj/LEAF_ID_06 | 3 | xform×2, font×1 |
| /obj/FOCUS | 2 | control×1, add×1 |
| /obj/IRIS_CONTROLS | 1 | null×1 |
| /obj/TITLE | 1 | font×1 |
| /obj/SUBTITLE | 1 | font×1 |
| /obj/IDENTITY | 1 | font×1 |
| /obj/CALIBRATION | 1 | font×1 |
| /obj/SCALE_00 | 1 | font×1 |
| /obj/SCALE_05 | 1 | font×1 |
| /obj/SCALE_10 | 1 | font×1 |
| /obj/SCALE_15 | 1 | font×1 |
| /obj/SCALE_20 | 1 | font×1 |
| /obj/SCALE_25 | 1 | font×1 |
| /obj/RULER_LABEL | 1 | font×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| normal | 22 | 法線の調整 |
| polybevel::3.0 | 20 | エッジを面取りし反射の輪郭を作る |
| attribwrangle | 19 | VEXによる属性・形状処理 |
| reverse | 19 | ノードのパラメータ・接続先を確認 |
| font | 17 | ノードのパラメータ・接続先を確認 |
| xform | 15 | 配置・回転・スケールの調整 |
| add | 4 | 点・線の生成／接続 |
| file | 3 | 外部ジオメトリを読み込む |
| box | 3 | 基礎プリミティブ |
| null | 1 | ノードのパラメータ・接続先を確認 |
| control | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/BASE_SHADOW_GAP/FORM` → `/obj/BASE_SHADOW_GAP/EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 25。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 1件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。公開用コピーを独立環境で再レンダーした保証はありません。

注意:
- フォントノードの参照名 Lato。別環境で表示差があれば Lato フォントを使用してください。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
