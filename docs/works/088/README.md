# 088 The Falling Glass Choir

![最終作品](../../assets/works/088/final.webp)

## 制作の狙い
ガラス板の列が倒れる方向を、板と破片の配置から伝える。

- 技術・観察点: 決定的な配置・解析的な軌跡を使うSOP造形。傾きの異なる25枚の板と50個の小破片。
- この作例から学ぶこと: 傾きの異なる板の列と小破片から、ガラス列が倒れる方向を静止画で読み取れるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Falling Glass Choir。最終: The Falling Glass Choir。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Original dark architectural artwork retained; increased floor/wave readability and richer teal contrast.

表示輝度比 1.81（最終／Mantra原版）。最終レンダー実測 38.21 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **406**。Manager 9 / Object 20 / Sop 358 / Driver 2 / Vop 14 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/REVIEW088_PRISMHALL01_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/REVIEW088_PRISMHALL01_HERO（取込対象） | 2 | object_merge×1, normal×1 |
| /obj/REVIEW088_PRISMHALL01_GLASSWALL0（取込対象） | 1 | python×1 |
| /obj/REVIEW088_PRISMHALL01_GLASSWALL1（取込対象） | 1 | python×1 |
| /obj/REVIEW088_PRISMHALL01_GLASSWALL2（取込対象） | 1 | python×1 |
| /obj/REVIEW088_PRISMHALL01_BRONZE（取込対象） | 1 | python×1 |
| /obj/REVIEW088_PRISMHALL01_REFLECT（取込対象） | 1 | python×1 |
| /obj/ASSET（履歴等） | 335 | color×76, material×76, xform×76, box×75, polybevel::3.0×25 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| xform | 78 | 配置・回転・スケールの調整 |
| material | 77 | 材質割当 |
| color | 76 | 色属性の設定 |
| box | 75 | 基礎プリミティブ |
| polybevel::3.0 | 25 | エッジを面取りし反射の輪郭を作る |
| add | 7 | 点・線の生成／接続 |
| python | 5 | Pythonによるカスタム処理 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| normal | 2 | 法線の調整 |
| file | 2 | 外部ジオメトリを読み込む |
| sphere | 1 | 球状形状 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/REVIEW088_PRISMHALL01_CAM/file1`（file）。外部ジオメトリを読み込む。
- `/obj/REVIEW088_PRISMHALL01_HERO/AUTHORED_HERO` → `/obj/REVIEW088_PRISMHALL01_HERO/HERO_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/REVIEW088_PRISMHALL01_BRONZE/ART_DIRECTED_MESH`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/REVIEW088_PRISMHALL01_HERO /obj/REVIEW088_PRISMHALL01_GLASSWALL0 /obj/REVIEW088_PRISMHALL01_GLASSWALL1 /obj/REVIEW088_PRISMHALL01_GLASSWALL2 /obj/REVIEW088_PRISMHALL01_BRONZE /obj/REVIEW088_PRISMHALL01_REFLECT /obj/BACKGROUND /obj/REVIEW088_PRISMHALL01_L0 /obj/REVIEW088_PRISMHALL01_L1 /obj/REVIEW088_PRISMHALL01_L2 /obj/REVIEW088_PRISMHALL01_CAM`
- Force Objects: `/obj/REVIEW088_PRISMHALL01_HERO /obj/REVIEW088_PRISMHALL01_GLASSWALL0 /obj/REVIEW088_PRISMHALL01_GLASSWALL1 /obj/REVIEW088_PRISMHALL01_GLASSWALL2 /obj/REVIEW088_PRISMHALL01_BRONZE /obj/REVIEW088_PRISMHALL01_REFLECT /obj/BACKGROUND /obj/REVIEW088_PRISMHALL01_L0 /obj/REVIEW088_PRISMHALL01_L1 /obj/REVIEW088_PRISMHALL01_L2 /obj/REVIEW088_PRISMHALL01_CAM`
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
- `/mat/REVIEW088_PRISMHALL01_GLASSWALL0`（principledshader::2.0）
- `/mat/REVIEW088_PRISMHALL01_GLASSWALL1`（principledshader::2.0）
- `/mat/REVIEW088_PRISMHALL01_GLASSWALL2`（principledshader::2.0）
- `/mat/REVIEW088_PRISMHALL01_BRONZE`（principledshader::2.0）
- `/mat/REVIEW088_PRISMHALL01_REFLECT`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002670、平均表示輝度比 1.000056。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
