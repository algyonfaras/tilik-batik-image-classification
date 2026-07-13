# 🌿 Tilik Batik

> AI-Powered Batik Image Classification Web Application using Flask, TensorFlow, and MobileNetV2.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-FF6F00?logo=tensorflow)
![MobileNetV2](https://img.shields.io/badge/Model-MobileNetV2-orange)
![License](https://img.shields.io/badge/Status-Academic%20Project-success)

---

# 📖 Overview

**Tilik Batik** is an AI-powered web application designed to classify **Semarang Batik motifs** from uploaded images using a deep learning model based on **MobileNetV2**. The application also serves as an educational platform by providing detailed information about each batik motif through an interactive gallery.

This project was developed as an academic project to demonstrate the integration of **Machine Learning** into a **full-stack web application**.

---

# ✨ Features

- 📸 Upload batik images for classification
- 🤖 Image classification using MobileNetV2
- 🎨 Interactive Batik Gallery
- 📚 Detailed information for every batik motif
- 📱 Responsive web interface
- ⚡ Real-time prediction
- 🌿 Educational platform for Semarang Batik

---

# 🖼️ Application Preview

## Home Page

> *(Add homepage screenshot here)*

## Image Classification

> *(Add prediction page screenshot here)*

## Batik Gallery

> *(Add gallery screenshot here)*

## Batik Detail

> *(Add detail page screenshot here)*

## About Page

> *(Add about page screenshot here)*

---

# 🧠 Deep Learning Model

| Item | Description |
|------|-------------|
| Architecture | MobileNetV2 |
| Framework | TensorFlow / Keras |
| Input | RGB Batik Image |
| Output | Batik Category |
| Number of Classes | 11 Classes |

---

# 🏷️ Supported Batik Classes

- Batik Cap Asem Arang
- Batik Cap Asem Sinom
- Batik Cap Asem Warak
- Batik Cap Blekok
- Batik Cap Blekok Warak
- Batik Cap Gambang Semarangan
- Batik Cap Kembang Sepatu
- Batik Cap Semarangan
- Batik Cap Tugu Muda
- Batik Cap Warak Beras Utah
- Non Batik Semarang

---

# 🛠️ Tech Stack

### Backend

- Flask
- Python

### Machine Learning

- TensorFlow
- Keras
- MobileNetV2
- NumPy
- Pillow

### Frontend

- HTML5
- CSS3
- JavaScript

---

# 📂 Project Structure

```text
tilik-batik-image-classification/
│
├── model/
│   └── model_batik_mobilenetv2_retrained.h5
│
├── static/
│   ├── css/
│   ├── js/
│   ├── img/
│   └── fonts/
│
├── templates/
│   ├── index.html
│   ├── analyze.html
│   ├── learn.html
│   ├── learn-details.html
│   └── about.html
│
├── app.py
├── requirements.txt
└── README.md
```

---

# 🚀 Installation

Clone repository

```bash
git clone https://github.com/algyonfaras/tilik-batik-image-classification.git
```

Go to project directory

```bash
cd tilik-batik-image-classification
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run application

```bash
python app.py
```

Open browser

```
http://127.0.0.1:8000
```

---

# 💡 Future Improvements

- Deploy the application online
- Improve classification accuracy with larger datasets
- Support additional Indonesian batik motifs
- Implement user authentication
- Add prediction history
- Provide confidence score visualization

---

# 👨‍💻 Author

**Algyon Faras**

GitHub: https://github.com/algyonfaras

---

# ⭐ Acknowledgement

This project was developed as an academic project to explore the application of **Deep Learning**, **Computer Vision**, and **Web Development** for preserving Indonesian cultural heritage through digital technology.
