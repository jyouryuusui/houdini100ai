# 042 The Counterweight Choir

![最終作品](../../assets/works/042/final.webp)

## 制作の狙い
滑車とロープ、二種の重りを並べ、釣り合いを連想させる。

- 技術・観察点: 滑車、ロープ、箱型重りと球型重りを7組並べた装置を制作した。
- この作例から学ぶこと: 釣り合い重りの配置を、重力の向きと連動する機構として読ませられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Counterweight Choir。最終: The Counterweight Choir。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Improved metal detail and shadows, 93.5% source display.

表示輝度比 0.94（最終／Mantra原版）。最終レンダー実測 5.51 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **761**。Manager 9 / Object 13 / Sop 713 / Driver 2 / Vop 18 / Lop 6。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CHOIR042（取込対象） | 450 | material×192, box×132, tube×36, xform×33, merge×15 |
| /obj/CAM_M042（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/ASSET（履歴等） | 245 | color×54, material×54, xform×40, box×30, polybevel::3.0×30 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/M042_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 247 | 材質割当 |
| box | 162 | 基礎プリミティブ |
| xform | 75 | 配置・回転・スケールの調整 |
| color | 54 | 色属性の設定 |
| tube | 37 | 円筒・管状形状 |
| polybevel::3.0 | 30 | エッジを面取りし反射の輪郭を作る |
| add | 25 | 点・線の生成／接続 |
| torus | 20 | 環状形状 |
| merge | 18 | 複数の構造を合成 |
| polywire | 10 | ノードのパラメータ・接続先を確認 |
| font | 10 | ノードのパラメータ・接続先を確認 |
| sphere | 8 | 球状形状 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| attribexpression | 4 | ノードのパラメータ・接続先を確認 |
| normal | 2 | 法線の調整 |
| file | 2 | 外部ジオメトリを読み込む |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_M042/file1`（file）。外部ジオメトリを読み込む。
- `/obj/CHOIR042/WORLD_ASSEMBLY` → `/obj/CHOIR042/FINAL_NORMALS`（normal）。法線の調整。

### Scene Importの実指定
- Objects: `/obj/ASSET /obj/BACKGROUND /obj/CHOIR042 /obj/KEY /obj/FILL /obj/RIM /obj/CAM_M042`
- Force Objects: `/obj/ASSET /obj/BACKGROUND /obj/CHOIR042 /obj/KEY /obj/FILL /obj/RIM /obj/CAM_M042`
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
- `/mat/M042_FRAME`（principledshader::2.0）
- `/mat/M042_BRASS`（principledshader::2.0）
- `/mat/M042_STEEL`（principledshader::2.0）
- `/mat/M042_LEFT`（principledshader::2.0）
- `/mat/M042_RIGHT`（principledshader::2.0）
- `/mat/M042_ROPE`（principledshader::2.0）
- `/mat/M042_LABEL`（principledshader::2.0）
- `/mat/M042_BASE`（principledshader::2.0）
- `/mat/M042_FLOOR`（principledshader::2.0）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/TARGETED_FINISH_V017 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/NATIVE_LIGHT_RECOVERY_V013 [pythonscript]
/stage/NATIVE_LIGHT_RECOVERY_V013 → /stage/EXACT_SOURCE_SKY_RAY_VISIBILITY_V016 [pythonscript]
/stage/EXACT_SOURCE_SKY_RAY_VISIBILITY_V016 → /stage/TARGETED_FINISH_V017 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 25。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 2件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002437、平均表示輝度比 0.999988。

注意:
- フォントノードの参照名 Lato。別環境で表示差があれば Lato フォントを使用してください。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
