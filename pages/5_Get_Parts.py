import streamlit as st
import requests
import pandas as pd

st.title("Get Vehicle Parts (Simulado)")

vin = st.text_input("Ingrese VIN")
st.caption("Example: 1HGCM82637A000001")

if vin and st.button("Obtener partes"):
    url = f"https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVin/{vin}?format=json"
    try:
        r = requests.get(url)
        r.raise_for_status()
        data = r.json()

        # Filtrar variables que se pueden considerar como "partes/componentes"
        parts = ["Engine Model","Engine Manufacturer","Engine Cylinders",
                 "Fuel Type - Primary","Transmission Style","Body Class"]

        resultados = {item['Variable']: item['Value'] for item in data['Results'] if item['Value']}
        parts_info = {p: resultados.get(p,"N/A") for p in parts}

        df = pd.DataFrame(parts_info.items(), columns=["Parte / Componente","Valor"])
        st.dataframe(df)

    except Exception as e:
        st.error(f"Error al consultar el VIN: {e}")