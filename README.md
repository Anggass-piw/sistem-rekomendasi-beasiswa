# sistem-rekomendasi-beasiswa

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pendidikan-3B82F6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Sistem rekomendasi beasiswa: penyaringan kelayakan profil, perangkingan TOPSIS multi-kriteria, antarmuka CLI, dan API Flask.

![Preview sistem-rekomendasi-beasiswa](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
