import streamlit as st
import streamlit_authenticator as stauth
import yaml
from yaml.loader import SafeLoader
import importlib
import sys
import os

# -----------------------
# Forzar ruta raíz para importar módulos
# -----------------------
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# -----------------------
# Configuración página
# -----------------------
st.set_page_config(
    page_title="Auto Market Intelligence",
    page_icon="🚗",
    layout="wide"
)

# -----------------------
# Cargar CSS
# -----------------------
from ui.style import load_css
load_css()

# -----------------------
# Login
# -----------------------
with open("config.yaml") as file:
    config = yaml.load(file, Loader=SafeLoader)

authenticator = stauth.Authenticate(
    config["credentials"],
    config["cookie"]["name"],
    config["cookie"]["key"],
    config["cookie"]["expiry_days"]
)

authenticator.login(location="main")

if st.session_state.get("authentication_status"):

    name = st.session_state["name"]
    st.sidebar.title("🚗 Auto Market Intelligence")
    st.sidebar.success(f"Welcome {name}")
    authenticator.logout("Logout", "sidebar")

    # -----------------------
    # Menú modular
    # -----------------------
    menu = {
        "Dashboard": "pages.dashboard",

        "Vehicle Intelligence": {
            "VIN Lookup": "pages.vehicle.vin_lookup",
            "Market Listings": "pages.vehicle.listings"
        },

        "Market Intelligence": {
            "Market Search": "pages.market.market_search",
            "Price Trends": "pages.market.price_trends"
        },

        "Auction Intelligence": {
            "Auction Inventory": "pages.auction.auction_inventory",
            "Auction Analytics": "pages.auction.auction_analytics"
        },

        "Dealer Tools": {
            "Profit Estimator": "pages.dealer.profit_estimator"
        }
    }

    section = st.sidebar.selectbox("Module", list(menu.keys()))

    if isinstance(menu[section], dict):
        page = st.sidebar.radio("Tool", list(menu[section].keys()))
        module_path = menu[section][page]
    else:
        module_path = menu[section]

    # -----------------------
    # Importar y ejecutar módulo seleccionado
    # -----------------------
    try:
        module = importlib.import_module(module_path)
        module.app()
    except ModuleNotFoundError:
        st.error(f"Module {module_path} not found. Please check the file and __init__.py")
    except AttributeError:
        st.error(f"Module {module_path} does not have an app() function.")

else:
    st.warning("Ingrese usuario y contraseña")
