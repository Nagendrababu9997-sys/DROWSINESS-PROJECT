# 😴 Drowsiness Detection System using Computer Vision

This project implements a **real-time Drowsiness Detection System** using **Computer Vision** techniques.  
It detects eye closure using **Eye Aspect Ratio (EAR)** and triggers a **buzzer alarm** when drowsiness is detected for a continuous period.

---

## 🔍 Problem Statement
Driver drowsiness is a major cause of road accidents.  
The objective of this project is to **monitor eye activity in real time** and alert the user when signs of drowsiness are detected.

---

## 🎯 Objectives
- Detect human face and eyes using webcam
- Calculate Eye Aspect Ratio (EAR)
- Identify prolonged eye closure (drowsiness)
- Generate an audio alert (buzzer)
- Run efficiently in real time

---

## 🧠 Technology Stack
- **Python 3.10**
- **OpenCV** – video capture & drawing
- **MediaPipe FaceMesh** – facial landmark detection
- **NumPy** – mathematical operations
- **winsound** – buzzer alert (Windows)

---

## ⚙️ How the System Works

### 1️⃣ Face Detection
- MediaPipe FaceMesh detects **468 facial landmarks**.
- Eye landmarks are extracted using predefined indices.

### 2️⃣ Eye Aspect Ratio (EAR)
EAR is calculated using distances between eye landmarks.

\[
EAR = \frac{||p2 - p6|| + ||p3 - p5||}{2 \times ||p1 - p4||}
\]

- **Eyes open → EAR high**
- **Eyes closed → EAR low**

### 3️⃣ Drowsiness Logic
- If EAR < threshold (0.23)
- For more than 1.5 seconds
- → User is considered **drowsy**

### 4️⃣ Alert System
- Displays **“DROWSY ALERT!”** on screen
- Triggers a **buzzer sound**

---

## 📂 Project Structure

Drowsiness_Project/
│
├── mp_env/ # Virtual environment
├── drowsiness_detection.py # Main source code
├── README.md # Project documentation


---

## ▶️ How to Run the Project

### Step 1: Activate Virtual Environment
```powershell
.\mp_env\Scripts\Activate.ps1

Step 2: Install Dependencies
pip install opencv-python mediapipe==0.10.9 numpy

Step 3: Run the Program
python drowsiness_detection.py

Step 4: Exit

Press q to close the application.
