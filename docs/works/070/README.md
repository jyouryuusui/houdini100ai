# 070 Fibonacci Launch Garden

![最終作品](../../assets/works/070/final.webp)

## 制作の狙い
黄金角の光点を広げ、点とらせんの両方が見える配置をつくる。

- 技術・観察点: 黄金角と平方根半径で240個の光点と支持棒を配置した。
- この作例から学ぶこと: 種のような点の配置を拡大して、隣り合う点と全体に現れるらせんを見比べる。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Fibonacci Launch Garden。最終: Fibonacci Launch Garden。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
All patterned spiral objects retained; stronger warm dot separation and subtle vignette, no compositional regression.

表示輝度比 0.93（最終／Mantra原版）。最終レンダー実測 10.26 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **1898**。Manager 9 / Object 19 / Sop 1849 / Driver 3 / Vop 15 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/ASSET | 1798 | color×503, material×503, xform×263, tube×241, sphere×240 |
| /obj/GARDEN070 | 27 | material×8, tube×4, add×2, null×2, torus×2 |
| /obj/CAM_HERO | 3 | add×1, file×1, xform×1 |
| /obj/CAM_G070 | 3 | add×1, file×1, xform×1 |
| /obj/CAM_070_PORCELAIN02 | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET | 2 | control×1, add×1 |
| /obj/KEY_TARGET | 2 | control×1, add×1 |
| /obj/FILL_TARGET | 2 | control×1, add×1 |
| /obj/RIM_TARGET | 2 | control×1, add×1 |
| /obj/G070_TARGET | 2 | control×1, add×1 |
| /obj/PORCELAIN070_DISK02 | 2 | file×1, python×1 |
| /obj/PORCELAIN070_PAPER02 | 1 | box×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 512 | 材質割当 |
| color | 503 | 色属性の設定 |
| xform | 267 | 配置・回転・スケールの調整 |
| tube | 245 | 円筒・管状形状 |
| sphere | 241 | 球状形状 |
| box | 22 | 基礎プリミティブ |
| polybevel::3.0 | 20 | エッジを面取りし反射の輪郭を作る |
| add | 11 | 点・線の生成／接続 |
| merge | 5 | 複数の構造を合成 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| file | 4 | 外部ジオメトリを読み込む |
| torus | 3 | 環状形状 |
| normal | 2 | 法線の調整 |
| attribexpression | 1 | ノードのパラメータ・接続先を確認 |
| spiral | 1 | ノードのパラメータ・接続先を確認 |
| copytopoints::2.0 | 1 | 点属性を使った複製配置 |
| polywire | 1 | ノードのパラメータ・接続先を確認 |
| python | 1 | Pythonによるカスタム処理 |

### 形状の工夫を確認できる実際の接続例
- `/obj/GARDEN070/POD_MODULE, /obj/GARDEN070/GOLDEN_ANGLE_FORMULA` → `/obj/GARDEN070/SEED_INSTANCES`（copytopoints::2.0）。点属性を使った複製配置。
- `/obj/ASSET/BOX_0484` → `/obj/ASSET/BOX_0484_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 1。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 3件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。公開用コピーを独立環境で再レンダーした保証はありません。
配布コピーのUSDステージ検査: PASS（54 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- garden_mesh_reopened_C.geo (15,367,646 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
