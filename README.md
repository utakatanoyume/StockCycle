# StockCycle - 権利日サイクル分析

日本株の権利日（配当金や株主優待の確定月）周辺の株価の変動パターンを可視化・分析するStreamlitアプリケーションです。

## 機能

- **銘柄検索**: 4桁の株式コードと取引所を選択
- **権利確定月の選択**: 分析対象とする権利確定月を複数選択可能
- **サイクル比較**: 複数の権利日前の同じ期間のチャートを並べて表示
- **テクニカル指標**: 移動平均線（5日、25日）とボリュームを表示

## 対応取引所

- 東証 (T)
- 福証 (F)
- 名証 (N)
- 札証 (S)

## セットアップ

### 必要な環境
- Python 3.9以上
- pip

### インストール

```bash
# リポジトリをクローン
git clone https://github.com/utakatanoyume/StockCycle.git
cd StockCycle

# 依存パッケージをインストール
pip install -r requirements.txt
```

### 必要なライブラリ
- streamlit
- yfinance
- mplfinance
- pandas
- python-dateutil

## 使用方法

```bash
streamlit run cycle_analyzer.py
```

ブラウザで自動的に `http://localhost:8501` が開きます。

### 操作手順

1. **サイドバー**で銘柄コードと取引所を選択
2. 権利確定月をチェック
3. 比較期数と表示期間を調整
4. 「サイクルを比較表示」ボタンをクリック

## ファイル構成

```
StockCycle/
├── cycle_analyzer.py      # メインアプリケーション
├── variable_chart.py      # チャート生成ユーティリティ
├── chart.command          # 実行スクリプト
├── README.md              # このファイル
├── .gitignore             # [NEW] Git除外設定
└── .vscode/               # VS Code設定
```

## 使用データ

- **データ取得元**: Yahoo Finance（yfinance）
- **期間**: 過去5年分
- **頻度**: 日足データ

## ライセンス

MIT License

## 作成者

utakatanoyume
