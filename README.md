# Houdini × AI 100

Houdiniアドベントカレンダー2026 1日目の記事「HoudiniとAI」の実験ページです。

## 展示・研究サイト

公開URL: https://jyouryuusui.github.io/houdini100ai/

- [最終作品一覧](https://jyouryuusui.github.io/houdini100ai/gallery/) — 100点のサムネイルと個別詳細
- [初稿100作品](https://jyouryuusui.github.io/houdini100ai/initial/) — 11月11日の制作初期画像
- [初稿と最終の比較](https://jyouryuusui.github.io/houdini100ai/evolution/) — 同じ作品番号で前後を比較
- [制作過程・ディレクション](https://jyouryuusui.github.io/houdini100ai/direction/) — 最大5枚の比較画像と指示の記録
- [MantraからSolarisへ](https://jyouryuusui.github.io/houdini100ai/migration/) — 移行直前原版・移行テスト・最終版
- [制作の狙い](https://jyouryuusui.github.io/houdini100ai/intent/) — 表現意図・技術・観察点
- [HIP・技術解説](https://jyouryuusui.github.io/houdini100ai/hip/) — 各作品のHIPと依存素材・Markdown・全ノード接続JSON
- [計測と検証](https://jyouryuusui.github.io/houdini100ai/metrics/) — 時間・輝度比・作品別CSV/JSON
- [AIと人間の協業](https://jyouryuusui.github.io/houdini100ai/workflow/) — MCP・hython・CMD・ディレクション

## ダウンロードと学習

各作品の `docs/works/番号/README.md` には制作の狙い、実際のノード構成・接続、個別の改善指示とAIレビュー、計測結果を収録。ZIP100件（合計約162.6MB）は[GitHub Releases](https://github.com/jyouryuusui/houdini100ai/releases/tag/solaris100-2026-12-01)で個別配布しています。Git履歴にはZIPを含めていません。ZIPはHoudini 22.0.466 / Indie (.hiplc) で作成した配布用HIPと選択フレームに必要な素材をセットにしたものです。絶対パスを相対化しています。元の制作HIPは保持し、公開版の再読込とノード構成の一致を検査しました。別ディレクトリに展開した全100件を同一PCで再レンダーし、採用静止画と比較しました。全アニメーションキャッシュは含まず、別PC・OS・GPUでの完全一致は未検証です。ファイルを開く際はHoudiniのライセンス区分やバージョンにご注意ください。

## サイト構成

公開対象は `docs/`。すべてのページは相対リンクを使い、GitHub Pagesのリポジトリ配下で動作します。WebP画像は一覧最大480px、遅延読込、詳細最大1280px。HIPのZIPは閲覧しただけではダウンロードされません。生ログ・EXRレンダー原版・個人用の作業ディレクトリは公開対象に含めていません（HIPに必要なHDRI等の素材は例外）。

## ローカル確認

```powershell
python -m http.server 8000 --directory docs
```

http://localhost:8000/

## 再生成（元制作データがある場合）

```powershell
python -m pip install Pillow beautifulsoup4
python scripts/build.py
python scripts/add_initial.py
# ネイティブHoudiniによるHIPノード／配布検証結果を用意した後
python scripts/add_hip_learning.py
python scripts/add_hip_index.py
python scripts/minimalize.py
python scripts/add_direction.py
python scripts/add_bilingual_titles.py
python scripts/verify.py
```

完成したdocsは追加依存なしで公開可能です。GitHub Settings > Pages > Deploy from a branch > main /docs を選択します。

## 計測・評価の範囲

成功レシートの実測値に基づきます。欠測は補完しません。AIによる技術・画像レビューは人間による個別承認や外部の独立評価と区別しています。
