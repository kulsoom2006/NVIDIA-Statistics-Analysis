import streamlit as st
import pandas as pd
import plotly.express as px

st.title("NVIDIA Dashboard")

df = pd.read_csv("NVDA.csv")
df['Daily_Return'] = df['Close'].pct_change() * 100

st.metric("Mean Return", f"{df['Daily_Return'].mean():.2f}%")
st.metric("Risk (Std Dev)", f"{df['Daily_Return'].std():.2f}%")

# Graph 1: Price
fig1 = px.line(df, x='Date', y='Close')
st.plotly_chart(fig1)

# Graph 2: Histogram
fig2 = px.histogram(df, x='Daily_Return', nbins=100)
st.plotly_chart(fig2)

# Graph 3: Volume vs Return
fig3 = px.scatter(df, x='Volume', y='Daily_Return')
st.plotly_chart(fig3)