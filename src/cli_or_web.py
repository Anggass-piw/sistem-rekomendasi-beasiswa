"""Antarmuka rekomendasi beasiswa: CLI demo dan server web Flask."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from profile_matcher import load_scholarships, match_scholarships
from topsis_ranker import topsis_rank

ROOT = Path(__file__).resolve().parents[1]
DEMO_PROFILE = {"gpa": 3.65, "income_juta": 4.5, "level": "S1", "field": "Informatika", "semester": 4, "english_score": 550}


def recommend(profile=None):
    profile = profile or DEMO_PROFILE
    eligible = match_scholarships(profile, load_scholarships())
    return topsis_rank(eligible, profile) if eligible else []


def run_cli():
    print("Profil mahasiswa:", DEMO_PROFILE)
    for r in recommend():
        print(f"{r['peringkat']}. {r['name']} | skor TOPSIS {r['topsis_score']} | manfaat Rp {r['benefit_rp']:,}/bulan | deadline {r['days_left']} hari".replace(",", "."))
    return recommend()


try:
    from flask import Flask, jsonify, request
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.post("/rekomendasi")
    def api_recommend():
        profile = {**DEMO_PROFILE, **(request.get_json(silent=True) or {})}
        return jsonify({"hasil": recommend(profile)})
except ImportError:
    app = None


if __name__ == "__main__":
    if "--serve" in sys.argv:
        app.run(host="0.0.0.0", port=5000)
    else:
        run_cli()
