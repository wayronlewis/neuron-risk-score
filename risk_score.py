# ── File: risk_score.py ──────────────────────────────
# Risk score: a number (0–100) estimating a patient's
# likelihood of a high-cost health event in the next 12 months.

def compute_risk_score(age, chronic_conditions, prior_admissions):
    
    base = age * 0.3
    condition_weight = chronic_conditions * 15
    admission_weight = prior_admissions * 10
    score = min(base + condition_weight + admission_weight, 100)
    return round(score, 2)

if __name__ == "__main__":
    print(compute_risk_score(age=67, chronic_conditions=3, prior_admissions=2))