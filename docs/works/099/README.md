# 099 The Paper Observatory

![最終作品](../../assets/works/099/final.webp)

## 制作の狙い
紙の層で構成した天体観測の世界を作る。

- 技術・観察点: 月・星・紙の階層と柔らかな拡散光。
- この作例から学ぶこと: 主役・題材を見直した後の表現を比較する。
- 根拠の範囲: 最終作品の題材とレビューに基づく編集上の解説

## 初稿から最終へ
初稿: The Resonance Pendulum Chamber。最終: The Paper Observatory。作品番号で対応付けています。

題材変更があるため、同一形状のレンダラー比較ではありません。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Paper layers distinct, stars and moon clear, no lost motifs; soft diffuse paper-like finish. No stronger contrast needed.

表示輝度比 1.09（最終／Mantra原版）。最終レンダー実測 22.75 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **65**。Manager 9 / Object 19 / Sop 18 / Driver 1 / Vop 15 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/PAPER_THEATRE_CAMERA（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/PAPER_BACK（取込対象） | 1 | python×1 |
| /obj/PAPER_FRAME（取込対象） | 1 | python×1 |
| /obj/PAPER_FRAME_INLAY（取込対象） | 1 | python×1 |
| /obj/PAPER_MOON（取込対象） | 1 | python×1 |
| /obj/PAPER_STARS（取込対象） | 1 | python×1 |
| /obj/PAPER_SUMMIT（取込対象） | 1 | python×1 |
| /obj/PAPER_SNOW（取込対象） | 1 | python×1 |
| /obj/PAPER_MIDDLE（取込対象） | 1 | python×1 |
| /obj/PAPER_NEAR（取込対象） | 1 | python×1 |
| /obj/PAPER_PINES（取込対象） | 1 | python×1 |
| /obj/PAPER_WAVE_A（取込対象） | 1 | python×1 |
| /obj/PAPER_FOAM（取込対象） | 1 | python×1 |
| /obj/PAPER_WAVE_B（取込対象） | 1 | python×1 |
| /obj/PAPER_WAVE_C（取込対象） | 1 | python×1 |
| /obj/PAPER_STUDIO（取込対象） | 1 | python×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| python | 15 | Pythonによるカスタム処理 |
| add | 1 | 点・線の生成／接続 |
| file | 1 | 外部ジオメトリを読み込む |
| xform | 1 | 配置・回転・スケールの調整 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/PAPER_THEATRE_CAMERA/file1`（file）。外部ジオメトリを読み込む。
- `(入力なし)` → `/obj/PAPER_BACK/LASER_CUT_LAYER`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/PAPER_BACK /obj/PAPER_FRAME /obj/PAPER_FRAME_INLAY /obj/PAPER_MOON /obj/PAPER_STARS /obj/PAPER_SUMMIT /obj/PAPER_SNOW /obj/PAPER_MIDDLE /obj/PAPER_NEAR /obj/PAPER_PINES /obj/PAPER_WAVE_A /obj/PAPER_FOAM /obj/PAPER_WAVE_B /obj/PAPER_WAVE_C /obj/PAPER_STUDIO /obj/PAPER_LIGHT0 /obj/PAPER_LIGHT1 /obj/PAPER_LIGHT2 /obj/PAPER_THEATRE_CAMERA`
- Force Objects: `/obj/PAPER_BACK /obj/PAPER_FRAME /obj/PAPER_FRAME_INLAY /obj/PAPER_MOON /obj/PAPER_STARS /obj/PAPER_SUMMIT /obj/PAPER_SNOW /obj/PAPER_MIDDLE /obj/PAPER_NEAR /obj/PAPER_PINES /obj/PAPER_WAVE_A /obj/PAPER_FOAM /obj/PAPER_WAVE_B /obj/PAPER_WAVE_C /obj/PAPER_STUDIO /obj/PAPER_LIGHT0 /obj/PAPER_LIGHT1 /obj/PAPER_LIGHT2 /obj/PAPER_THEATRE_CAMERA`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/PAPER_BACK`（principledshader::2.0）
- `/mat/PAPER_FRAME`（principledshader::2.0）
- `/mat/PAPER_FRAME_INLAY`（principledshader::2.0）
- `/mat/PAPER_MOON`（principledshader::2.0）
- `/mat/PAPER_STARS`（principledshader::2.0）
- `/mat/PAPER_SUMMIT`（principledshader::2.0）
- `/mat/PAPER_SNOW`（principledshader::2.0）
- `/mat/PAPER_MIDDLE`（principledshader::2.0）
- `/mat/PAPER_NEAR`（principledshader::2.0）
- `/mat/PAPER_PINES`（principledshader::2.0）
- `/mat/PAPER_WAVE_A`（principledshader::2.0）
- `/mat/PAPER_FOAM`（principledshader::2.0）
- `/mat/PAPER_WAVE_B`（principledshader::2.0）
- `/mat/PAPER_WAVE_C`（principledshader::2.0）
- `/mat/PAPER_STUDIO`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000862、平均表示輝度比 1.000000。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
