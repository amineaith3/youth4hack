# backend/modules/yield_predictor.py
from flask import Blueprint, render_template, request, jsonify, current_app
from services.gemini_client import analyze_image_stub
from services.nasa_client import fetch_power_stub, fetch_ndvi_stub
from services.yield_model import estimate_yield
from services.openai_client import ask_openai_stub

yield_bp = Blueprint("yield_predictor", __name__, template_folder="../templates")

@yield_bp.route("/", methods=["GET"])
def page():
    return render_template("yield_predictor.html")

@yield_bp.route("/api/analyze", methods=["POST"])
def api_analyze():
    """
    Expects JSON:
    {
      "crop": "tomato" or "clementine",
      "lat": 30.3,
      "lon": -9.4,
      "images": ["base64...","base64..."]  # optional
    }
    """
    data = request.get_json() or {}
    crop = data.get("crop", "tomato")
    lat = data.get("lat")
    lon = data.get("lon")
    images = data.get("images", [])

    if not (lat and lon):
        return jsonify({"error": "lat and lon required"}), 400

    # 1) NASA data (stub returns mocked ET0 & NDVI)
    power = fetch_power_stub(lat, lon)
    ndvi = fetch_ndvi_stub(lat, lon)

    # 2) Gemini image analysis for each image (stubbed)
    analyses = []
    for img_b64 in images:
        a = analyze_image_stub(img_b64)
        analyses.append(a)

    # Merge results (simple average fruit_density and pick worst stress)
    fruit_density_vals = [a.get("fruit_density", 0) for a in analyses if a]
    stress_vals = [a.get("stress_level", "none") for a in analyses if a]
    fruit_density = sum(fruit_density_vals)/len(fruit_density_vals) if fruit_density_vals else 5.0
    # choose highest severity
    stress_priority = {"none":0, "low":1, "moderate":2, "high":3}
    stress_level = "none"
    if stress_vals:
        stress_level = max(stress_vals, key=lambda s: stress_priority.get(s,0))

    # 3) Estimate yield (kg/m2)
    yield_kg_m2 = estimate_yield(ndvi=ndvi["ndvi"], fruit_density=fruit_density, stress_level=stress_level)

    # 4) Water use estimate (simple): ET0_mean * K factor -> will be refined in water module
    et0_mean = power.get("et0_mean", 5.0)

    # 5) Ask OpenAI for a narrative (stub)
    prompt = (
        f"Crop: {crop}. Location: {lat},{lon}. NDVI: {ndvi['ndvi']}. "
        f"Fruit density: {fruit_density:.2f} per m2. Stress: {stress_level}. "
        f"Estimated yield: {yield_kg_m2} kg/m2. Provide a short explanation and suggestions."
    )
    ai_text = ask_openai_stub(prompt)

    result = {
        "crop": crop,
        "lat": lat,
        "lon": lon,
        "ndvi": ndvi,
        "et0_mean": et0_mean,
        "fruit_density": round(fruit_density, 2),
        "stress_level": stress_level,
        "yield_kg_m2": yield_kg_m2,
        "ai_insight": ai_text,
        "image_analyses": analyses
    }
    return jsonify(result)
