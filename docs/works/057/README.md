# 057 A Thousand Droplets Before Impact

![最終作品](../../assets/works/057/final.webp)

## 制作の狙い
高さの異なる水滴群を、輪郭にばらつきのある雲として見せる。

- 技術・観察点: 180個の細長い水滴を高さの異なる雲として配置した。題名の「Thousand」は実個数ではない。
- この作例から学ぶこと: 衝突直前の粒を群として見ながら、粒のばらつきや飛ぶ方向も感じられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: A Thousand Droplets Before Impact。最終: A Thousand Droplets Before Impact。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 水面の端を隠し、意味の不明なリングラインを見直す

### 最終のルック判断（AIレビュー記録）
Full resolution, 94% source brightness with crisp droplet glints, broad reflection patch and coherent water surface; no layout or edge artifact.

表示輝度比 0.94（最終／Mantra原版）。最終レンダー実測 12.76 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **630**。Manager 9 / Object 19 / Sop 584 / Driver 3 / Vop 12 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/SPEC057_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/SPEC057_BG（取込対象） | 1 | stash×1 |
| /obj/IMPACT_180_DROPLETS_NO_RING（取込対象） | 1 | stash×1 |
| /obj/IMPACT_UNBOUNDED_WATER（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 562 | color×184, material×184, sphere×180, xform×4, merge×3 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/SPEC057_HERO（履歴等） | 2 | stash×1, normal×1 |
| /obj/SPEC057_PLATFORM（履歴等） | 1 | stash×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 185 | 材質割当 |
| color | 184 | 色属性の設定 |
| sphere | 181 | 球状形状 |
| add | 7 | 点・線の生成／接続 |
| xform | 6 | 配置・回転・スケールの調整 |
| stash | 5 | HIP内に保存したジオメトリを再利用 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| torus | 2 | 環状形状 |
| normal | 2 | 法線の調整 |
| file | 2 | 外部ジオメトリを読み込む |
| tube | 1 | 円筒・管状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/SPEC057_CAM/file1`（file）。外部ジオメトリを読み込む。
- `(入力なし)` → `/obj/IMPACT_180_DROPLETS_NO_RING/SURFACE`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/IMPACT_180_DROPLETS_NO_RING /obj/IMPACT_UNBOUNDED_WATER /obj/SPEC057_BG /obj/SPEC057_KEY /obj/SPEC057_FILL /obj/SPEC057_RIM /obj/SPEC057_CAM`
- Force Objects: `/obj/IMPACT_180_DROPLETS_NO_RING /obj/IMPACT_UNBOUNDED_WATER /obj/SPEC057_BG /obj/SPEC057_KEY /obj/SPEC057_FILL /obj/SPEC057_RIM /obj/SPEC057_CAM`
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
- `/mat/SPEC057_GROUND`（principledshader::2.0）
- `/mat/SPEC057_BACKDROP`（principledshader::2.0）
- `/mat/IMPACT_UNBOUNDED_WATER_MATERIAL`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 17件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001849、平均表示輝度比 0.999998。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
