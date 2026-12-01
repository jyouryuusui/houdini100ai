# 043 The Walking Centipede Engine

![最終作品](../../assets/works/043/final.webp)

## 制作の狙い
胴と脚の反復で、多脚の歩行機械と分かるシルエットをつくる。

- 技術・観察点: 展示の静止画は階層的なSOP造形による多脚機構。歩行・接地は後続版として区別しています。
- この作例から学ぶこと: 多数の脚と胴の反復で、静止した構造から歩行のしくみを想像できるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Walking Centipede Engine。最終: The Walking Centipede Engine。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
86% mean but very strong depth/readability improvement versus source: room structure, leg surfaces and blue floor bounce visible; warm accents preserved, no crushed main subject. Full-resolution output rechecked, source dimensions exact; no new geometry or framing artifacts.

表示輝度比 0.87（最終／Mantra原版）。最終レンダー実測 5.62 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **6408**。Manager 9 / Object 11 / Sop 6369 / Driver 1 / Shop 1 / Vop 14 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/ASSET（取込対象） | 6354 | color×1370, material×1370, xform×1223, box×1118, polybevel::3.0×786 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/ARCHIVE_ATMOSPHERE（取込対象） | 2 | volume×1, material×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 1372 | 材質割当 |
| color | 1370 | 色属性の設定 |
| xform | 1224 | 配置・回転・スケールの調整 |
| box | 1118 | 基礎プリミティブ |
| polybevel::3.0 | 786 | エッジを面取りし反射の輪郭を作る |
| add | 108 | 点・線の生成／接続 |
| tube | 93 | 円筒・管状形状 |
| polywire | 82 | ノードのパラメータ・接続先を確認 |
| attribwrangle | 80 | VEXによる属性・形状処理 |
| sphere | 66 | 球状形状 |
| copytopoints::2.0 | 40 | 点属性を使った複製配置 |
| torus | 11 | 環状形状 |
| merge | 9 | 複数の構造を合成 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| normal | 1 | 法線の調整 |
| rest | 1 | ノードのパラメータ・接続先を確認 |
| file | 1 | 外部ジオメトリを読み込む |
| volume | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/ASSET/C4_LEG_00_L_BARREL_TOPO, /obj/ASSET/LEG_00_L_IK` → `/obj/ASSET/C4_LEG_00_L_BARREL_FOLLOW`（attribwrangle）。VEXによる属性・形状処理。
- `/obj/ASSET/JOINT_SOURCE_MAT, /obj/ASSET/LEG_00_L_IK` → `/obj/ASSET/LEG_00_L_JOINTS`（copytopoints::2.0）。点属性を使った複製配置。
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/ASSET/C6_WORLD_ASSEMBLY` → `/obj/ASSET/FINISH_NORMALS`（normal）。法線の調整。
- `/obj/ASSET/BOX_0002` → `/obj/ASSET/BOX_0002_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/ASSET /obj/BACKGROUND /obj/ARCHIVE_ATMOSPHERE /obj/KEY /obj/FILL /obj/RIM /obj/CAM_HERO`
- Force Objects: `/obj/ASSET /obj/BACKGROUND /obj/ARCHIVE_ATMOSPHERE /obj/KEY /obj/FILL /obj/RIM /obj/CAM_HERO`
- Exclude Objects: ``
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
- `/mat/C4_GLOBAL`（global）
- `/mat/C4_BODY_REST`（bind）
- `/mat/C4_PAINT_MICROGRAIN`（bumpnoise）
- `/mat/C4_WORLD_P`（transform）
- `/mat/C4_WET_FLOOR_GRAIN`（bumpnoise）
- `/shop/C4_HAZE`（v_volumecloud）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 49。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 2件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002804、平均表示輝度比 0.999973。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
