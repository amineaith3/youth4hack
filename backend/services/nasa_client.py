# backend/services/nasa_client.py
def fetch_power_stub(lat, lon):
    """
    Stubbed NASA POWER fetch — returns a simple ET0 mean and temperature.
    Replace with real API calls to NASA POWER.
    """
    # These are plausible default mocked values
    return {
        "et0_mean": 4.8,   # mm/day
        "t2m_mean": 26.0,  # °C
        "precip_mean": 2.0 # mm/day
    }

def fetch_ndvi_stub(lat, lon):
    """
    Returns a stub NDVI between 0 and 1
    """
    return {"ndvi": 0.72}
