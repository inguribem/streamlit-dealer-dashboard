import requests

def decode_vin(vin):

    url = f"https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVin/{vin}?format=json"

    r = requests.get(url)
    data = r.json()

    results = {
        item["Variable"]: item["Value"]
        for item in data["Results"]
        if item["Value"]
    }

    return results