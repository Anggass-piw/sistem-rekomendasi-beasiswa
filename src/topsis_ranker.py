"""Perangkingan beasiswa dengan metode TOPSIS (kriteria benefit dan cost)."""
import numpy as np

# kriteria: benefit_rp (benefit), prestige (benefit 1-5), field_fit (benefit 1-5),
# competition (cost 1-5, makin besar makin ketat), days_left (benefit, makin longgar makin baik)
WEIGHTS = np.array([0.30, 0.15, 0.25, 0.20, 0.10])
BENEFIT = np.array([True, True, True, False, True])


def build_matrix(scholarships, profile):
    rows = []
    for s in scholarships:
        field_fit = 5 if profile["field"] in s["eligibility"].get("fields", ["*"]) else 3 if "*" in s["eligibility"].get("fields", ["*"]) else 1
        rows.append([s["benefit_rp"], s["prestige"], field_fit, s["competition"], s["days_left"]])
    return np.asarray(rows, dtype=float)


def topsis_rank(scholarships, profile, weights=WEIGHTS, benefit=BENEFIT):
    X = build_matrix(scholarships, profile)
    norm = X / np.sqrt((X ** 2).sum(axis=0) + 1e-12)
    weighted = norm * weights
    ideal_best = np.where(benefit, weighted.max(axis=0), weighted.min(axis=0))
    ideal_worst = np.where(benefit, weighted.min(axis=0), weighted.max(axis=0))
    d_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    d_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))
    score = d_worst / (d_best + d_worst + 1e-12)
    order = np.argsort(-score)
    ranked = [{**scholarships[i], "topsis_score": round(float(score[i]), 4), "peringkat": int(rank + 1)} for rank, i in enumerate(order)]
    return ranked


if __name__ == "__main__":
    from profile_matcher import load_scholarships, match_scholarships
    profile = {"gpa": 3.65, "income_juta": 4.5, "level": "S1", "field": "Informatika", "semester": 4, "english_score": 550}
    ranked = topsis_rank(match_scholarships(profile, load_scholarships()), profile)
    for r in ranked:
        print(f"{r['peringkat']}. {r['name']} - skor {r['topsis_score']}")
