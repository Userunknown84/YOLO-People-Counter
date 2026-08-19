import io
import streamlit as st
from PIL import Image
from ultralytics import YOLO

st.set_page_config(page_title="YOLO People Counter", layout="wide")
st.title("YOLO People Counter")

@st.cache_resource
def load_model():
    return YOLO("yolo26s.pt")

model = load_model()

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    confidence = st.sidebar.slider("Confidence", 20, 90, 50) / 100

    results = model.predict(
        source=image,
        conf=confidence,
        classes=[0],
        verbose=False
    )

    result = results[0]
    processed = result.plot()
    person_count = len(result.boxes)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original")
        st.image(image, use_container_width=True)

    with col2:
        st.subheader("Detected")
        st.image(processed, channels="BGR", use_container_width=True)

    st.metric("People Detected", person_count)

    output = Image.fromarray(processed[:, :, ::-1])
    buffer = io.BytesIO()
    output.save(buffer, format="PNG")

    st.download_button(
        "Download Result",
        buffer.getvalue(),
        "people_count_result.png",
        "image/png"
    )
