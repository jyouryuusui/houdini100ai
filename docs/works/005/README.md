# 005 The Cable Keep

![最終作品](../../assets/works/005/final.webp)

## 制作の狙い
峡谷の吊橋を、主塔からケーブルと床板へつながる構図で見せる。

- 技術・観察点: 峡谷を渡る吊橋を制作。主塔、放物線状の主ケーブル、吊材、床板、進入路を配置した。
- この作例から学ぶこと: 張ったケーブルの反復で、要塞の重さと支え方を絵として伝えられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Cable Keep。最終: The Cable Keep。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 橋の支柱が空中に浮く。建築・工学的な橋の構造へ再定義
- ブロックにまとまりMinecraftのよう。周辺環境と広がりを

### 最終のルック判断（AIレビュー記録）
Fullres v009 matches preview, light/brass cable, gray concrete footing and river reflections clearly visible; brightness surpasses source.

表示輝度比 1.06（最終／Mantra原版）。最終レンダー実測 19.70 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **701**。Manager 9 / Object 16 / Sop 641 / Driver 2 / Vop 30 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/AC005_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/AC005_FRUIT（取込対象） | 2 | python×1, normal×1 |
| /obj/AC005_FIELD（取込対象） | 1 | python×1 |
| /obj/ASSET（履歴等） | 622 | color×137, material×137, xform×130, box×73, polybevel::3.0×73 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 138 | 材質割当 |
| color | 137 | 色属性の設定 |
| xform | 132 | 配置・回転・スケールの調整 |
| box | 73 | 基礎プリミティブ |
| polybevel::3.0 | 73 | エッジを面取りし反射の輪郭を作る |
| tube | 56 | 円筒・管状形状 |
| add | 10 | 点・線の生成／接続 |
| sphere | 5 | 球状形状 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| polywire | 2 | ノードのパラメータ・接続先を確認 |
| normal | 2 | 法線の調整 |
| file | 2 | 外部ジオメトリを読み込む |
| python | 2 | Pythonによるカスタム処理 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/AC005_CAM/file1`（file）。外部ジオメトリを読み込む。
- `/obj/AC005_FRUIT/PROCEDURAL_FRUIT` → `/obj/AC005_FRUIT/SURFACE_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/AC005_FIELD/GRADIENT_CARD`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/AC005_FRUIT /obj/AC005_FIELD /obj/AC005_KEY /obj/AC005_FILL /obj/AC005_RIM /obj/AC005_CAM`
- Force Objects: `/obj/AC005_FRUIT /obj/AC005_FIELD /obj/AC005_KEY /obj/AC005_FILL /obj/AC005_RIM /obj/AC005_CAM`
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
- `/mat/AC005_BASALT`（principledshader::2.0）
- `/mat/AC005_STONE`（principledshader::2.0）
- `/mat/AC005_CONCRETE`（principledshader::2.0）
- `/mat/AC005_ROAD`（principledshader::2.0）
- `/mat/AC005_STEEL`（principledshader::2.0）
- `/mat/AC005_BRASS`（principledshader::2.0）
- `/mat/AC005_CABLE`（principledshader::2.0）
- `/mat/AC005_WATER`（principledshader::2.0）
- `/mat/AC005_RIPPLE`（principledshader::2.0）
- `/mat/AC005_PAINT`（principledshader::2.0）
- `/mat/AC005_CLIFF`（principledshader::2.0）
- `/mat/AC005_SHALE`（principledshader::2.0）
- `/mat/AC005_MOSS`（principledshader::2.0）
- `/mat/AC005_MEADOW`（principledshader::2.0）
- `/mat/AC005_EARTH`（principledshader::2.0）
- `/mat/AC005_TREE`（principledshader::2.0）
- `/mat/AC005_TRUNK`（principledshader::2.0）
- `/mat/AC005_HILLNEAR`（principledshader::2.0）
- `/mat/AC005_HILLMID`（principledshader::2.0）
- `/mat/AC005_HILLFAR`（principledshader::2.0）
- `/mat/AC005_FIELD_MAT`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002717、平均表示輝度比 1.000008。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
