# Houdini × AI 100

Houdiniアドベントカレンダー2026 1日目の記事「HoudiniとAI」の実験ページです。

## 展示・研究サイト

公開予定URL: https://jyouryuusui.github.io/houdini100ai/

- [最終作品一覧](docs/gallery/index.html) — 100点のサムネイルと作品別詳細
- [MantraからSolarisへ](docs/migration/index.html) — 原版・移行テスト・最終版の比較
- [制作の狙い](docs/intent/index.html) — 表現意図・技術・観察点
- [計測と検証](docs/metrics/index.html) — 時間・輝度比・作品別CSV/JSON
- [AIと人間の協業](docs/workflow/index.html) — MCP・hython・CMD・ディレクション

静的サイトの公開対象は `docs/` です。各ページは相対パスを使用し、GitHub Pagesのリポジトリ配下でも動作します。画像はWebPに変換し、一覧は最大480pxのサムネイルを遅延読込、作品詳細のみ大きな画像を使用します。公開ファイルにはHIP、EXR、元のログ、ローカルパスを含めていません。

## ローカルプレビュー

```powershell
python -m http.server 8000 --directory docs
```

http://localhost:8000/

## 再生成（制作環境のみ）

```powershell
python -m pip install Pillow beautifulsoup4
python scripts/build.py
```

生成には公開していない制作元データが必要です。完成したdocsは追加依存なしで公開可能です。

## GitHub Pages

Settings > Pages > Build and deployment > Deploy from a branch > main /docs を指定してください。

計測値は記録された成功レシートに基づきます。欠測は補完しません。AIによる技術・画像レビューは人間による個別承認や外部の独立評価と区別しています。
