# backend/modules/water_productivity.py
from flask import Blueprint, render_template, request, jsonify
from services.water_model import compute_water_productivity
from services.nasa_client import fetch_power_stub

water_bp = Blueprint("water_productivity", __name__, template_folder="../templates")

@water_bp.route("/", methods=["GET"])
def page():
    return render_template("water_productivity.html")

@water_bp.route("/api/compute", methods=["POST"])
def api_compute():
    """
    Expects JSON:
    {
      "yield_kg_m2": 7.2,
      "lat": 30.3,
      "lon": -9.4,
      "period_days": 30   # optional
    }
    """
    data = request.get_json() or {}
    yield_kg_m2 = float(data.get("yield_kg_m2", 0.0))
    lat = data.get("lat")
    lon = data.get("lon")
    period_days = int(data.get("period_days", 30))

    if not (lat and lon):
        return jsonify({"error": "lat and lon required"}), 400

    # fetch ET0 (stub)
    power = fetch_power_stub(lat, lon)
    et0_mean = power.get("et0_mean", 5.0)  # mm/day

    # estimate cumulative ET0
    cumulative_et0_mm = et0_mean * period_days
    result = compute_water_productivity(yield_kg_m2, cumulative_et0_mm)

    return jsonify({
        "yield_kg_m2": yield_kg_m2,
        "period_days": period_days,
        "et0_mean_mm_per_day": et0_mean,
        "cumulative_et0_mm": cumulative_et0_mm,
        **result
    })
