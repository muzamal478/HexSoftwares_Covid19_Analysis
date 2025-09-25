import streamlit as st
import pandas as pd

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv")
    df['new_cases'].fillna(0, inplace=True)
    df['new_deaths'].fillna(0, inplace=True)
    df['total_vaccinations'].fillna(0, inplace=True)
    return df

df = load_data()

st.title("Custom Insights 🔍")
st.write("Filter data to uncover trends and correlations.")

# Filters
countries = df['location'].unique()
selected_country = st.selectbox("Select Country", countries, index=list(countries).index('Pakistan'))
date_range = st.slider("Select Date Range", 
                       min_value=pd.to_datetime(df['date']).min().date(), 
                       max_value=pd.to_datetime(df['date']).max().date(), 
                       value=(pd.to_datetime('2020-01-01').date(), pd.to_datetime('2023-12-31').date()))

# Filter data
filtered_data = df[(df['location'] == selected_country) & 
                  (pd.to_datetime(df['date']).dt.date >= date_range[0]) & 
                  (pd.to_datetime(df['date']).dt.date <= date_range[1])]

st.subheader("Filtered Data")
st.dataframe(filtered_data[['date', 'new_cases', 'new_deaths', 'total_vaccinations']], use_container_width=True)

# Insights
st.subheader("Key Insights")
st.write(f"**Total Cases**: {filtered_data['new_cases'].sum():,.0f}")
st.write(f"**Total Deaths**: {filtered_data['new_deaths'].sum():,.0f}")
st.write(f"**Max Vaccinations**: {filtered_data['total_vaccinations'].max():,.0f}")