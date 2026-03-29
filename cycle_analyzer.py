import streamlit as st
import yfinance as yf
import mplfinance as mpf
import pandas as pd
from datetime import datetime
from dateutil.relativedelta import relativedelta

st.set_page_config(layout="wide")
st.title("StockCycle - 権利日サイクル分析")

# サイドバー設定
st.sidebar.header("分析設定")
# --- サイドバーに取引所選択を追加 ---

# 1. 銘柄番号（数字4桁）だけを入力してもらう
ticker_num = st.sidebar.text_input("銘柄コード (数字4桁)", "")

# 2. 取引所をリストから選択
market_options = {
    "東証 (T)": ".T",
    "福証 (F)": ".F",
    "名証 (N)": ".N",
    "札証 (S)": ".S"
}
selected_market = st.sidebar.selectbox("取引所を選択", list(market_options.keys()))

# 3. 結合して yfinance 用のコードを作る
ticker = f"{ticker_num}{market_options[selected_market]}"

st.sidebar.write(f"現在の指定: **{ticker}**")

div_months = st.sidebar.multiselect("権利確定月", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], default=[3, 9])
num_periods = st.sidebar.slider("比較する期数", 2, 6, 6)
lookback_months = st.sidebar.slider("権利日前、何ヶ月分を表示するか", 1, 6, 6)

if st.sidebar.button("サイクルを比較表示"):
    # 銘柄名を表示
    try:
        company_info = yf.Ticker(ticker)
        stock_name = company_info.info.get("longName", "N/A")
        st.info(f"📈 銘柄名: {stock_name}")
    except:
        pass
    
    # 広めにデータを取得
    data = yf.download(ticker, period="5y")
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    # 現在から遡って、指定した月の末日（権利日目安）を探す
    targets = []
    current = datetime.now()
    
    # 過去に遡ってターゲットとなる月を特定
    check_date = current
    while len(targets) < num_periods:
        if check_date.month in div_months:
            # その月の末日を権利日と仮定
            end_date = check_date.replace(day=1) + relativedelta(months=1, days=-1)
            if end_date < current: # 未来のデータは取れないので
                start_date = end_date - relativedelta(months=lookback_months)
                targets.append((start_date, end_date))
        check_date -= relativedelta(months=1)

    # チャートを並べて表示
    st.subheader(f"📊 {ticker} : 過去 {num_periods} 回分の権利日前の動き")
    
    # 2列ずつ表示
    cols = st.columns(2)
    for i, (s, e) in enumerate(targets):
        with cols[i % 2]:
            st.write(f"**【第{i+1}期】 {s.strftime('%Y/%m')} 〜 {e.strftime('%Y/%m')}**")
            period_data = data[s:e]
            
            if not period_data.empty:
                # チャートの描画
                fig, axlist = mpf.plot(
                    period_data, 
                    type='candle', 
                    style='charles',
                    mav=(5, 25),
                    volume=True,
                    returnfig=True,
                    figsize=(10, 6),
                    # --- ここを追加：横軸のフォーマットを「月/日」に固定 ---
                    datetime_format='%m/%d', 
                    # ラベルが重ならないように回転
                    xrotation=0, 
                    # 余白を調整してレイアウトを揃える
                    tight_layout=True 
                )

                # タイトルの表示（年も削ってスッキリさせる）
                st.write(f"**【第{i+1}期】 {s.strftime('%m月')} 〜 {e.strftime('%m月')}**")
                st.pyplot(fig)
            else:
                st.warning("データがありません")