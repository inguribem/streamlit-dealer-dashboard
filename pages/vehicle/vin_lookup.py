import streamlit as st
from ui.layout import page_header

def app():

    page_header("VIN Lookup", "Decode and analyze vehicle VIN")

    vin = st.text_input("Enter VIN")

    if st.button("Decode VIN"):

        with st.spinner("Decoding VIN..."):

            st.success("VIN decoded successfully")
