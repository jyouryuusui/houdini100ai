# 044 The Turbine Reliquary

![最終作品](../../assets/works/044/final.webp)

## 制作の狙い
三段の羽根と軸の取り合わせで、環状タービンの向きを見せる。

- 技術・観察点: 3段の環状タービンと各16枚の羽根、中心軸、支持架台を制作した。
- この作例から学ぶこと: タービンの羽根と外周を見比べ、回転方向や流れの印象を形だけで伝えられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Turbine Reliquary。最終: The Turbine Reliquary。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Clean turbine highlights, shadow depth, no clipping; 129% source display mean.

表示輝度比 1.29（最終／Mantra原版）。最終レンダー実測 5.80 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **637**。Manager 9 / Object 13 / Sop 591 / Driver 2 / Vop 17 / Lop 5。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/TURBINE044（取込対象） | 277 | normal×90, material×90, tube×49, box×23, attribexpression×12 |
| /obj/CAM_T044（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/ASSET（履歴等） | 296 | color×79, material×79, add×49, xform×31, box×22 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/T044_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 170 | 材質割当 |
| normal | 91 | 法線の調整 |
| color | 79 | 色属性の設定 |
| add | 63 | 点・線の生成／接続 |
| tube | 53 | 円筒・管状形状 |
| box | 45 | 基礎プリミティブ |
| xform | 34 | 配置・回転・スケールの調整 |
| polybevel::3.0 | 22 | エッジを面取りし反射の輪郭を作る |
| attribexpression | 12 | ノードのパラメータ・接続先を確認 |
| merge | 6 | 複数の構造を合成 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| torus | 4 | 環状形状 |
| file | 2 | 外部ジオメトリを読み込む |
| sphere | 1 | 球状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_T044/file1`（file）。外部ジオメトリを読み込む。
- `/obj/TURBINE044/AXLE` → `/obj/TURBINE044/AXLE_N`（normal）。法線の調整。

### Scene Importの実指定
- Objects: `/obj/ASSET /obj/BACKGROUND /obj/TURBINE044 /obj/KEY /obj/FILL /obj/RIM /obj/CAM_T044`
- Force Objects: `/obj/ASSET /obj/BACKGROUND /obj/TURBINE044 /obj/KEY /obj/FILL /obj/RIM /obj/CAM_T044`
- Exclude Objects: `ASSET`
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
- `/mat/T044_BLADE`（principledshader::2.0）
- `/mat/T044_MARKER`（principledshader::2.0）
- `/mat/T044_HUB`（principledshader::2.0）
- `/mat/T044_CASE`（principledshader::2.0）
- `/mat/T044_TRIM`（principledshader::2.0）
- `/mat/T044_STEEL`（principledshader::2.0）
- `/mat/T044_PLINTH`（principledshader::2.0）
- `/mat/T044_GROUND`（principledshader::2.0）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/LOCAL_AREA_RECOVERY_V015 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/NATIVE_LIGHT_RECOVERY_V013 [pythonscript]
/stage/NATIVE_LIGHT_RECOVERY_V013 → /stage/LOCAL_AREA_RECOVERY_V015 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 1。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 1件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000993、平均表示輝度比 0.999987。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
