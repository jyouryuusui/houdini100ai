# 002 Cathedral of Folding Light

![最終作品](../../assets/works/002/final.webp)

## 制作の狙い
折板の列と金色の受光体で、反復と採光が作る大空間を見せる。

- 技術・観察点: 黒金の折板18枚、中央の受光体、塩の盆地。別の変形検証も制作記録にあります。
- この作例から学ぶこと: 折り畳まれた面と光の反復だけで、建築らしい奥行きや視線の流れをつくれるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Cathedral of Folding Light。最終: Cathedral of Folding Light。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Original shadows and golden horizon restored, dimensional bronze layers, 89.9% mean display luminance.

表示輝度比 0.90（最終／Mantra原版）。最終レンダー実測 7.02 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **1518**。Manager 9 / Object 11 / Sop 1478 / Driver 1 / Vop 13 / Lop 6。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/ASSET | 1442 | color×390, material×390, add×165, box×134, polybevel::3.0×99 |
| /obj/FL_BACKGROUND | 25 | color×19, material×2, add×1, sphere×1, merge×1 |
| /obj/CAM_HERO | 3 | add×1, file×1, xform×1 |
| /obj/FL_CAM_TARGET | 2 | control×1, add×1 |
| /obj/FL_SUN_KEY_TARGET | 2 | control×1, add×1 |
| /obj/FL_ROSE_SKY_FILL_TARGET | 2 | control×1, add×1 |
| /obj/FL_WARM_AISLE_BOUNCE_TARGET | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| color | 409 | 色属性の設定 |
| material | 392 | 材質割当 |
| add | 171 | 点・線の生成／接続 |
| box | 134 | 基礎プリミティブ |
| polybevel::3.0 | 99 | エッジを面取りし反射の輪郭を作る |
| tube | 90 | 円筒・管状形状 |
| polywire | 73 | ノードのパラメータ・接続先を確認 |
| xform | 56 | 配置・回転・スケールの調整 |
| merge | 43 | 複数の構造を合成 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| null | 3 | ノードのパラメータ・接続先を確認 |
| sphere | 2 | 球状形状 |
| normal | 1 | 法線の調整 |
| file | 1 | 外部ジオメトリを読み込む |

### 形状の工夫を確認できる実際の接続例
- `/obj/ASSET/ALTAR_TERRACE_0` → `/obj/ASSET/ALTAR_TERRACE_0_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/CALIBRATE_UNBLOCKED_SUN_V017 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/RESTORE_NATIVE_DIRECTIONAL_SUN_V014 [pythonscript]
/stage/RESTORE_NATIVE_DIRECTIONAL_SUN_V014 → /stage/RESTORE_SOURCE_SKY_RAY_VISIBILITY_V016 [pythonscript]
/stage/RESTORE_SOURCE_SKY_RAY_VISIBILITY_V016 → /stage/CALIBRATE_UNBLOCKED_SUN_V017 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 1。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 1件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。公開用コピーを独立環境で再レンダーした保証はありません。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
