import requests
import sys
import os

# Agregar backend al path para poder importar database.py
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "backend"))
from database import get_connection
from psycopg2 import sql

def save_vehicle(vehicle):
    """Guardar vehículo en PostgreSQL"""
    conn = get_connection()
    cursor = conn.cursor()
    query = """
    INSERT INTO vehicles (
        vin, make, model, year, vehicle_type,
        engine_cylinders, fuel_type, transmission, body_class
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    ON CONFLICT (vin) DO NOTHING
    """
    cursor.execute(
        query,
        (
            vehicle["vin"],
            vehicle["make"],
            vehicle["model"],
            vehicle["year"],
            vehicle["vehicle_type"],
            vehicle["engine_cylinders"],
            vehicle["fuel_type"],
            vehicle["transmission"],
            vehicle["body_class"],
        ),
    )
    conn.commit()
    cursor.close()
    conn.close()


def decode_vin(vin):
    """Decodificar VIN usando NHTSA y guardar en DB"""
    NHTSA_API = "https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVin"
    url = f"{NHTSA_API}/{vin}?format=json"
    r = requests.get(url)
    data = r.json()

    results = data.get("Results", [])

    decoded = {item["Variable"]: item["Value"] for item in results if item["Value"]}

    vehicle = {
        "vin": vin,
        "make": decoded.get("Make"),
        "model": decoded.get("Model"),
        "year": decoded.get("Model Year"),
        "vehicle_type": decoded.get("Vehicle Type"),
        "engine_cylinders": decoded.get("Engine Cylinders"),
        "fuel_type": decoded.get("Fuel Type - Primary"),
        "transmission": decoded.get("Transmission Style"),
        "body_class": decoded.get("Body Class"),
    }

    # Guardar en DB
    save_vehicle(vehicle)
    return vehicle
