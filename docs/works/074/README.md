# 074 The Flocking Horizon

![最終作品](../../assets/works/074/final.webp)

## 制作の狙い
鳥型の片を螺旋状に並べ、群れのまとまりと離れ方を見せる。

- 技術・観察点: 135枚の鳥型片を螺旋状の群れとして配置した。時間積分するBoidsではない。
- この作例から学ぶこと: 螺旋状に配置した鳥の形を静止画で見て、個体のばらつきと群れのまとまりがどこで共存するか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Flocking Horizon。最終: The Flocking Horizon。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Original warm sunset restored and sea more readable, lighthouse accent separated; intentional improvement.

表示輝度比 1.25（最終／Mantra原版）。最終レンダー実測 10.73 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **502**。Manager 9 / Object 18 / Sop 453 / Driver 2 / Shop 1 / Vop 16 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/COAST | 419 | color×107, material×107, xform×67, box×34, sphere×33 |
| /obj/BIRDS | 9 | file×1, add×1, attribwrangle×1, normal×1, material×1 |
| /obj/BACKGROUND | 5 | attribwrangle×2, material×2, sphere×1 |
| /obj/BOIDS | 4 | add×1, solver×1, null×1, attribwrangle×1 |
| /obj/CAM_HERO | 3 | add×1, file×1, xform×1 |
| /obj/SEA_MIST | 3 | volume×1, volumewrangle×1, material×1 |
| /obj/CAM_TARGET | 2 | control×1, add×1 |
| /obj/KEY_TARGET | 2 | control×1, add×1 |
| /obj/FILL_TARGET | 2 | control×1, add×1 |
| /obj/RIM_TARGET | 2 | control×1, add×1 |
| /obj/BLUE074_BEACON_TARGET | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 111 | 材質割当 |
| color | 107 | 色属性の設定 |
| xform | 68 | 配置・回転・スケールの調整 |
| box | 34 | 基礎プリミティブ |
| sphere | 34 | 球状形状 |
| tube | 31 | 円筒・管状形状 |
| polybevel::3.0 | 22 | エッジを面取りし反射の輪郭を作る |
| add | 15 | 点・線の生成／接続 |
| attribwrangle | 7 | VEXによる属性・形状処理 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| null | 3 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| torus | 2 | 環状形状 |
| normal | 2 | 法線の調整 |
| file | 2 | 外部ジオメトリを読み込む |
| solver | 1 | ノードのパラメータ・接続先を確認 |
| grid | 1 | 平面・格子 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| switch | 1 | ノードのパラメータ・接続先を確認 |
| python | 1 | Pythonによるカスタム処理 |
| volume | 1 | ノードのパラメータ・接続先を確認 |
| volumewrangle | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/BACKGROUND/SKY` → `/obj/BACKGROUND/BLUE074_STRATUS`（attribwrangle）。VEXによる属性・形状処理。
- `/obj/COAST/BOX_0050` → `/obj/COAST/BOX_0050_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 96。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 4件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。公開用コピーを独立環境で再レンダーした保証はありません。
配布コピーのUSDステージ検査: PASS（81 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- agents.0096.bgeo.sc (24,800 bytes)

注意:
- /obj/BIRDS/CACHED_AGENTS/file: fixed to accepted still frame, not full animation

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
