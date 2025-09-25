import streamlit as st

# Custom CSS for animations, styling, and overlays
st.markdown("""
<style>
    /* Global styling */
    body { font-family: 'Roboto', sans-serif; color: #FAFAFA; }
    .stApp { background-color: #00172B; }
    /* Fade-in animation */
    @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
    .fade-in { animation: fadeIn 2s; }
    /* Button styling with hover animation */
    .stButton > button { background-color: #E694FF; color: #00172B; border: none; padding: 10px 20px; border-radius: 5px; transition: transform 0.3s; }
    .stButton > button:hover { transform: scale(1.05); }
    /* Overlay for header */
    .header-overlay { position: relative; text-align: center; color: white; }
    .header-overlay img { width: 100%; height: auto; opacity: 0.6; }
    .header-text { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 780px; }
    /* Footer */
    .footer { text-align: center; padding: 10px; background-color: #0083B8; color: #FAFAFA; }
</style>
""", unsafe_allow_html=True)

# Header with overlay image (lazy loading via Streamlit)
st.markdown('<div class="header-overlay fade-in">', unsafe_allow_html=True)
st.image("images/Coronavirus_picture.jpg", use_container_width=True)
st.markdown('<div class="header-text"><h1></h1><h1></h1><h1>Covid-19 Data Analysis Dashboard 🦠</h1><h1></h1><h1></h1></div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("Navigation 🧭")
st.sidebar.markdown("Explore Covid-19 data:")

# Content
st.write("### Welcome! 🎉")
st.write("This interactive web app analyzes global Covid-19 data, focusing on Pakistan. Explore dataset previews, visualizations, and custom insights in a responsive, dark-themed interface with animations.")
st.write("Use the sidebar to navigate through the app.")

# Footer
st.markdown('<div class="footer">© 2025 Muzamal Asghar | Hex Softwares Internship Project</div>', unsafe_allow_html=True)