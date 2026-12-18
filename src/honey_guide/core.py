"""Honey varieties: crystallization risk, servings, pairing (core, stdlib only)."""
import math

# crystallization tendency score, flavor intensity /10
VARIETIES = {
    "acacia": (12, 3), "orange_blossom": (45, 5), "wildflower": (58, 6),
    "eucalyptus": (40, 7), "buckwheat": (66, 9), "chestnut": (52, 8),
}
PAIRING = {  # variety -> use -> score /10
    "acacia": {"tea": 9, "cheese": 7, "yogurt": 8, "baking": 6},
    "orange_blossom": {"tea": 8, "cheese": 9, "yogurt": 9, "baking": 7},
    "wildflower": {"tea": 7, "cheese": 8, "yogurt": 8, "baking": 8},
    "eucalyptus": {"tea": 6, "cheese": 8, "yogurt": 6, "baking": 5},
    "buckwheat": {"tea": 5, "cheese": 9, "yogurt": 6, "baking": 9},
    "chestnut": {"tea": 5, "cheese": 10, "yogurt": 6, "baking": 7},
}
DEMO = {"variety": "orange_blossom", "jar_g": 500, "storage_temp_c": 14,
        "months_stored": 6, "use": "cheese"}


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    variety = str(data.get("variety", ""))
    jar = float(data.get("jar_g", 0))
    temp = float(data.get("storage_temp_c", 0))
    months = float(data.get("months_stored", 0))
    use = str(data.get("use", ""))
    if variety not in VARIETIES:
        raise ValueError("unknown variety: " + variety)
    if jar <= 0 or jar > 25000:
        raise ValueError("jar_g must be in (0, 25000]")
    if temp < -10 or temp > 45:
        raise ValueError("storage_temp_c must be in [-10, 45]")
    if months < 0 or months > 120:
        raise ValueError("months_stored must be in [0, 120]")
    if use not in ("tea", "cheese", "yogurt", "baking"):
        raise ValueError("unknown use: " + use)
    tendency, intensity = VARIETIES[variety]
    # Crystallization peaks near 14 C and grows with age.
    temp_factor = max(0.3, 1 - abs(temp - 14) / 30)
    risk = int(min(97, round(tendency * temp_factor + months * 2.8)))
    band = "low" if risk < 30 else "medium" if risk < 60 else "high"
    warnings = ["infant", "no_medicinal"]
    if risk >= 60:
        warnings.append("crystallized_normal")
    if temp > 28:
        warnings.append("heat_damage")
    if intensity >= 8:
        warnings.append("strong_flavor")
    return {"variety": variety, "jar_g": jar,
            "tablespoons": round(jar / 21, 1),          # 1 tbsp honey ~21 g
            "kcal": int(round(jar * 3.04)),              # ~304 kcal/100 g
            "crystallization_risk_pct": risk, "risk_band": band,
            "liquefy_c": 40, "pairing_score": PAIRING[variety][use],
            "flavor_intensity": intensity, "warnings": warnings}
