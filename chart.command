#!/bin/bash
# ファイルがあるディレクトリに移動
cd "$(dirname "$0")"

# Streamlitを起動
# 環境に合わせて python3 -m streamlit ... と書くのが確実です
python3 -m streamlit run cycle_analyzer.py