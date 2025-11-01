# backend/services/gemini_client.py
def analyze_image_stub(base64_image):
    """
    Very small stub for Gemini image analysis. Returns:
     - fruit_density (est fruits per m2)
     - stage (seedling|vegetative|flowering|fruiting|mature)
     - stress_level (none|low|moderate|high)
    Replace with real POST to Gemini endpoint.
    """
    # mock behaviour: if image length is odd -> moderate stress; else low
    stress = "low"
    if base64_image and len(base64_image) % 2 == 1:
        stress = "moderate"

    return {
        "fruit_density": 6.5,
        "stage": "fruiting",
        "stress_level": stress
    }
