import streamlit as st

if st.session_state.get("authentication_status") != True:
    st.switch_page("app.py")

st.title("Market Value")

st.info("Market value integration coming soon")

st.markdown("""
Future integrations:

• Kelley Blue Book  
• Carfax  
• AutoTrader  
""")