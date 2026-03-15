import streamlit as st
import requests
import pandas as pd

st.title("MarketCheck - Auction Inventory Search (Mejorado)")

api_key = st.secrets.get("MARKETCHECK_API_KEY")

st.subheader("Filtros de búsqueda")

# Filtros básicos
make = st.text_input("Marca")
model = st.text_input("Modelo")
year = st.text_input("Año (exacto)")
auction_name = st.text_input("Nombre de la subasta (opcional)")
zip_code = st.text_input("ZIP Code (opcional)")
radius = st.slider("Radio (millas)", 10, 500, 100)

# Filtros avanzados
min_year = st.number_input("Año mínimo", 1980, 2026, 2018)
max_price = st.number_input("Precio máximo", 0, 200000, 50000)

st.caption("Se requieren al menos Marca y Modelo para buscar.")

if st.button("Buscar vehículos en subastas"):

    if not make or not model:
        st.error("Por favor ingresa al menos Marca y Modelo.")
    else:
        # URL **correcta** para Auction Inventory Search
        base_url = "https://api.marketcheck.com/v2/search/car/auction/active"

        params = {
            "api_key": api_key,
            "make": make,
            "model": model,
            "year": year,
            "year_min": min_year,
            "price_max": max_price,
            "zip": zip_code,
            "radius": radius,
            "auction_name": auction_name
        }

        params = {k: v for k, v in params.items() if v}

        try:
            response = requests.get(base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            listings = data.get("listings", [])

            if listings:
                df = pd.DataFrame(listings)

                if "vdp_url" in df.columns:
                    df["Link"] = df["vdp_url"]

                cols = [
                    "vin",
                    "year",
                    "make",
                    "model",
                    "trim",
                    "current_bid",
                    "miles",
                    "auction_name",
                    "city",
                    "state",
                    "Link"
                ]
                available_cols = [c for c in cols if c in df.columns]

                st.success(f"{len(df)} vehículos encontrados")
                st.dataframe(df[available_cols])

            else:
                st.warning("No se encontraron vehículos en subastas con esos filtros.")

        except requests.exceptions.RequestException as e:
            st.error(f"Error conectando con MarketCheck API: {e}")

