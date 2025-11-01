# backend/services/yield_model.py
def estimate_yield(ndvi: float, fruit_density: float, stress_level: str) -> float:
    """
    Simple fusion model to estimate kg/m2 yield.
    This is intentionally simple: you will refine with agronomic data later.
    """
    # Baseline: each fruit corresponds to approx 0.1 - 0.2 kg depending on crop.
    avg_fruit_mass = 0.12  # kg per fruit (tunable by crop)
    base_yield = fruit_density * avg_fruit_mass  # kg/m2 without NDVI/stress

    # ndvi multiplier (0.5-1.2)
    ndvi_factor = 0.8 + (ndvi - 0.4)  # if ndvi=0.72 => ~1.12
    # stress multiplier
    stress_map = {"none": 1.0, "low": 0.92, "moderate": 0.78, "high": 0.6}
    stress_mult = stress_map.get(stress_level, 0.9)

    yield_kg_m2 = base_yield * ndvi_factor * stress_mult
    return round(max(yield_kg_m2, 0.0), 3)
