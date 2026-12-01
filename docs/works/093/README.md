# 093 The Caustic Ribbon Chapel

![最終作品](../../assets/works/093/final.webp)

## 制作の狙い
位相の違う発光リボンを、礼拝堂の奥へ視線を運ぶ形にする。

- 技術・観察点: 位相の違う13本の発光リボンで礼拝堂状の空間を制作。コースティクスの光子計算ではない。
- この作例から学ぶこと: 光の帯だけで空間をつくるとき、反射や明暗が視線をどこへ導くか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Caustic Ribbon Chapel。最終: The Caustic Ribbon Chapel。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Linear 97%; full-size inspected, luminous warm-cool arch threads and subtle floor reflections, hard horizon faint but unobtrusive.

表示輝度比 0.97（最終／Mantra原版）。最終レンダー実測 6.76 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **270**。Manager 9 / Object 14 / Sop 231 / Driver 2 / Vop 11 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CAM_CHAPEL_PORTAL_093（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/CHAPEL_PORTAL_HERO_ONLY（取込対象） | 2 | object_merge×1, blast×1 |
| /obj/CHAPEL_REFLECTION_POOL（取込対象） | 1 | grid×1 |
| /obj/ASSET（履歴等） | 209 | color×49, material×49, add×27, xform×23, box×20 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CHAPEL_STUDY（履歴等） | 3 | object_merge×1, material×1, null×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 51 | 材質割当 |
| color | 49 | 色属性の設定 |
| add | 33 | 点・線の生成／接続 |
| xform | 25 | 配置・回転・スケールの調整 |
| box | 20 | 基礎プリミティブ |
| polybevel::3.0 | 20 | エッジを面取りし反射の輪郭を作る |
| polywire | 13 | ノードのパラメータ・接続先を確認 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| null | 3 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| file | 2 | 外部ジオメトリを読み込む |
| object_merge | 2 | ノードのパラメータ・接続先を確認 |
| tube | 1 | 円筒・管状形状 |
| torus | 1 | 環状形状 |
| normal | 1 | 法線の調整 |
| sphere | 1 | 球状形状 |
| blast | 1 | ノードのパラメータ・接続先を確認 |
| grid | 1 | 平面・格子 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_CHAPEL_PORTAL_093/file1`（file）。外部ジオメトリを読み込む。

### Scene Importの実指定
- Objects: `/obj/CHAPEL_PORTAL_HERO_ONLY /obj/CHAPEL_REFLECTION_POOL /obj/BACKGROUND /obj/KEY /obj/FILL /obj/RIM /obj/CAM_CHAPEL_PORTAL_093`
- Force Objects: `/obj/CHAPEL_PORTAL_HERO_ONLY /obj/CHAPEL_REFLECTION_POOL /obj/BACKGROUND /obj/KEY /obj/FILL /obj/RIM /obj/CAM_CHAPEL_PORTAL_093`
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
- `/mat/CHAPEL_SATIN`（principledshader::2.0）
- `/mat/CHAPEL_STONE_REFLECTION`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001187、平均表示輝度比 1.000021。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
