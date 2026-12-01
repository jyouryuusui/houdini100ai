# 053 The Suspended Crown Splash

![最終作品](../../assets/works/053/final.webp)

## 制作の狙い
水滴がつくる水冠の輪郭と立ち上がりを、一瞬の形として読めるようにする。

- 技術・観察点: 展示の静止画は原版の解析的曲面・軌跡・粒子配置。実FLIPの記録は後続版として分けています。
- この作例から学ぶこと: 水滴の王冠を止めたとき、連続した膜と飛び離れた粒を形だけで見分けられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Suspended Crown Splash。最終: The Suspended Crown Splash。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- みずみずしい透明感、本物の水のリアルなシェーディング
- 水に見えない。水シェーダーでクラウン再現
- 全く改善されない。リアルな水滴クラウンを一から
- 水滴クラウンでなくハンカチに見える。修正

### 最終のルック判断（AIレビュー記録）
V013 fullres actual water highlights and transparent material recovered, no reflector cards or edge artifact visible, 90% source mean. Source resolution matches and reopen verified.

表示輝度比 0.90（最終／Mantra原版）。最終レンダー実測 63.67 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **206**。Manager 9 / Object 27 / Sop 145 / Driver 3 / Vop 18 / Lop 4。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/ASSET | 111 | color×34, material×34, sphere×30, xform×3, merge×3 |
| /obj/CAM_HERO | 3 | add×1, file×1, xform×1 |
| /obj/AC053_CAM | 3 | add×1, file×1, xform×1 |
| /obj/CAM_FLUID_CROWN_MACRO | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET | 2 | control×1, add×1 |
| /obj/KEY_TARGET | 2 | control×1, add×1 |
| /obj/FILL_TARGET | 2 | control×1, add×1 |
| /obj/RIM_TARGET | 2 | control×1, add×1 |
| /obj/AC053_DESIGN | 2 | python×1, normal×1 |
| /obj/FLUID_CROWN_CLOSED_WALL | 2 | stash×1, normal×1 |
| /obj/FLUID_ROUNDED_ROLLING_LIP | 2 | stash×1, normal×1 |
| /obj/FLUID_CURVED_LANCES | 2 | stash×1, normal×1 |
| /obj/FLUID_IRREGULAR_SPRAY | 2 | stash×1, normal×1 |
| /obj/FLUID_CONTINUOUS_CAPILLARY_POOL | 2 | stash×1, normal×1 |
| /obj/AC053_FIELD | 1 | stash×1 |
| /obj/AC053_GROUND | 1 | box×1 |
| /obj/FLUID_COMPLETELY_ENCLOSED_LIGHT_DOME | 1 | stash×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 35 | 材質割当 |
| color | 34 | 色属性の設定 |
| sphere | 31 | 球状形状 |
| add | 9 | 点・線の生成／接続 |
| normal | 7 | 法線の調整 |
| stash | 7 | ノードのパラメータ・接続先を確認 |
| xform | 6 | 配置・回転・スケールの調整 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| file | 3 | 外部ジオメトリを読み込む |
| null | 2 | ノードのパラメータ・接続先を確認 |
| tube | 1 | 円筒・管状形状 |
| torus | 1 | 環状形状 |
| python | 1 | Pythonによるカスタム処理 |
| box | 1 | 基礎プリミティブ |

### 形状の工夫を確認できる実際の接続例
- `/obj/ASSET/MESH_0001` → `/obj/ASSET/MESH_0001_Cd`（color）。色属性の設定。
- `/obj/ASSET/MESH_0001_Cd` → `/obj/ASSET/MESH_0001_MAT`（material）。材質割当。
- `/obj/ASSET/TUBE_0002` → `/obj/ASSET/TUBE_0002_PLACE`（xform）。配置・回転・スケールの調整。
- `/obj/ASSET/TUBE_0002_PLACE` → `/obj/ASSET/TUBE_0002_PLACE_Cd`（color）。色属性の設定。
- `/obj/ASSET/TUBE_0002_PLACE_Cd` → `/obj/ASSET/TUBE_0002_PLACE_MAT`（material）。材質割当。
- `/obj/ASSET/TORUS_0003` → `/obj/ASSET/TORUS_0003_PLACE`（xform）。配置・回転・スケールの調整。

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/NATIVE_LIGHT_RECOVERY_V013 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/NATIVE_LIGHT_RECOVERY_V013 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 1。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 17件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。公開用コピーを独立環境で再レンダーした保証はありません。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
