NORMAL_RANGES = {
    "hemoglobin":    {"min": 12.0, "max": 17.0, "unit": "g/dL"},
    "wbc":           {"min": 4000, "max": 11000, "unit": "/μL"},
    "platelets":     {"min": 150000, "max": 400000, "unit": "/μL"},
    "creatinine":    {"min": 0.7,  "max": 1.3,  "unit": "mg/dL"},
    "blood sugar":   {"min": 70,   "max": 100,  "unit": "mg/dL"},
    "tsh":           {"min": 0.4,  "max": 4.0,  "unit": "mIU/L"},
    "alt":           {"min": 7,    "max": 56,   "unit": "U/L"},
    "ast":           {"min": 10,   "max": 40,   "unit": "U/L"},
    "hba1c":         {"min": 4.0,  "max": 5.6,  "unit": "%"},
    "sodium":        {"min": 136,  "max": 145,  "unit": "mEq/L"},
    "potassium":     {"min": 3.5,  "max": 5.0,  "unit": "mEq/L"},
    "bilirubin":     {"min": 0.2,  "max": 1.2,  "unit": "mg/dL"},
    "urea":          {"min": 15,   "max": 40,   "unit": "mg/dL"},
    "cholesterol":   {"min": 0,    "max": 200,  "unit": "mg/dL"},
    "triglycerides": {"min": 0,    "max": 150,  "unit": "mg/dL"},
}

def flag_values(extracted: dict) -> list:
    """Flag abnormal values from extracted report data"""
    results = []
    for test, value in extracted.items():
        key = test.lower().strip()
        if key in NORMAL_RANGES:
            ref = NORMAL_RANGES[key]
            try:
                val = float(value)
                if val < ref["min"]:
                    status = "🔴 LOW"
                elif val > ref["max"]:
                    status = "🔴 HIGH"
                else:
                    status = "✅ NORMAL"

                results.append({
                    "test": test,
                    "value": f"{val} {ref['unit']}",
                    "status": status,
                    "normal_range": f"{ref['min']} - {ref['max']} {ref['unit']}"
                })
            except ValueError:
                continue
    return results