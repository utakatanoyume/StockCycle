import streamlit as st
import yfinance as yf
import mplfinance as mpf
import pandas as pd
from datetime import datetime, timedelta

st.set_page_config(layout="wide") # 画面を広く使う
st.title("My Stock Chart Analyzer")

# --- サイドバーの設定 ---
st.sidebar.header("設定")
ticker = st.sidebar.text_input("銘柄コード (例: 9432.T)", "9432.T")

# 日付選択（デフォルトは今日から1年前〜今日）
today = datetime.today()
last_year = today - timedelta(days=365)

st.sidebar.subheader("表示期間")
start_date = st.sidebar.date_input("開始日", last_year)
end_date = st.sidebar.date_input("終了日", today)

# 念のため終了日が開始日より前にならないようにチェック
if start_date > end_date:
    st.sidebar.error("開始日は終了日より前に設定してください。")

if st.sidebar.button("チャートを表示"):
    try:
        # 1. データ取得 (startとendで指定)
        data = yf.download(ticker, start=start_date, end=end_date)
        
        if data.empty:
            st.error("指定された期間のデータが見つかりませんでした。")
        else:
            # 2. データのクリーニング（マルチインデックス対策）
            if isinstance(data.columns, pd.MultiIndex):
                data.columns = data.columns.get_level_values(0)
            
            cols = ['Open', 'High', 'Low', 'Close', 'Volume']
            data = data[cols].apply(pd.to_numeric, errors='coerce')
            data = data.dropna()
            
            if data.empty:
                st.error("有効な数値データがありません。")
            else:
                st.subheader(f"📊 {ticker} のチャート ({start_date} 〜 {end_date})")
                
                # 3. チャートの描画
                # fill_betweenで上昇/下落の色を調整
                fig, axlist = mpf.plot(
                    data, 
                    type='candle', 
                    style='charles',
                    mav=(5, 25, 75), # 75日線も追加（長期トレンド用）
                    volume=True, 
                    returnfig=True,
                    figsize=(14, 10),
                    panel_ratios=(6, 2) # チャートと出来高の比率
                )
                st.pyplot(fig)
                
                # 統計情報の表示
                col1, col2, col3 = st.columns(3)
                col1.metric("期間内最高値", f"{data['High'].max():,.1f} 円")
                col2.metric("期間内最安値", f"{data['Low'].min():,.1f} 円")
                col3.metric("期間騰落率", f"{((data['Close'][-1] / data['Close'][0]) - 1) * 100:.2f} %")

    except Exception as e:
        st.error(f"エラーが発生しました: {e}")