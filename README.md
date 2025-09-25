# HexSoftwares_Covid19_Analysis 🦠

## Overview 🎉
This professional portfolio project analyzes global Covid-19 data, focusing on Pakistan, as a modern, interactive web app built with Streamlit. It features data previews, visualizations, and custom insights in a dark-themed, responsive interface with animations and lazy loading.

## Features ✨
- **Responsive Design**: Optimized for mobile and desktop.
- **Dark Theme**: Sleek UI with purple/blue accents.
- **Animations**: Fade-ins and hover effects for buttons.
- **Lazy Loading**: Efficient image/plot rendering via caching.
- **Pages**: Home, Data Overview, Analysis, Insights.

## Installation 🛠️
1. Clone the repository: `git clone https://github.com/muzamal478/HexSoftwares_Covid19_Analysis.git`
2. Create a virtual environment: `python -m venv env` and activate it.
3. Install dependencies: `pip install -r requirements.txt`
4. Run the app: `streamlit run app.py`

## Usage 📖
- Navigate using the sidebar to:
  - **Home**: Project introduction.
  - **Data Overview**: Preview dataset and statistics.
  - **Analysis**: Visualize cases, deaths, and vaccinations.
  - **Insights**: Filter data for custom trends.

## Dataset 📊
- Source: https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv
- Columns: date, location, new_cases, new_deaths, total_vaccinations, etc.

## Deployment 🌐
Deploy to Streamlit Sharing:
1. Sign up at https://share.streamlit.io.
2. Connect your GitHub account.
3. Select this repo, set `app.py` as the main file, and deploy.
4. Share the live URL (e.g., https://hexSoftwares-covid19-analysis.streamlit.app).

## File Structure 📁

HexSoftwares_Covid19_Analysis/
├── app.py
├── pages/
│   ├── data_overview.py
│   ├── analysis.py
│   └── insights.py
├── .streamlit/
│   └── config.toml
├── requirements.txt
└── README.md


## Contributions 🤝
Fork and submit pull requests for improvements!

## License 📄
MIT License.

## Author 👨‍💻
Muzamal Asghar | Data Science Intern @ Hex Softwares