import streamlit as st
import requests
import pandas as pd

st.title("Recall Check")

vin = st.text_input("Ingrese VIN para buscar recalls")

if vin and st.button("Buscar Recall"):
    url = f"https://api.nhtsa.gov/recalls/recallsByVehicle?vin={vin}"
    try:
        r = requests.get(url)
        r.raise_for_status()
        data = r.json()
        if data["results"]:
            df = pd.DataFrame(data["results"])
            st.dataframe(df)
        else:
            st.success("No hay recalls registrados.")
    except Exception as e:
        st.error(f"Error al consultar la API: {e}")