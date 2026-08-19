# YOLO People Counter 👥

A simple **real-time image-based people detection and counting application** built with **YOLO and Streamlit**. Upload an image, adjust the confidence threshold, and the application detects and counts people automatically.

## 🚀 Features

* 📷 Upload JPG, JPEG, or PNG images
* 🤖 YOLO-based object detection
* 👤 Detects **people only**
* 🔢 Automatically counts detected people
* 🎚️ Adjustable confidence threshold
* 🖼️ Side-by-side original and detected images
* 💾 Download the processed image
* ⚡ Cached model loading for better performance
* 🌐 Simple Streamlit web interface

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **Ultralytics YOLO**
* **Pillow (PIL)**
* **IO**

## 📂 Project Structure

```text
YOLO-People-Counter/
│
├── app.py
├── yolo26s.pt
├── requirements.txt
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/YOLO-People-Counter.git
cd YOLO-People-Counter
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt`, install the required packages manually:

```bash
pip install streamlit ultralytics pillow
```

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔍 How It Works

1. Upload an image through the Streamlit interface.
2. The image is converted to RGB format using Pillow.
3. The YOLO model performs object detection.
4. Detection is restricted to **class `0` (person)**.
5. The confidence threshold can be adjusted using the sidebar.
6. Detected people are displayed with bounding boxes.
7. The total number of detected people is shown.
8. The processed image can be downloaded.

### Detection Configuration

```python
results = model.predict(
    source=image,
    conf=confidence,
    classes=[0],
    verbose=False
)
```

`classes=[0]` ensures that only the **person class** is detected.

## 📊 Output

The application displays:

* Original uploaded image
* YOLO-detected image with bounding boxes
* Total number of people detected
* Download button for the processed image

## 💡 Use Cases

This project can be extended for:

* Crowd monitoring
* People counting
* Store occupancy monitoring
* Event analysis
* Security and surveillance systems
* Smart-CCTV applications
* Footfall analysis



## 👨‍💻 Author

**Aditya Sharma**

