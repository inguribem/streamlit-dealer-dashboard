import streamlit as st

def load_css():

    st.markdown("""
    <style>

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #111827;
    }

    section[data-testid="stSidebar"] * {
        color: #F9FAFB !important;
    }

    /* Buttons */
    div.stButton > button {
        background-color: #2563EB;
        color: white;
        border-radius: 6px;
        border: none;
        padding: 8px 16px;
        font-weight: 500;
    }

    div.stButton > button:hover {
        background-color: #1D4ED8;
        color: white;
    }

    /* Selectbox dropdown */
    div[data-baseweb="select"] > div {
        background-color: white !important;
        color: black !important;
    }

    /* Selectbox label */
    label {
        color: #111827 !important;
        font-weight: 500;
    }

    /* Text input */
    input {
        color: black !important;
        background-color: white !important;
    }

    /* Dropdown menu items */
    ul[role="listbox"] li {
        color: black !important;
    }

    </style>
    """, unsafe_allow_html=True)
