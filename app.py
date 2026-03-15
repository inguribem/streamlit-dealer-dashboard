import streamlit as st
import streamlit_authenticator as stauth
import yaml
from yaml.loader import SafeLoader

# -----------------------
# Configuración
# -----------------------
with open("config.yaml") as file:
    config = yaml.load(file, Loader=SafeLoader)

authenticator = stauth.Authenticate(
    config['credentials'],
    config['cookie']['name'],
    config['cookie']['key'],
    config['cookie']['expiry_days']
)

# -----------------------
# Login
# -----------------------
authenticator.login(location="main")

if st.session_state.get("authentication_status"):

    name = st.session_state["name"]
    st.sidebar.success(f"Bienvenido {name}")
    authenticator.logout("Logout", "sidebar")

    st.title("🚗 VIN Intelligence Dashboard")
    st.write("Seleccione una herramienta en el menú lateral.")

else:
    st.warning("Ingrese usuario y contraseña")