# 004 The Shape of a Whisper

![最終作品](../../assets/works/004/final.webp)

## 制作の狙い
Lorenz方程式の軌道を、試料のように比較できる空間へ置く。

- 技術・観察点: Lorenz方程式をRK4で数値積分して作った8本の軌道。
- この作例から学ぶこと: 小さな乱れが複雑な軌跡へ育つとき、全体の秩序も同時に読み取れるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Shape of a Whisper。最終: The Shape of a Whisper。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- ほぼOK。Whisperが最も美しいカメラ角度を探す

### 最終のルック判断（AIレビュー記録）
Filaments and pedestal highlight match source with restored full tonal range.

表示輝度比 0.95（最終／Mantra原版）。最終レンダー実測 15.12 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **345**。Manager 9 / Object 20 / Sop 299 / Driver 2 / Vop 12 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CHAOS（取込対象） | 91 | xform×32, line×8, attribwrangle×8, resample×8, color×8 |
| /obj/CAM_WHISPER_NOCTURNE（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/WHISPER_LOW_PEDESTAL（取込対象） | 1 | stash×1 |
| /obj/WHISPER_CONTINUOUS_DARK_SWEEP（取込対象） | 1 | stash×1 |
| /obj/LORENZ_GALLERY（履歴等） | 174 | color×37, material×37, xform×34, box×26, polybevel::3.0×26 |
| /obj/CH_BACKGROUND（履歴等） | 12 | color×9, add×1, material×1, null×1 |
| /obj/CH_FLOOR（履歴等） | 4 | box×1, polybevel::3.0×1, material×1, null×1 |
| /obj/CAM_CHAOS（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CH_CAMERA_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/CH_KEY_STRIP_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/CH_VIOLET_RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/CH_SOFT_TOP_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/CH_GALLERY_LIGHT_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| xform | 68 | 配置・回転・スケールの調整 |
| color | 54 | 色属性の設定 |
| material | 47 | 材質割当 |
| box | 27 | 基礎プリミティブ |
| polybevel::3.0 | 27 | エッジを面取りし反射の輪郭を作る |
| add | 10 | 点・線の生成／接続 |
| normal | 9 | 法線の調整 |
| line | 8 | 線分生成 |
| attribwrangle | 8 | VEXによる属性・形状処理 |
| resample | 8 | 曲線のサンプル間隔調整 |
| polywire | 8 | ノードのパラメータ・接続先を確認 |
| tube | 6 | 円筒・管状形状 |
| null | 5 | ノードのパラメータ・接続先を確認 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| merge | 2 | 複数の構造を合成 |
| file | 2 | 外部ジオメトリを読み込む |
| torus | 2 | 環状形状 |
| stash | 2 | HIP内に保存したジオメトリを再利用 |
| sphere | 1 | 球状形状 |

### 形状の工夫を確認できる実際の接続例
- `/obj/CHAOS/T00_SAMPLE_TOPOLOGY` → `/obj/CHAOS/T00_LORENZ_RK4`（attribwrangle）。VEXによる属性・形状処理。
- `(入力なし)` → `/obj/CAM_WHISPER_NOCTURNE/file1`（file）。外部ジオメトリを読み込む。
- `/obj/CHAOS/T00_METAL_FILAMENT` → `/obj/CHAOS/T00_SMOOTH_NORMALS`（normal）。法線の調整。
- `/obj/CHAOS/T00_ROLL_AND_LIFT` → `/obj/CHAOS/T00_ARC_LENGTH_SAMPLING`（resample）。曲線のサンプル間隔調整。
- `(入力なし)` → `/obj/WHISPER_CONTINUOUS_DARK_SWEEP/MESH`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/CHAOS /obj/WHISPER_LOW_PEDESTAL /obj/WHISPER_CONTINUOUS_DARK_SWEEP /obj/WHISPER_KEY /obj/WHISPER_FILL /obj/WHISPER_RIM /obj/CAM_WHISPER_NOCTURNE`
- Force Objects: `/obj/CHAOS /obj/WHISPER_LOW_PEDESTAL /obj/WHISPER_CONTINUOUS_DARK_SWEEP /obj/WHISPER_KEY /obj/WHISPER_FILL /obj/WHISPER_RIM /obj/CAM_WHISPER_NOCTURNE`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/CH_COPPER`（principledshader::2.0）
- `/mat/CH_TITANIUM`（principledshader::2.0）
- `/mat/CH_BLACK_GLASS`（principledshader::2.0）
- `/mat/CH_BACKGROUND`（principledshader::2.0）
- `/mat/BANK_STONE`（principledshader::2.0）
- `/mat/BANK_METAL`（principledshader::2.0）
- `/mat/BANK_GOLD`（principledshader::2.0）
- `/mat/BANK_CERAMIC`（principledshader::2.0）
- `/mat/BANK_WARM`（principledshader::2.0）
- `/mat/BANK_COLD`（principledshader::2.0）
- `/mat/WHISPER_LOW_PEDESTAL_MATERIAL`（principledshader::2.0）
- `/mat/WHISPER_CONTINUOUS_DARK_SWEEP_MATERIAL`（principledshader::2.0）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 49。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 12件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001258、平均表示輝度比 1.000008。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
