import streamlit as st
from streamlit_option_menu import option_menu

import dashboard_ui
import add_update_ui
import analytics_ui

from styles import load_css


# -------------------- PAGE CONFIG --------------------

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(load_css(), unsafe_allow_html=True)

# -------------------- CUSTOM CSS --------------------

st.markdown("""
<style>

[data-testid="stSidebar"]{
    background-color:#111827;
}

[data-testid="stSidebar"] *{
    color:white;
}

.main{
    background-color:#0F172A;
}

h1,h2,h3{
    color:white;
}

</style>
""", unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------

with st.sidebar:

    st.markdown("# 💰 Expense Tracker")

    selected = option_menu(
        menu_title=None,
        options=[
            "Dashboard",
            "Add / Update",
            "Analytics"
        ],
        icons=[
            "house",
            "pencil-square",
            "bar-chart"
        ],
        default_index=0
    )

# -------------------- MAIN PAGE --------------------


if selected == "Add / Update":
    add_update_ui.add_update_tab()

elif selected == "Analytics":
    analytics_ui.analytics_tab()

elif selected == "Dashboard":
    dashboard_ui.dashboard_tab()
