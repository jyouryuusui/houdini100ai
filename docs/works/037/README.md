# 037 The Planetary Clock Foundry

![最終作品](../../assets/works/037/final.webp)

## 制作の狙い
中央と周囲の歯車を輪の中に並べ、遊星歯車らしい階層を見せる。

- 技術・観察点: 中央歯車と5つの周辺歯車、外周リング、支持軸を持つ遊星歯車風装置を制作した。
- この作例から学ぶこと: 複数の輪と軸の配置から、機構がどの順序で動くかを想像できるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Planetary Clock Foundry。最終: The Planetary Clock Foundry。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Brighter source hero, metal gear details and warm hub readable, room rail structure visible.

表示輝度比 1.48（最終／Mantra原版）。最終レンダー実測 31.33 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **877**。Manager 9 / Object 25 / Sop 828 / Driver 1 / Vop 11 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/STAGE（取込対象） | 266 | material×72, box×61, xform×61, polybevel::3.0×58, tube×9 |
| /obj/HOUSING（取込対象） | 193 | material×67, box×54, xform×54, tube×9, add×4 |
| /obj/SUN（取込対象） | 63 | material×23, add×8, tube×8, box×7, polybevel::3.0×7 |
| /obj/PLANET_1（取込対象） | 61 | material×22, tube×8, add×7, box×7, polybevel::3.0×7 |
| /obj/PLANET_2（取込対象） | 61 | material×22, tube×8, add×7, box×7, polybevel::3.0×7 |
| /obj/PLANET_3（取込対象） | 61 | material×22, tube×8, add×7, box×7, polybevel::3.0×7 |
| /obj/RING（取込対象） | 55 | material×26, tube×24, add×2, merge×1, normal×1 |
| /obj/CARRIER（取込対象） | 41 | material×13, box×6, polybevel::3.0×6, xform×6, tube×6 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/CAM_DETAIL（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_TECHNICAL（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/MECHANISM_CONTROLS（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/DETAIL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/TOP_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FRONT_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 268 | 材質割当 |
| xform | 152 | 配置・回転・スケールの調整 |
| box | 149 | 基礎プリミティブ |
| polybevel::3.0 | 94 | エッジを面取りし反射の輪郭を作る |
| tube | 80 | 円筒・管状形状 |
| add | 47 | 点・線の生成／接続 |
| control | 8 | ノードのパラメータ・接続先を確認 |
| merge | 8 | 複数の構造を合成 |
| normal | 8 | 法線の調整 |
| null | 8 | ノードのパラメータ・接続先を確認 |
| file | 3 | 外部ジオメトリを読み込む |
| font | 2 | ノードのパラメータ・接続先を確認 |
| sphere | 1 | 球状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/CARRIER/PARTS` → `/obj/CARRIER/MACHINED_NORMALS`（normal）。法線の調整。
- `/obj/CARRIER/BLOCK_001` → `/obj/CARRIER/BLOCK_001_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/SUN /obj/PLANET_1 /obj/PLANET_2 /obj/PLANET_3 /obj/RING /obj/CARRIER /obj/HOUSING /obj/STAGE /obj/BACKGROUND /obj/KEY /obj/FILL /obj/RIM /obj/TOP /obj/FRONT /obj/CAM_HERO`
- Force Objects: `/obj/SUN /obj/PLANET_1 /obj/PLANET_2 /obj/PLANET_3 /obj/RING /obj/CARRIER /obj/HOUSING /obj/STAGE /obj/BACKGROUND /obj/KEY /obj/FILL /obj/RIM /obj/TOP /obj/FRONT /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/BRASS`（principledshader::2.0）
- `/mat/STEEL`（principledshader::2.0）
- `/mat/FACE_STEEL`（principledshader::2.0）
- `/mat/ETCH`（principledshader::2.0）
- `/mat/BLACK`（principledshader::2.0）
- `/mat/STONE`（principledshader::2.0）
- `/mat/IVORY`（principledshader::2.0）
- `/mat/RED`（principledshader::2.0）
- `/mat/CYAN`（principledshader::2.0）
- `/mat/LAMP`（principledshader::2.0）
- `/mat/SKY`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 1件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001343、平均表示輝度比 1.000011。

注意:
- フォントノードの参照名 Lato。別環境で表示差があれば Lato フォントを使用してください。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
