import streamlit as st
import plotly.express as px
import pandas as pd

@st.cache_data
def load_data(file):
    return pd.read_csv(file)

@st.cache_data
def get_columns(df):
    return df.columns.tolist()

st.subheader("File Uploader")
file = st.file_uploader("Please upload a csv file",type=["csv"])



if file:
    df = load_data(file)           #Before caching it was df = pd.read_csv(file) but we have created a function load_data
    st.subheader("Data Preview")
    st.dataframe(df)

    st.sidebar.header("⚙️ Chart Controls")

    chart_type = st.sidebar.selectbox(
        "Select Chart Type",
        ["Bar", "Line", "Scatter", "Histogram", "Box"]
    )

    columns = get_columns(df)   #It was df.columns.tolist() before caching

    x_axis = st.sidebar.selectbox("Select X-axis", columns)
    y_axis = st.sidebar.selectbox("Select Y-axis", columns)

    color = st.sidebar.selectbox("Color (Optional)", [None] + columns)

    st.subheader("📈 Visualization")

    if chart_type == "Bar":
        fig = px.bar(df, x=x_axis, y=y_axis, color=color)

    elif chart_type == "Line":
        fig = px.line(df, x=x_axis, y=y_axis, color=color)

    elif chart_type == "Scatter":
        fig = px.scatter(df, x=x_axis, y=y_axis, color=color)

    elif chart_type == "Histogram":
        fig = px.histogram(df, x=x_axis, color=color)

    elif chart_type == "Box":
        fig = px.box(df, x=x_axis, y=y_axis, color=color)

    st.plotly_chart(fig, use_container_width=True)

    

else:
    st.info("Please upload a CSV file")

col1, col2 = st.columns([6, 1])  # adjust ratio for spacing
with col2:
    if st.button("Clear Cache"):
        st.cache_data.clear()
        st.success("Cache Cleared!")
        st.rerun()

