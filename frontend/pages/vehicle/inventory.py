import streamlit as st
import requests
import pandas as pd
import os

API_URL = os.getenv("API_URL","http://localhost:8000")

def app():

    st.title("Vehicle Inventory")

    vin = st.text_input("VIN")
    make = st.text_input("Make")
    model = st.text_input("Model")

    if st.button("Search Inventory"):

        params = {}

        if vin:
            params["vin"] = vin

        if make:
            params["make"] = make

        if model:
            params["model"] = model

        r = requests.get(f"{API_URL}/vehicles/inventory", params=params)

        data = r.json()

        if len(data) > 0:

            df = pd.DataFrame(data)

            st.dataframe(df, use_container_width=True)

        else:

            st.warning("No vehicles found")

