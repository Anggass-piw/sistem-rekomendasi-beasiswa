"""Penyaringan awal beasiswa yang memenuhi syarat profil mahasiswa."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_scholarships(path=ROOT / "data/scholarships.json"):
    data = json.loads(Path(path).read_text())
    return data["scholarships"] if isinstance(data, dict) else data


def is_eligible(profile, sch):
    e = sch["eligibility"]
    if profile["gpa"] < e.get("min_gpa", 0):
        return False
    if profile["income_juta"] > e.get("max_income_juta", 999):
        return False
    if profile["level"] not in e.get("levels", ["S1"]):
        return False
    if e.get("fields") and "*" not in e["fields"] and profile["field"] not in e["fields"]:
        return False
    if profile["semester"] < e.get("min_semester", 1) or profile["semester"] > e.get("max_semester", 8):
        return False
    if profile.get("english_score", 0) < e.get("min_english", 0):
        return False
    return True


def match_scholarships(profile, scholarships=None):
    if scholarships is None:
        scholarships = load_scholarships()
    return [s for s in scholarships if is_eligible(profile, s)]


if __name__ == "__main__":
    profile = {"gpa": 3.65, "income_juta": 4.5, "level": "S1", "field": "Informatika", "semester": 4, "english_score": 550}
    matched = match_scholarships(profile)
    print("beasiswa lolos syarat:", [s["name"] for s in matched])
