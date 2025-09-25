import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv")
    df['new_cases'].fillna(0, inplace=True)
    df['new_deaths'].fillna(0, inplace=True)
    df['total_vaccinations'].fillna(0, inplace=True)
    return df

df = load_data()

st.title("Data Visualizations 📊")
st.write("Explore trends in Covid-19 cases, deaths, and vaccinations.")

# Filter for Pakistan
pakistan_data = df[df['location'] == 'Pakistan']

# Visualizations
@st.cache_data
def plot_cases_deaths():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(pakistan_data['date'], pakistan_data['new_cases'], label='New Cases', color='#E694FF')
    ax.plot(pakistan_data['date'], pakistan_data['new_deaths'], label='New Deaths', color='#FF6B6B')
    ax.set_title("Covid-19 Cases and Deaths in Pakistan")
    ax.set_xlabel("Date")
    ax.set_ylabel("Count")
    ax.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    return fig

@st.cache_data
def plot_vaccinations():
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.lineplot(x='date', y='total_vaccinations', data=pakistan_data, color='#00DDEB', ax=ax)
    ax.set_title("Total Vaccinations in Pakistan")
    ax.set_xlabel("Date")
    ax.set_ylabel("Vaccinations")
    plt.xticks(rotation=45)
    plt.tight_layout()
    return fig

st.subheader("Cases and Deaths")
st.pyplot(plot_cases_deaths(), use_container_width=True)

st.subheader("Vaccinations")
st.pyplot(plot_vaccinations(), use_container_width=True)