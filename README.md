# Colour Checker Detection

カラーチェッカー（色見本）を画像から自動検出し、各色パッチを解析するPythonプロジェクトです。

## 機能

- 画像からカラーチェッカーの自動検出
- 各色パッチの色値抽出
- 検出結果の可視化（マスクオーバーレイ）
- 複数の画像の一括処理

## 必要条件

- Python 3.12以上
- uv（Python パッケージマネージャー）

## インストール

### 1. uvのインストール

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Cargo (Rust)
cargo install --git https://github.com/astral-sh/uv uv
```

### 2. プロジェクトのセットアップ

```bash
# プロジェクトのクローン
git clone <リポジトリURL>
cd colour-checker
```

## 使用方法

### 基本的な使用方法

1. `images/` ディレクトリに解析したい画像（PNG形式）を配置
2. 以下のコマンドでスクリプトを実行

```bash
uv run main.py
```

### 実行結果

- `output_image_1.png`, `output_image_2.png`, ... として結果画像が生成されます
- 各画像にはカラーチェッカーの検出領域がマスクで表示されます

## プロジェクト構造

```
colour-checker/
├── main.py              # メインスクリプト
├── pyproject.toml       # プロジェクト設定ファイル
├── uv.lock             # 依存関係ロックファイル
├── README.md           # このファイル
├── images/             # 入力画像ディレクトリ
│   ├── chart_sample_01.png
│   ├── chart_sample_02.png
│   ├── macbeth_1.png
│   └── ...
└── output_image_*.png  # 出力画像（実行後に生成）
```

## 主要な依存関係

- `colour-science`: 色彩科学計算ライブラリ
- `colour-checker-detection`: カラーチェッカー検出機能
- `opencv-python`: 画像処理
- `numpy`: 数値計算
- `pillow`: 画像入出力
- `click`: コマンドライン引数処理

## 開発

### 開発環境のセットアップ

```bash
# 開発モードでインストール
uv sync --dev

```

### 新しい依存関係の追加

```bash
# プロダクション依存関係
uv add <パッケージ名>

# 開発依存関係
uv add --dev <パッケージ名>
```

### スクリプトの実行

```bash
# メインスクリプト実行
uv run  main.py

# または仮想環境内で
uv shell
python main.py
```

## 参考資料

- [colour-science ドキュメント](https://colour.readthedocs.io/)
- [colour-checker-detection GitHub](https://github.com/colour-science/colour-checker-detection)
- [uv ドキュメント](https://docs.astral.sh/uv/)