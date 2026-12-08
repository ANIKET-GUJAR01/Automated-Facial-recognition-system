# Automated-Facial-recognition-system
# 😊 AI Face Emotion Detection System

A real-time facial emotion detection application built using **Python, Streamlit, OpenCV, and DeepFace**. The system captures live video from a webcam, detects human faces, analyzes facial expressions, and identifies dominant emotions through an interactive dashboard.

## 🚀 Features

- **Real-Time Emotion Detection:** Analyzes facial expressions directly from a live webcam feed.
- **Face Detection:** Detects multiple faces in a single video frame.
- **Seven Emotion Categories:** Identifies the following emotions:
  - 😊 Happy
  - 😢 Sad
  - 😠 Angry
  - 😲 Surprise
  - 😨 Fear
  - 🤢 Disgust
  - 😐 Neutral
- **Face Annotation:** Displays bounding boxes and predicted emotion labels around detected faces.
- **Interactive Dashboard:** Displays real-time metrics, including:
  - Total faces detected
  - Happy expressions
  - Sad expressions
  - Angry expressions
- **Emotion Visualization:** Presents emotion distribution through a bar chart.
- **Emotion History:** Maintains a timestamped record of detected emotions during the application session.
- **CSV Export:** Allows users to download recorded emotion observations as a CSV report.
- **Camera Selection:** Supports selecting different webcam indices.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web-based dashboard |
| OpenCV | Webcam access, image processing, and face annotation |
| DeepFace | Facial emotion analysis |
| TensorFlow | Deep learning backend |
| Pandas | Emotion history management and CSV export |
| Collections (Counter) | Counting detected emotion categories |

## 📂 Project Structure

```text
AI-Face-Emotion-Detection/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
└── emotion_report.csv      # Exported emotion history (generated)
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Face-Emotion-Detection.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Face-Emotion-Detection
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser, generally at:

```text
http://localhost:8501
```

## 📦 Dependencies

Create a `requirements.txt` file containing:

```text
streamlit
opencv-python
pandas
deepface
tensorflow
```

## 🖥️ How to Use

1. Launch the application using Streamlit.
2. Select the appropriate webcam index from the sidebar.
3. Click **Start Camera** to activate real-time emotion detection.
4. Allow webcam access if prompted.
5. Observe detected faces and their predicted emotions.
6. Monitor real-time emotion statistics and the emotion distribution chart.
7. Click **Stop Camera** to stop the detection process.
8. Review the emotion history displayed below the dashboard.
9. Download the recorded observations using the CSV export button.

## 🧠 Working Methodology

The application follows a simple computer vision and deep learning pipeline:

1. **Video Capture:** OpenCV captures frames from the selected webcam.
2. **Preprocessing:** Each captured frame is resized to 640 × 480 pixels to reduce processing overhead.
3. **Face and Emotion Analysis:** DeepFace analyzes the frame using its emotion analysis functionality and OpenCV detector backend.
4. **Emotion Classification:** The system identifies the dominant emotion for each detected face.
5. **Face Annotation:** OpenCV draws bounding boxes and emotion labels on the corresponding faces.
6. **Dashboard Updates:** Streamlit displays the detected face count, selected emotion metrics, and emotion distribution.
7. **History Management:** Timestamped emotion observations are stored in Streamlit session state.
8. **Report Generation:** Pandas converts the collected observations into a downloadable CSV file.

## 📊 Output

The application provides three primary outputs:

- **Live Camera Feed:** Displays detected faces with bounding boxes and emotion labels.
- **Emotion Dashboard:** Displays real-time emotion statistics and a bar chart.
- **Emotion Report:** Provides timestamped emotion counts in downloadable CSV format.

### CSV Report Format

| Time | happy | sad | angry | surprise | fear | disgust | neutral |
|---|---:|---:|---:|---:|---:|---:|---:|
| 13:10:01 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 13:10:02 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |

*Illustrative sample data.*

## ⚠️ Limitations

- Emotion predictions depend on lighting conditions, camera quality, facial visibility, and image quality.
- Webcam access is required for real-time operation.
- Processing speed depends on available CPU/GPU resources.
- Emotion classification represents model predictions from facial expressions, not a reliable measurement of a person's actual emotional or psychological state.
- Emotion history is maintained in session memory and is not automatically saved permanently.
- The current dashboard displays dedicated metrics for happy, sad, and angry emotions, while the bar chart covers all seven categories.

## 🔮 Future Enhancements

- Add emotion confidence scores to the dashboard.
- Introduce historical emotion trend analysis.
- Add persistent database storage for emotion observations.
- Improve processing performance through frame skipping and optimized inference.
- Add downloadable graphical reports.
- Support additional camera and video-file input sources.
- Introduce user-configurable emotion analytics.

## 🔒 Privacy Notice

This application processes webcam frames for facial expression analysis. Use it only with appropriate consent. Avoid storing or sharing facial images or emotion records without permission.

## 👨‍💻 Author

**Aniket Gujar**

MCA Student | Python | Machine Learning | Computer Vision

GitHub: [Your GitHub Profile](https://github.com/ANIKET-GUJAR01)

---

⭐ If you find this project useful, consider giving the repository a star!
