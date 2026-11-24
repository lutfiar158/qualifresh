
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# Membaca dataset
dataset = tf.keras.utils.image_dataset_from_directory(
    "dataset",
    image_size=(224, 224),
    batch_size=2,
    label_mode="categorical",
    class_names=["fresh", "moderate", "poor"],
    shuffle=True
)

# Menyiapkan gambar
dataset = dataset.map(
    lambda gambar, label: (preprocess_input(gambar), label)
)

# Membuat model MobileNetV2
base_model = MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights="imagenet"
)

base_model.trainable = False

model = models.Sequential([
    layers.Input(shape=(224, 224, 3)),
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(3, activation="softmax")
])

# Mengatur proses pelatihan
model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# Melatih model
model.fit(dataset, epochs=5)

# Menyimpan model
model.save("model/qualifresh.keras")

print("Model QualiFresh berhasil disimpan!")

