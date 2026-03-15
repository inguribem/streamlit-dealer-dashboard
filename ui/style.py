import streamlit as st

def load_css():

    st.markdown("""
    <style>
    /* Padding general */
    .block-container {
        padding-top: 1.5rem;
    }

    /* Aumentar tamaño de métricas */
    [data-testid="stMetricValue"] {
        font-size: 28px;
        font-weight: 600;
    }

    /* Sidebar fondo oscuro + texto claro */
    [data-testid="stSidebar"] {
        background-color: #111827 !important;
        color: #E5E7EB !important;        /* color de texto */
    }

    /* Texto dentro del sidebar (labels, selects, inputs) */
    .css-1d391kg, .css-1d391kg * {
        color: #E5E7EB !important;
    }

    /* Títulos de sidebar */
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #E5E7EB !important;
    }

    </style>
    """, unsafe_allow_html=True)
