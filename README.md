# 🍎 QualiFresh

Aplikasi web untuk mendeteksi kualitas visual buah dan sayuran (**Fresh**, **Moderate**, **Poor**) menggunakan **MobileNetV2 (TensorFlow/Keras)** dan **Streamlit**.

## 📁 Struktur Proyek

```text
QualiFresh/
├── app.py                  # Aplikasi web Streamlit (upload foto & hasil prediksi)
├── train_model.py          # Script training model MobileNetV2
├── dataset/                # Data gambar (fresh, moderate, poor)
├── model/
│   └── qualifresh.keras    # Model terlatih siap pakai
├── requirements.txt        # Daftar library Python
└── .gitignore
```

## 🚀 Cara Menjalankan (Semua Device)

Pastikan **Python 3.10 – 3.12** sudah terpasang.

### 1. Clone & Masuk ke Folder Proyek
```bash
git clone <url-repo-github-anda>
cd QualiFresh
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
> Jalankan `streamlit run app.py --server.address 0.0.0.0`, lalu buka alamat **Network URL** yang muncul di terminal dari browser HP/tablet. Aplikasi juga otomatis menyesuaikan rotasi foto dari kamera HP.

## 🧠 Melatih Ulang Model (Opsional)

Jika menambah gambar baru ke folder `dataset/fresh`, `dataset/moderate`, dan `dataset/poor`, jalankan:
```bash
python train_model.py
```

## ⚠️ Catatan

Hasil prediksi hanya berdasarkan kondisi visual foto, bukan jaminan keamanan atau kelayakan konsumsi.
