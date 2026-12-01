# 016 Folded Time

![最終作品](../../assets/works/016/final.webp)

## 制作の狙い
波打つ地層の重なりを、褶曲の輪郭として読み取れるようにする。

- 技術・観察点: 12枚の波打つ地層を積み重ね、褶曲した地形を制作した。
- この作例から学ぶこと: 折れ曲がった層の反復と隙間から、見えない地質の時間を想像できるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Folded Time。最終: Folded Time。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Fullres luminance almost exact, carved strata and floor shadows distinctly better.

表示輝度比 1.00（最終／Mantra原版）。最終レンダー実測 6.48 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **222**。Manager 9 / Object 17 / Sop 179 / Driver 2 / Vop 12 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CAM_016_MINERALFOLIO03（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/MINERALFOLIO016_HERO03（取込対象） | 1 | stash×1 |
| /obj/MINERALFOLIO016_LIMESTONE03（取込対象） | 1 | box×1 |
| /obj/MINERALFOLIO016_PAPER03（取込対象） | 1 | box×1 |
| /obj/ASSET（履歴等） | 160 | color×33, material×33, xform×21, box×20, polybevel::3.0×20 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 34 | 材質割当 |
| color | 33 | 色属性の設定 |
| xform | 23 | 配置・回転・スケールの調整 |
| box | 22 | 基礎プリミティブ |
| polybevel::3.0 | 20 | エッジを面取りし反射の輪郭を作る |
| add | 19 | 点・線の生成／接続 |
| stash | 14 | HIP内に保存したジオメトリを再利用 |
| merge | 4 | 複数の構造を合成 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| file | 2 | 外部ジオメトリを読み込む |
| normal | 1 | 法線の調整 |
| sphere | 1 | 球状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_016_MINERALFOLIO03/file1`（file）。外部ジオメトリを読み込む。
- `(入力なし)` → `/obj/MINERALFOLIO016_HERO03/HERO_LOCAL_ONLY`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/MINERALFOLIO016_HERO03 /obj/MINERALFOLIO016_LIMESTONE03 /obj/MINERALFOLIO016_PAPER03 /obj/MINERALFOLIO016_BROAD_IVORY03 /obj/MINERALFOLIO016_QUIET_LIFT03 /obj/MINERALFOLIO016_SILVER_REAR03 /obj/CAM_016_MINERALFOLIO03`
- Force Objects: `/obj/MINERALFOLIO016_HERO03 /obj/MINERALFOLIO016_LIMESTONE03 /obj/MINERALFOLIO016_PAPER03 /obj/MINERALFOLIO016_BROAD_IVORY03 /obj/MINERALFOLIO016_QUIET_LIFT03 /obj/MINERALFOLIO016_SILVER_REAR03 /obj/CAM_016_MINERALFOLIO03`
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
- `/mat/STRATA_STONE03`（principledshader::2.0）
- `/mat/MINERALFOLIO016_LIMESTONE03`（principledshader::2.0）
- `/mat/MINERALFOLIO016_PAPER03`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 3件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001706、平均表示輝度比 0.999984。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
