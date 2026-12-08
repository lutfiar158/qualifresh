---
title: Qualifresh
emoji: 🐨
colorFrom: red
colorTo: green
sdk: gradio
sdk_version: 6.33.0
python_version: '3.12'
app_file: app.py
pinned: false
short_description: 'aplikasi untuk mengecek kondisi visual buah '
---

# 🍎 QualiFresh

Aplikasi web untuk mengevaluasi kondisi visual buah dan sayuran (**Fresh**, **Moderate**, **Poor**) menggunakan **MobileNetV2 (TensorFlow/Keras)** dan **Gradio**, lengkap dengan estimasi lama simpan, rekomendasi penanganan, serta informasi edukatif untuk membantu mengurangi *food waste*.

## 🔄 Alur Kerja (Schema)

1. **Pelatihan Model di Kaggle**: Training dilakukan melalui notebook Kaggle ([QualiFresh Notebook](https://www.kaggle.com/code/lutfiarrahmanmaarif/qualifresh)) menggunakan **FruitQ Dataset** (3 kelas: `Fresh`, `Moderate`, `Poor`), lalu menghasilkan file model `qualifresh.keras`.
2. **Integrasi Model**: File `qualifresh.keras` hasil training disimpan ke folder `model/qualifresh.keras`.
3. **Inferensi di Aplikasi Web**: `app.py` memuat `model/qualifresh.keras` secara ter-cache dan menyajikan antarmuka 2-kolom berbasis **Gradio**.

## 📁 Struktur Proyek

```text
QualiFresh/
├── app.py                    # Entry point aplikasi web Gradio
├── qualifresh/
│   ├── config.py             # Konfigurasi model, kelas, disclaimer, dan variasi ringkasan
│   ├── inference.py          # Pemuatan model, normalisasi EXIF, preprocessing, & prediksi
│   ├── knowledge_base.py     # Basis pengetahuan lokal buah/sayuran & fun facts
│   ├── recommendations.py    # Penyusunan rekomendasi penanganan & estimasi simpan
│   └── ui/
│       ├── components.py     # Komponen HTML hasil analisis & kartu informasi
│       └── styles.py         # Tema CSS Eco-Natural
├── tests/
│   └── test_qualifresh.py    # Unit & smoke tests
├── train_model.py            # Script referensi training model lokal (v1)
├── dataset/                  # Contoh dataset lokal (fresh, moderate, poor)
├── model/
│   ├── qualifresh.keras      # Model utama hasil training dari Kaggle
│   └── qualifresh-v1.keras   # Model versi awal (training lokal)
├── requirements.txt          # Daftar library Python
└── .gitattributes            # Konfigurasi Git LFS untuk Hugging Face Spaces
```

## 🚀 Cara Menjalankan Secara Lokal

Pastikan **Python 3.10 – 3.12** sudah terpasang.

### 1. Clone & Masuk ke Folder Proyek
```bash
git clone https://github.com/lutfiar158/qualifresh.git
cd qualifresh
```

### 2. Buat & Aktifkan Virtual Environment

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Dependensi & Jalankan Aplikasi
```bash
pip install -r requirements.txt
python app.py
```
Buka URL lokal yang tampil di terminal (umumnya `http://127.0.0.1:7860`).

### 4. Menjalankan Pengujian
```bash
python -m unittest discover -s tests -v
```

## 🧠 Pembaruan Model via Kaggle

Jika melatih ulang atau memperbarui model melalui [Kaggle Notebook QualiFresh](https://www.kaggle.com/code/lutfiarrahmanmaarif/qualifresh) (berbasis **FruitQ Dataset**):
1. Export model dalam format Keras (`.keras`) dengan urutan kelas `["Fresh", "Moderate", "Poor"]` dan input ukuran `224x224`.
2. Unduh file model dan timpa `model/qualifresh.keras` di proyek ini.
3. Jalankan ulang `python app.py`.

## ⚠️ Catatan

Hasil klasifikasi visual merupakan indikasi awal berdasarkan foto, bukan jaminan keamanan pangan atau kelayakan konsumsi.
