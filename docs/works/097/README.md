# 097 The Anamorphic Eye

![最終作品](../../assets/works/097/final.webp)

## 制作の狙い
奥行きの異なる曲線で、特定の視点から眼に見える像をつくる。

- 技術・観察点: 指定カメラから円弧が重なるよう奥行きの異なる15本の曲線を配置し、眼のようなアナモルフォーシスを制作した。
- この作例から学ぶこと: ある視点だけで像が成立する構成を、正面と外れた視点の対比で見られるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Anamorphic Eye。最終: The Anamorphic Eye。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Teal/gold radial motif clearer than Mantra, original framing and supports intact; fine lines readable at full size.

表示輝度比 1.27（最終／Mantra原版）。最終レンダー実測 5.81 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **744**。Manager 9 / Object 28 / Sop 687 / Driver 2 / Vop 15 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/EYE_GALLERY（取込対象） | 314 | xform×76, color×76, material×76, tube×48, box×28 |
| /obj/EYE（取込対象） | 148 | add×48, xform×48, material×48, null×2, merge×1 |
| /obj/CAM_ALIGNMENT（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/EYE_MIDNIGHT_BACKDROP（取込対象） | 1 | box×1 |
| /obj/ASSET（履歴等） | 191 | color×41, material×41, xform×25, box×22, polybevel::3.0×22 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_REVEAL（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/EYE_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/EYE_KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/EYE_COLD_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/EYE_RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/EYE_TOP_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/EYE_FRONT_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/EYE_REVEAL_SOFTBOX_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 166 | 材質割当 |
| xform | 152 | 配置・回転・スケールの調整 |
| color | 117 | 色属性の設定 |
| add | 78 | 点・線の生成／接続 |
| box | 51 | 基礎プリミティブ |
| tube | 49 | 円筒・管状形状 |
| polybevel::3.0 | 27 | エッジを面取りし反射の輪郭を作る |
| polywire | 15 | ノードのパラメータ・接続先を確認 |
| control | 11 | ノードのパラメータ・接続先を確認 |
| merge | 6 | 複数の構造を合成 |
| null | 5 | ノードのパラメータ・接続先を確認 |
| normal | 4 | 法線の調整 |
| file | 3 | 外部ジオメトリを読み込む |
| sphere | 2 | 球状形状 |
| torus | 1 | 環状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_ALIGNMENT/file1`（file）。外部ジオメトリを読み込む。
- `/obj/EYE/ANAMORPHIC_ASSEMBLY` → `/obj/EYE/SURFACE_NORMALS`（normal）。法線の調整。
- `/obj/EYE_GALLERY/BOX_0001` → `/obj/EYE_GALLERY/BOX_0001_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/EYE /obj/EYE_GALLERY /obj/EYE_MIDNIGHT_BACKDROP /obj/KEY /obj/FILL /obj/RIM /obj/EYE_KEY /obj/EYE_COLD /obj/EYE_RIM /obj/EYE_TOP /obj/EYE_FRONT /obj/EYE_REVEAL_SOFTBOX /obj/CAM_ALIGNMENT`
- Force Objects: `/obj/EYE /obj/EYE_GALLERY /obj/EYE_MIDNIGHT_BACKDROP /obj/KEY /obj/FILL /obj/RIM /obj/EYE_KEY /obj/EYE_COLD /obj/EYE_RIM /obj/EYE_TOP /obj/EYE_FRONT /obj/EYE_REVEAL_SOFTBOX /obj/CAM_ALIGNMENT`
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
- `/mat/EYE_BRONZE`（principledshader::2.0）
- `/mat/EYE_TEAL`（principledshader::2.0）
- `/mat/EYE_OBSIDIAN`（principledshader::2.0）
- `/mat/EYE_WALL`（principledshader::2.0）
- `/mat/EYE_LIGHT`（principledshader::2.0）
- `/mat/EYE_MIDNIGHT_BACKDROP_MAT`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 2件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000957、平均表示輝度比 0.999946。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
