from pathlib import Path
import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image

ROOT = Path(__file__).resolve().parent
CLASSES = ["T-shirt/top", "Trouser", "Pullover", "Dress", "Coat", "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"]

@st.cache_resource
def model_yukle():
    return tf.keras.models.load_model(ROOT / "fashion_mnist_cnn.keras", compile=False)

st.set_page_config(page_title="Fashion MNIST", page_icon="👕")
st.title("Fashion MNIST Kiyafet Siniflandirma")
st.write("Gorseli Fashion MNIST modelinin bekledigi 28×28 gri goruntuye cevirip 10 siniftan birini tahmin eder.")
yuklenen = st.file_uploader("Kiyafet gorseli yukle", type=["png", "jpg", "jpeg"])
if yuklenen:
    image = Image.open(yuklenen).convert("L")
    st.image(image, caption="Yuklenen gorsel", width=240)
    if st.button("Siniflandir", type="primary"):
        array = np.asarray(image.resize((28, 28)), dtype=np.float32)[None, ..., None] / 255.0
        probabilities = model_yukle().predict(array, verbose=0)[0]
        best = np.argsort(probabilities)[::-1][:3]
        st.subheader(f"Tahmin: {CLASSES[int(best[0])]}  (%{probabilities[best[0]] * 100:.1f})")
        st.bar_chart({CLASSES[int(i)]: float(probabilities[i]) for i in best})
        st.caption("Model 28×28 Fashion MNIST goruntuleriyle egitildi. Normal fotograf model egitimindeki goruntulerden farkliysa tahmin sasabilir.")

