# 🍎 QualiFresh

Aplikasi web untuk mendeteksi kualitas visual buah dan sayuran (**Fresh**, **Moderate**, **Poor**) menggunakan **MobileNetV2 (TensorFlow/Keras)** dan **Streamlit**.

## 🔄 Alur Kerja (Schema)

1. **Pelatihan Model di Kaggle**: Training dilakukan melalui notebook Kaggle ([QualiFresh Notebook](https://www.kaggle.com/code/lutfiarrahmanmaarif/qualifresh)) menggunakan **FruitQ Dataset** (3 kelas: `Fresh`, `Moderate`, `Poor`), lalu menghasilkan file model `qualifresh.keras`.
2. **Integrasi Model**: File `qualifresh.keras` hasil training dari Kaggle disimpan ke folder `model/qualifresh.keras`.
3. **Inferensi di Aplikasi Web**: `app.py` memuat `model/qualifresh.keras` untuk memprediksi foto yang diunggah pengguna melalui Streamlit.

## 📁 Struktur Proyek

```text
qualifresh/
├── app.py                    # Aplikasi web Streamlit (upload foto & hasil prediksi)
├── train_model.py            # Script referensi/baseline training model lokal (v1)
├── dataset/                  # Contoh dataset lokal (fresh, moderate, poor)
├── model/
│   ├── qualifresh.keras      # Model utama hasil training dari Kaggle
│   └── qualifresh-v1.keras   # Model versi awal (training lokal)
├── requirements.txt          # Daftar library Python
└── .gitignore
```

## 🚀 Cara Menjalankan (Semua Device)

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

**Windows (CMD):**
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Install Dependensi & Jalankan Aplikasi
```bash
pip install -r requirements.txt
streamlit run app.py
```
Buka `http://localhost:8501` di browser.

> **Akses dari HP / Device Lain (1 Wi-Fi):**
> Jalankan `streamlit run app.py --server.address 0.0.0.0`, lalu buka **Network URL** yang muncul di terminal dari browser HP/tablet. Aplikasi otomatis menyesuaikan rotasi foto dari kamera HP.

## 🧠 Pembaruan Model via Kaggle

Jika melatih ulang atau memperbarui model melalui [Kaggle Notebook QualiFresh](https://www.kaggle.com/code/lutfiarrahmanmaarif/qualifresh) (berbasis **FruitQ Dataset**):
1. Export model dalam format Keras (`.keras`) dengan urutan kelas `["Fresh", "Moderate", "Poor"]` dan input ukuran `224x224`.
2. Unduh file model dan timpa `model/qualifresh.keras` di proyek ini.
3. Jalankan ulang `streamlit run app.py`.

## ⚠️ Catatan

Hasil prediksi hanya berdasarkan kondisi visual foto, bukan jaminan keamanan atau kelayakan konsumsi.
