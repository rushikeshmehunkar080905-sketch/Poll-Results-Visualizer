import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("poll_data.csv")

# Title
st.title("Poll Results Dashboard")

# Dataset preview
st.subheader("Dataset Preview")
st.dataframe(df.head())

# Product counts
product_counts = df['Selected_Product'].value_counts()

# Bar chart
fig = px.bar(
    x=product_counts.index,
    y=product_counts.values,
    labels={
        'x':'Product',
        'y':'Votes'
    },
    title='Product Preference'
)

st.plotly_chart(fig)

# Region-wise chart
fig2 = px.histogram(
    df,
    x='Region',
    color='Selected_Product',
    barmode='group',
    title='Region-wise Product Preference'
)

st.plotly_chart(fig2)