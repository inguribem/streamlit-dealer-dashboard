import streamlit as st
from utils.vin_api import decode_vin

if st.session_state.get("authentication_status") != True:
    st.switch_page("app.py")

st.title("Vehicle Specifications")

vin = st.text_input("VIN")

if st.button("Get Specs"):

    data = decode_vin(vin)

    fields = [
        "Make",
        "Model",
        "Model Year",
        "Body Class",
        "Engine Cylinders",
        "Fuel Type - Primary"
    ]

    specs = {f: data.get(f, "N/A") for f in fields}

    st.table(specs)