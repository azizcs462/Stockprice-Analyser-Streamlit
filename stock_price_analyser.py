import yfinance as yf
import streamlit as st
import datetime

# ✅ Only use start, end, and interval
st.write(
    """
    ##  Stock Data
    
    """
)

#sett start date input
col1,col2,col3 = st.columns(3)

with col1:
    ticker_symbol = st.text_input("Stock Symbol","AAPL",key="placeholder")



with col2:
    start_date = st.date_input("Start Date",datetime.date(2019,1,1))

with col3:
    end_date = st.date_input("End Date",datetime.date(2022,12,31))


ticker_data = yf.Ticker(ticker_symbol)


st.write(
    f"""
    ## {ticker_symbol}'s EOD Price
    
    """
)

ticker_df = ticker_data.history(
    start=f"{start_date}",
    end=f"{end_date}",
    interval="1d"
)
st.dataframe(ticker_df)

#showing closing price


st.write(
    f"""
    ## {ticker_symbol}'s Daily Closing Price
    
    """
)
st.line_chart(ticker_df.Close,color='#101828')
