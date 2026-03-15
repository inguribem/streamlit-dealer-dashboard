import streamlit as st
import requests
import pandas as pd

st.title("MarketCheck - Market Data")

api_key = st.secrets.get("MARKETCHECK_API_KEY")

vin = st.text_input("Ingrese VIN")
make = st.text_input("Marca (si no hay VIN)")
model = st.text_input("Modelo (si no hay VIN)")
year = st.text_input("Año (si no hay VIN)")

st.caption("Si proporciona VIN, se usará; de lo contrario, se usará Make/Model/Year")

if st.button("Buscar datos de mercado"):

    # Validación
    if vin:
        url = f"https://api.marketcheck.com/v2/search/car/active?api_key={api_key}&vin={vin}"
    elif make and model and year:
        url = f"https://api.marketcheck.com/v2/search/car/active?api_key={api_key}&make={make}&model={model}&year={year}"
    else:
        st.error("Debe ingresar VIN o Marca, Modelo y Año.")
        url = None

    # Solo llamamos a la API si url está definido
    if url:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()

            listings = data.get("listings", [])
            if listings:
                df = pd.DataFrame(listings)
                cols = ["vin","year","make","model","trim","price","miles","dealer_name","city","state"]
                available_cols = [c for c in cols if c in df.columns]
                st.dataframe(df[available_cols])
            else:
                st.info("No se encontraron vehículos para los parámetros proporcionados.")

        except requests.exceptions.RequestException as e:
            st.error(f"No se pudo conectar a MarketCheck API: {e}")