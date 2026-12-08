"""Layanan pemuatan model, preprocessing gambar, dan inferensi QualiFresh."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from hashlib import md5
from typing import Any

import numpy as np
from PIL import Image, ImageOps

from qualifresh.config import CATEGORIES, IMG_SIZE, USE_MOBILENET_PREPROCESS_INPUT


@dataclass(frozen=True)
class PredictionResult:
    """Hasil terstruktur dari proses inferensi model."""

    file_signature: str
    status: str
    confidence: float
    probabilities: dict[str, float]


@lru_cache(maxsize=1)
def load_model(model_path: str) -> Any:
    """Memuat model Keras secara lazy dan menyimpannya di cache proses."""
    import tensorflow as tf

    return tf.keras.models.load_model(model_path, compile=False)


def prepare_image(uploaded_file: Any) -> Image.Image:
    """Membuka berkas atau objek gambar dan menormalkan orientasi EXIF ke mode RGB."""
    image = (
        uploaded_file
        if isinstance(uploaded_file, Image.Image)
        else Image.open(uploaded_file)
    )
    return ImageOps.exif_transpose(image).convert("RGB")


def preprocess_image(
    image: Image.Image,
    use_mobilenet_preprocess: bool = USE_MOBILENET_PREPROCESS_INPUT,
) -> np.ndarray:
    """Mengubah gambar PIL menjadi batch tensor (1, 224, 224, 3) siap inferensi.

    Catatan skala piksel:
        Secara default (`use_mobilenet_preprocess=False`), tensor dibiarkan pada
        rentang [0, 255] (float32) karena `model/qualifresh.keras` sudah memiliki
        layer `Rescaling(1/127.5, offset=-1)` internal. Aktifkan flag ini menjadi
        `True` hanya apabila model tidak menyertakan layer Rescaling internal.
    """
    resized_image = image.resize(IMG_SIZE, Image.Resampling.BILINEAR)
    image_array = np.asarray(resized_image, dtype=np.float32)

    if use_mobilenet_preprocess:
        import tensorflow as tf

        image_array = tf.keras.applications.mobilenet_v2.preprocess_input(image_array)

    return np.expand_dims(image_array, axis=0)


def compute_file_signature(uploaded_file: Any) -> str:
    """Membuat tanda unik berkas unggahan untuk sinkronisasi state analisis."""
    file_bytes = uploaded_file.getvalue()
    digest = md5(file_bytes).hexdigest()[:12]
    return f"{uploaded_file.name}:{len(file_bytes)}:{digest}"


def predict_condition(
    model: Any,
    image: Image.Image,
    file_signature: str = "",
    use_mobilenet_preprocess: bool = USE_MOBILENET_PREPROCESS_INPUT,
) -> PredictionResult:
    """Menjalankan inferensi model dan mengembalikan hasil prediksi terstruktur."""
    input_batch = preprocess_image(
        image, use_mobilenet_preprocess=use_mobilenet_preprocess
    )
    raw_probs = np.asarray(model.predict(input_batch, verbose=0)[0], dtype=np.float64)

    prob_sum = float(np.sum(raw_probs))
    if prob_sum > 0:
        raw_probs = np.clip(raw_probs / prob_sum, 0.0, 1.0)

    best_idx = int(np.argmax(raw_probs))
    predicted_label = CATEGORIES[best_idx]
    confidence_pct = float(raw_probs[best_idx]) * 100.0
    class_probabilities = {
        category: float(score) for category, score in zip(CATEGORIES, raw_probs)
    }

    return PredictionResult(
        file_signature=file_signature,
        status=predicted_label,
        confidence=confidence_pct,
        probabilities=class_probabilities,
    )
