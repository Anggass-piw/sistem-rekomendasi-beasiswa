# sistem-rekomendasi-beasiswa

Sistem rekomendasi beasiswa: penyaringan kelayakan profil, perangkingan TOPSIS multi-kriteria, antarmuka CLI, dan API Flask.

## Struktur Proyek

```
sistem-rekomendasi-beasiswa/
├── .gitignore
├── requirements.txt
├── data/
│   ├── scholarships.json
├── src/
│   ├── cli_or_web.py
│   ├── profile_matcher.py
│   ├── topsis_ranker.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/cli_or_web.py
python src/cli_or_web.py --serve  # API di http://localhost:5000
```


## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
