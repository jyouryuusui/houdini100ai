# 038 Pendulums at the End of Time

![最終作品](../../assets/works/038/final.webp)

## 制作の狙い
異なる長さの振り子を並べて、梁に吊られた装置の律動をつくる。

- 技術・観察点: 長さの異なる9本の振り子を梁から吊った装置を制作した。静止ポーズの造形である。
- この作例から学ぶこと: 長さの異なる9本の振り子を同じ梁に並べると、それぞれの存在と全体のリズムが同時に読めるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Pendulums at the End of Time。最終: Pendulums at the End of Time。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Brightness restored, stone panel and pendulums readable, improved softer gallery light; original hard shadows reduced but still natural spatial modeling. Full-resolution output rechecked, source dimensions exact; no new geometry or framing artifacts.

表示輝度比 1.08（最終／Mantra原版）。最終レンダー実測 14.59 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **75**。Manager 9 / Object 15 / Sop 37 / Driver 4 / Vop 7 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/GALLERY（取込対象） | 5 | attribwrangle×2, normal×1, null×1, reverse×1 |
| /obj/TITLE（取込対象） | 5 | font×1, xform×1, color×1, material×1, null×1 |
| /obj/MOVING_MECHANISM（取込対象） | 4 | object_merge×1, attribwrangle×1, normal×1, null×1 |
| /obj/BACKGROUND（取込対象） | 3 | sphere×1, material×1, null×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/PENDULUM_STATE（履歴等） | 4 | attribwrangle×1, null×1, add×1, attribcast×1 |
| /obj/CAM_DETAIL（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CONTROLS（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/SUN_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/SOFTBOX_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_DETAIL_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| add | 8 | 点・線の生成／接続 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| null | 5 | ノードのパラメータ・接続先を確認 |
| attribwrangle | 4 | VEXによる属性・形状処理 |
| xform | 3 | 配置・回転・スケールの調整 |
| normal | 2 | 法線の調整 |
| material | 2 | 材質割当 |
| file | 2 | 外部ジオメトリを読み込む |
| attribcast | 1 | ノードのパラメータ・接続先を確認 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| reverse | 1 | ノードのパラメータ・接続先を確認 |
| sphere | 1 | 球状形状 |
| font | 1 | ノードのパラメータ・接続先を確認 |
| color | 1 | 色属性の設定 |

### 形状の工夫を確認できる実際の接続例
- `/obj/GALLERY/ARCHITECTURE_AND_MOUNTS` → `/obj/GALLERY/TAG_ARCH_WINDING`（attribwrangle）。VEXによる属性・形状処理。
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/GALLERY/CORRECT_VOUSSOIR_WINDING` → `/obj/GALLERY/NATIVE_VERTEX_NORMALS`（normal）。法線の調整。

### Scene Importの実指定
- Objects: `/obj/MOVING_MECHANISM /obj/GALLERY /obj/BACKGROUND /obj/TITLE /obj/SUN /obj/SKY_FILL /obj/SOFTBOX /obj/CAM_HERO`
- Force Objects: `/obj/MOVING_MECHANISM /obj/GALLERY /obj/BACKGROUND /obj/TITLE /obj/SUN /obj/SKY_FILL /obj/SOFTBOX /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/P38_BRONZE`（principledshader::2.0）
- `/mat/P38_STEEL`（principledshader::2.0）
- `/mat/P38_STONE`（principledshader::2.0）
- `/mat/P38_DARK`（principledshader::2.0）
- `/mat/P38_INLAY`（principledshader::2.0）
- `/mat/P38_WHITE`（principledshader::2.0）
- `/mat/P38_SKY`（principledshader::2.0）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 145。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 1件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.003309、平均表示輝度比 1.000004。

注意:
- フォントノードの参照名 Lato。別環境で表示差があれば Lato フォントを使用してください。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
