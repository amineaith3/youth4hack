# backend/services/water_model.py
def compute_water_productivity(yield_kg_m2: float, cumulative_et0_mm: float):
    """
    Computes water productivity:
    - Convert cumulative_et0_mm (mm) to m^3 per m^2: 1 mm = 1 L/m2 = 0.001 m3/m2
    - water_used_m3_m2 = cumulative_et0_mm * 0.001
    - water productivity WP = yield_kg_m2 / water_used_m3_m2  (kg per m3)
    """
    water_used_m3_m2 = cumulative_et0_mm * 0.001
    if water_used_m3_m2 <= 0:
        return {"wp_kg_per_m3": None, "water_used_m3_m2": water_used_m3_m2}
    wp = yield_kg_m2 / water_used_m3_m2
    return {"wp_kg_per_m3": round(wp, 3), "water_used_m3_m2": round(water_used_m3_m2, 4)}
