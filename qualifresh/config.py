"""Konfigurasi terpusat untuk aplikasi QualiFresh."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "model" / "qualifresh.keras"

IMG_SIZE: tuple[int, int] = (224, 224)
CATEGORIES: tuple[str, ...] = ("Fresh", "Moderate", "Poor")
ALLOWED_EXTENSIONS: tuple[str, ...] = ("jpg", "jpeg", "png")
FALLBACK_PRODUCE_KEY = "Lainnya (Umum)"

# CATATAN PREPROCESSING PENTING:
# Model `model/qualifresh.keras` hasil training Kaggle sudah menyertakan layer
# internal `Rescaling(scale=1/127.5, offset=-1)` di dalam arsitekturnya, sehingga
# input piksel yang diharapkan berada pada rentang [0, 255] (float32).
#
# Jika Anda mengganti model dengan versi yang TIDAK memiliki layer Rescaling
# internal (misalnya hasil `train_model.py` yang memanggil `preprocess_input`
# di pipeline dataset), ubah nilai di bawah menjadi `True` agar fungsi
# `tf.keras.applications.mobilenet_v2.preprocess_input` dijalankan sebelum
# inferensi dan tidak terjadi mismatch skala piksel.
USE_MOBILENET_PREPROCESS_INPUT = False

DISCLAIMER_TEXT = (
    "Hasil klasifikasi hanya merupakan indikasi kondisi visual pada foto, "
    "bukan jaminan keamanan pangan atau kelayakan konsumsi. Selalu periksa "
    "aroma, tekstur, dan tanda pembusukan sebelum mengonsumsi bahan pangan."
)


@dataclass(frozen=True)
class StatusMeta:
    """Metadata tampilan dan variasi gaya ringkasan untuk tiap kategori prediksi."""

    label_id: str
    summaries: tuple[str, ...]


STATUS_META: dict[str, StatusMeta] = {
    "Fresh": StatusMeta(
        label_id="Segar (Fresh)",
        summaries=(
            "Tampilan visual terlihat segar dan cerah tanpa tanda kerusakan berarti.",
            "Secara visual kondisinya tampak prima—warna cerah dan permukaannya masih terlihat mulus.",
            "Kualitas visualnya masih oke banget; belum tampak bercak busuk atau tanda layu.",
            "Penampakan foto menunjukkan kesegaran yang baik dan siap disimpan secara optimal.",
        ),
    ),
    "Moderate": StatusMeta(
        label_id="Mulai Menurun (Moderate)",
        summaries=(
            "Tampilan visual menunjukkan kematangan lanjut atau penurunan kesegaran ringan.",
            "Kondisi visualnya mulai turun tipis—masih pas untuk diprioritaskan segera diolah.",
            "Terlihat tanda matang lanjut atau memar ringan di foto; sebaiknya jangan disimpan terlalu lama.",
            "Kesegaran visual berada di fase transisi, paling cocok segera dikonsumsi atau dimasak hari ini.",
        ),
    ),
    "Poor": StatusMeta(
        label_id="Kurang Layak / Rusak (Poor)",
        summaries=(
            "Tampilan visual menunjukkan kerusakan berat, bercak busuk, layu parah, atau potensi jamur.",
            "Secara visual tampak penurunan mutu cukup berat—perlu ekstra hati-hati sebelum digunakan.",
            "Foto mengindikasikan kondisi kurang baik dengan tanda bercak gelap, lembek, atau layu lanjut.",
            "Visual bahan terlihat sudah melewati masa simpan optimal; segera cek aroma dan teksturnya langsung.",
        ),
    ),
}
