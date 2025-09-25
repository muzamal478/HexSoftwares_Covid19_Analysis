import streamlit as st
import pandas as pd

# Load data with caching for lazy loading
@st.cache_data
def load_data():
    return pd.read_csv("https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv")

df = load_data()

st.title("Data Overview 📋")
st.write("Preview and summarize the Covid-19 dataset.")

# Data preview
st.subheader("Dataset Preview")
st.dataframe(df.head(), use_container_width=True)

# Basic statistics
st.subheader("Basic Statistics")
st.write("**Total Rows**: {}".format(len(df)))
st.write("**Columns**: {}".format(", ".join(df.columns)))
st.write("**Countries Covered**: {}".format(df['location'].nunique()))

# Filter for Pakistan
pakistan_data = df[df['location'] == 'Pakistan']
st.subheader("Pakistan Data Snapshot")
st.dataframe(pakistan_data[['date', 'new_cases', 'new_deaths', 'total_vaccinations']].head(), use_container_width=True)