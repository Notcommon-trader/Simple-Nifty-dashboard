import streamlit as st
import yfinance as yf
import pandas as pd
import datetime

# Page settings for mobile optimization
st.set_page_config(
    page_title="NIFTY Live",
    page_icon="📊",
    layout="centered",  # better for mobile screens
)

st.markdown(
    "<h1 style='text-align: center;'>📈 NIFTY 50 Dashboard</h1>",
    unsafe_allow_html=True
)

# Date range: 3 years
symbol = "^NSEI"
end = datetime.date.today()
start = end - datetime.timedelta(days=3*365)

# Download NIFTY data
with st.spinner("Fetching latest NIFTY data..."):
    df = yf.download(symbol, start=start, end=end)

# Display latest price
latest_price = df['Close'][-1]
st.metric(label="NIFTY 50", value=f"{latest_price:,.2f}")

# Line chart
st.subheader("📊 Last 3 Years Performance")
st.line_chart(df['Close'])

# Data table (scrollable for mobile)
with st.expander("📋 View Historical Data"):
    st.dataframe(df.tail(30))
