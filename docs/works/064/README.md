# 064 The Trefoil Transit

![最終作品](../../assets/works/064/final.webp)

## 制作の狙い
三葉結び目の一本の経路を、立体的な通路の形として見せる。

- 技術・観察点: (2,3)トーラス結び目を中心線とする三葉結び目の立体通路を制作した。
- この作例から学ぶこと: 三葉結び目の経路を通路として読むと、どの交差が混乱しやすいか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Trefoil Transit。最終: The Trefoil Transit。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 地面端を隠すか四角以外の美しい土台

### 最終のルック判断（AIレビュー記録）
Nearly original luminance, attractive knot distinction and smooth round podium, background gradient coherent. Full-resolution output rechecked, source dimensions exact; no new geometry or framing artifacts.

表示輝度比 0.98（最終／Mantra原版）。最終レンダー実測 9.23 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **220**。Manager 9 / Object 17 / Sop 174 / Driver 3 / Vop 14 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/ASSET（取込対象） | 155 | color×32, material×32, xform×25, box×20, polybevel::3.0×20 |
| /obj/CAM_064_PAVILION02（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/TREFOIL_ELLIPTIC_STONE_PODIUM（取込対象） | 1 | stash×1 |
| /obj/TREFOIL_SEAMLESS_ATMOSPHERE（取込対象） | 1 | stash×1 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/TREFOIL064_PAVILION02（履歴等） | 1 | python×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 33 | 材質割当 |
| color | 32 | 色属性の設定 |
| xform | 27 | 配置・回転・スケールの調整 |
| box | 20 | 基礎プリミティブ |
| polybevel::3.0 | 20 | エッジを面取りし反射の輪郭を作る |
| add | 14 | 点・線の生成／接続 |
| polywire | 7 | ノードのパラメータ・接続先を確認 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| tube | 3 | 円筒・管状形状 |
| merge | 3 | 複数の構造を合成 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| normal | 2 | 法線の調整 |
| file | 2 | 外部ジオメトリを読み込む |
| stash | 2 | HIP内に保存したジオメトリを再利用 |
| torus | 1 | 環状形状 |
| sphere | 1 | 球状形状 |
| python | 1 | Pythonによるカスタム処理 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_064_PAVILION02/file1`（file）。外部ジオメトリを読み込む。
- `/obj/ASSET/WORLD_ASSEMBLY` → `/obj/ASSET/FINISH_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/TREFOIL_ELLIPTIC_STONE_PODIUM/MESH`（stash）。HIP内に保存したジオメトリを再利用。
- `/obj/ASSET/BOX_0013` → `/obj/ASSET/BOX_0013_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/ASSET /obj/TREFOIL_ELLIPTIC_STONE_PODIUM /obj/TREFOIL_SEAMLESS_ATMOSPHERE /obj/TREFOIL064_SKY_AMBER02 /obj/TREFOIL064_SKY_COLD02 /obj/TREFOIL064_FILL02 /obj/CAM_064_PAVILION02`
- Force Objects: `/obj/ASSET /obj/TREFOIL_ELLIPTIC_STONE_PODIUM /obj/TREFOIL_SEAMLESS_ATMOSPHERE /obj/TREFOIL064_SKY_AMBER02 /obj/TREFOIL064_SKY_COLD02 /obj/TREFOIL064_FILL02 /obj/CAM_064_PAVILION02`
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
- `/mat/TREFOIL_MAIN_V002`（principledshader::2.0）
- `/mat/TREFOIL_GUIDES_V002`（principledshader::2.0）
- `/mat/TREFOIL064_MATTE02`（principledshader::2.0）
- `/mat/TREFOIL_ELLIPTIC_STONE_PODIUM_MATERIAL`（principledshader::2.0）
- `/mat/TREFOIL_SEAMLESS_ATMOSPHERE_MATERIAL`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001648、平均表示輝度比 0.999997。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
