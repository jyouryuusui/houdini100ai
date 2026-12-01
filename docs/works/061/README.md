# 061 The Mobius Library

![最終作品](../../assets/works/061/final.webp)

## 制作の狙い
メビウス帯のひねりと一面性を、発光する縁と空間構図で見せる。

- 技術・観察点: メビウス帯のパラメトリック曲面、一面性、継ぎ目頂点の溶接、縁の発光線。
- この作例から学ぶこと: 光る縁を追うと、メビウス帯のひねりと途切れないつながりを、どの視点で読みやすいか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Mobius Library。最終: The Mobius Library。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Volumetric ring silhouette, paper and colored spines clearer without washing out plum background; courier preserved.

表示輝度比 1.29（最終／Mantra原版）。最終レンダー実測 8.00 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **342**。Manager 9 / Object 39 / Sop 256 / Driver 6 / Vop 29 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CAM_061_VELLUM02（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/VELLUM061_HERO02（取込対象） | 2 | file×1, python×1 |
| /obj/VELLUM061_FROZEN_COURIER03（取込対象） | 1 | file×1 |
| /obj/VELLUM061_CYC02（取込対象） | 1 | box×1 |
| /obj/ASSET（履歴等） | 129 | color×26, material×26, xform×23, box×20, polybevel::3.0×20 |
| /obj/MOBIUS_LIBRARY（履歴等） | 61 | file×16, normal×16, material×16, polybevel::3.0×6, xform×4 |
| /obj/ARCHIVE_COURIER（履歴等） | 12 | box×3, material×3, xform×2, polybevel::3.0×1, merge×1 |
| /obj/BOUNDARY_PROBE（履歴等） | 4 | sphere×1, xform×1, material×1, normal×1 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_FOCUS（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_ORIENTATION（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/EXTENDED_HALL（履歴等） | 3 | box×1, material×1, normal×1 |
| /obj/CAM_COURIER（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FOCUS_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/DIAG_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FOCUS_KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FOCUS_FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FOCUS_RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FOCUS_TOP_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/TRACKING_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/BOOK_REFLECTION_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/WALL_WASH_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 48 | 材質割当 |
| xform | 35 | 配置・回転・スケールの調整 |
| polybevel::3.0 | 27 | エッジを面取りし反射の輪郭を作る |
| color | 26 | 色属性の設定 |
| box | 25 | 基礎プリミティブ |
| file | 23 | 外部ジオメトリを読み込む |
| add | 22 | 点・線の生成／接続 |
| normal | 20 | 法線の調整 |
| control | 13 | ノードのパラメータ・接続先を確認 |
| merge | 5 | 複数の構造を合成 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| polywire | 2 | ノードのパラメータ・接続先を確認 |
| sphere | 2 | 球状形状 |
| tube | 1 | 円筒・管状形状 |
| torus | 1 | 環状形状 |
| blast | 1 | ノードのパラメータ・接続先を確認 |
| python | 1 | Pythonによるカスタム処理 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_061_VELLUM02/file1`（file）。外部ジオメトリを読み込む。
- `/obj/VELLUM061_HERO02/FROZEN_ARCHIVE` → `/obj/VELLUM061_HERO02/VELLUM02_LIBRARY_ONLY`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/VELLUM061_HERO02 /obj/VELLUM061_FROZEN_COURIER03 /obj/VELLUM061_CYC02 /obj/VELLUM061_PARCHMENT02 /obj/VELLUM061_SLATE_FILL02 /obj/VELLUM061_BRONZE_SEAM02 /obj/CAM_061_VELLUM02`
- Force Objects: `/obj/VELLUM061_HERO02 /obj/VELLUM061_FROZEN_COURIER03 /obj/VELLUM061_CYC02 /obj/VELLUM061_PARCHMENT02 /obj/VELLUM061_SLATE_FILL02 /obj/VELLUM061_BRONZE_SEAM02 /obj/CAM_061_VELLUM02`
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
- `/mat/FOCUS_topology`（principledshader::2.0）
- `/mat/FOCUS_bronze`（principledshader::2.0）
- `/mat/FOCUS_shelves`（principledshader::2.0）
- `/mat/FOCUS_pages`（principledshader::2.0）
- `/mat/FOCUS_book_ink`（principledshader::2.0）
- `/mat/FOCUS_book_rust`（principledshader::2.0）
- `/mat/FOCUS_book_teal`（principledshader::2.0）
- `/mat/FOCUS_book_cream`（principledshader::2.0）
- `/mat/FOCUS_boundary`（principledshader::2.0）
- `/mat/FOCUS_floor`（principledshader::2.0）
- `/mat/FOCUS_wall`（principledshader::2.0）
- `/mat/FOCUS_ceiling`（principledshader::2.0）
- `/mat/FOCUS_lightpanel`（principledshader::2.0）
- `/mat/FOCUS_people`（principledshader::2.0）
- `/mat/FOCUS_desk`（principledshader::2.0）
- `/mat/FOCUS_floor_inlay`（principledshader::2.0）
- `/mat/FOCUS_courier`（principledshader::2.0）
- `/mat/FOCUS_red`（principledshader::2.0）
- `/mat/FOCUS_boundary_probe`（principledshader::2.0）
- `/mat/VELLUM061_SLATE02`（principledshader::2.0）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 81。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 20件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001993、平均表示輝度比 0.999982。
配布コピーのUSDステージ検査: PASS（102 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- topology.obj (374,059 bytes)
- bronze.obj (1,950,781 bytes)
- shelves.obj (135,742 bytes)
- pages.obj (701,612 bytes)
- book_ink.obj (272,187 bytes)
- book_rust.obj (151,872 bytes)
- book_teal.obj (186,052 bytes)
- book_cream.obj (71,858 bytes)
- boundary.obj (488,194 bytes)
- floor.obj (441 bytes)
- wall.obj (22,037 bytes)
- ceiling.obj (4,088 bytes)
- lightpanel.obj (6,479 bytes)
- people.obj (17,239 bytes)
- desk.obj (1,210 bytes)
- floor_inlay.obj (11,579 bytes)
- fixed_F81_OUT.geo (36,097,223 bytes)
- F81_ARCHIVE_COURIER.geo (25,709 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
