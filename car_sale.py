from calendar import month_abbr

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Select your preferences and see data")
st.markdown("------------------")

df=pd.read_csv("car_sales_20_years.csv")
st.sidebar.header("Select contry and year")
con_list=df["Country"].unique()
sel_con=st.sidebar.selectbox("Select country",con_list)

start_year=int(df["Year"].min())
end_year=int(df["Year"].max())
sel_year=st.sidebar.slider("Select years: ",start_year,end_year,(start_year,end_year))

output=df[
    (df['Country']==sel_con)&
    (df['Year']>=sel_year[0])&
    (df['Year']<=sel_year[1])
]
st.subheader(f"car data for {sel_con} in year between {sel_year[0]} and {sel_year[1]}")

if not output.empty:
    sales=output["Total_Sales_Units"].sum()
    ev=output["EV_Sales_Units"].sum()
    ice = output["ICE_Sales_Units"].sum()
    evm = output["EV_Market_Share_Pct"].sum()
    avg=output["Average_Price_USD"].sum()
    row=output.iloc[0]
    col1,col2,col3,col4,col5=st.columns(5)
    with col1:
        st.metric(label="Total_Sales_Units",value=f"{sales:,}")
    with col2:
        st.metric(label="EV_Sales_Units",value=f"{ev:,}")
    with col3:
        st.metric(label="ICE_Sales_Units",value=f"{ice:,}")
    with col4:
        st.metric(label="EV_Market_Share_Pct",value=f"{evm:,}")
    with col5:
        st.metric(label="Average_Price_USD",value=f"{avg:,}")
    st.markdown("--------------------")
    if st.checkbox("Show full data"):
        st.dataframe(output)

else:
    st.error("no matching data is found")