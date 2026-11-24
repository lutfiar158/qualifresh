import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image, ImageOps
from pathlib import Path

MODEL_PATH = Path(__file__).parent / "model" / "qualifresh.keras"
IMG_SIZE = (224, 224)
CATEGORIES = ["Fresh", "Moderate", "Poor"]

st.set_page_config(page_title="QualiFresh", page_icon="🍎", layout="centered")

st.title("🍎 QualiFresh")
st.subheader("Deteksi Kualitas Buah dan Sayuran")

st.write("Unggah foto buah atau sayuran untuk melihat prediksi kondisi visualnya.")


@st.cache_resource
def load_model():
    return tf.keras.models.load_model(MODEL_PATH, compile=False)


try:
    model = load_model()

    uploaded_file = st.file_uploader(
        "Pilih foto buah atau sayuran", type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        image = ImageOps.exif_transpose(image).convert("RGB")

        st.image(image, caption="Foto yang diunggah", width="stretch")

        if st.button("Deteksi Kualitas"):
            with st.spinner("Menganalisis gambar..."):
                image_array = np.array(image, dtype=np.float32)

                image_array = tf.image.resize(image_array, IMG_SIZE)

                image_array = tf.expand_dims(image_array, axis=0)

                prediction = model.predict(image_array, verbose=0)[0]

                index = np.argmax(prediction)
                result = CATEGORIES[index]
                confidence = float(prediction[index]) * 100

            if result == "Fresh":
                st.success(f"Prediksi kondisi: {result}")
            elif result == "Moderate":
                st.warning(f"Prediksi kondisi: {result}")
            else:
                st.error(f"Prediksi kondisi: {result}")

            st.metric("Confidence Score", f"{confidence:.2f}%")

            st.subheader("Distribusi Prediksi")

            for category, score in zip(CATEGORIES, prediction):
                st.write(f"{category}: {score * 100:.2f}%")
                st.progress(float(score))

            st.warning(
                "Hasil ini hanya prediksi kondisi visual, "
                "bukan jaminan keamanan atau kelayakan konsumsi."
            )

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")
