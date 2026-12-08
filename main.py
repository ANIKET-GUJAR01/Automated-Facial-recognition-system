import os

os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

import streamlit as st
import cv2
import pandas as pd
from deepface import DeepFace
import time
from collections import Counter

st.set_page_config(
    page_title="AI Emotion Detection",
    page_icon="😊",
    layout="wide"
)

st.title("😊 AI Face Emotion Detection")
st.write("Real-time facial expression analysis using DeepFace and OpenCV")

st.sidebar.title("Settings")

camera_index = st.sidebar.selectbox(
    "Select Camera",
    [0, 1, 2]
)

# Emotion configuration
emotion_icons = {
    "happy": "😊",
    "sad": "😢",
    "angry": "😠",
    "surprise": "😲",
    "fear": "😨",
    "disgust": "🤢",
    "neutral": "😐"
}

# Initialize session state
if "running" not in st.session_state:
    st.session_state.running = False

if "history" not in st.session_state:
    st.session_state.history = []

# Controls
col1, col2 = st.columns(2)

if col1.button("▶️ Start Camera", use_container_width=True):
    st.session_state.running = True

if col2.button("⏹️ Stop Camera", use_container_width=True):
    st.session_state.running = False

# Dashboard metrics
st.subheader("Emotion Dashboard")

metric_cols = st.columns(4)

face_placeholder = metric_cols[0].empty()
happy_placeholder = metric_cols[1].empty()
sad_placeholder = metric_cols[2].empty()
angry_placeholder = metric_cols[3].empty()

camera_placeholder = st.empty()
chart_placeholder = st.empty()

if st.session_state.running:

    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        st.error("Camera not accessible!")
        st.session_state.running = False

    else:
        try:
            while st.session_state.running:

                ret, frame = cap.read()

                if not ret:
                    st.error("Failed to capture frame")
                    break

                # Resize frame for faster processing
                frame = cv2.resize(frame, (640, 480))

                try:
                    results = DeepFace.analyze(
                        img_path=frame,
                        actions=["emotion"],
                        enforce_detection=False,
                        detector_backend="opencv",
                        silent=True
                    )

                    if isinstance(results, dict):
                        results = [results]

                    current_emotions = []

                    for result in results:

                        region = result.get("region", {})

                        x = int(region.get("x", 0))
                        y = int(region.get("y", 0))
                        w = int(region.get("w", 0))
                        h = int(region.get("h", 0))

                        emotion = result.get(
                            "dominant_emotion",
                            "neutral"
                        ).lower()

                        if emotion not in emotion_icons:
                            emotion = "neutral"

                        current_emotions.append(emotion)

                        color = (0, 255, 0)

                        if w > 0 and h > 0:
                            cv2.rectangle(
                                frame,
                                (x, y),
                                (x+w, y+h),
                                color,
                                2
                            )

                            label = (
                                emotion_icons[emotion]
                                + " "
                                + emotion.capitalize()
                            )

                            cv2.putText(
                                frame,
                                label,
                                (x, max(y-10, 20)),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.7,
                                color,
                                2
                            )

                    counts = Counter(current_emotions)

                    # Metrics
                    face_placeholder.metric(
                        "Faces Detected",
                        len(current_emotions)
                    )

                    happy_placeholder.metric(
                        "Happy 😊",
                        counts["happy"]
                    )

                    sad_placeholder.metric(
                        "Sad 😢",
                        counts["sad"]
                    )

                    angry_placeholder.metric(
                        "Angry 😠",
                        counts["angry"]
                    )

                    # Store expression observations
                    st.session_state.history.append({
                        "Time": time.strftime("%H:%M:%S"),
                        **{
                            emotion: counts[emotion]
                            for emotion in emotion_icons
                        }
                    })

                    # Show camera
                    frame_rgb = cv2.cvtColor(
                        frame,
                        cv2.COLOR_BGR2RGB
                    )

                    camera_placeholder.image(
                        frame_rgb,
                        channels="RGB",
                        use_container_width=True
                    )

                    # Chart
                    history_df = pd.DataFrame(
                        st.session_state.history
                    )

                    if not history_df.empty:
                        latest = history_df.iloc[-1]

                        chart_data = pd.DataFrame({
                            "Emotion": list(emotion_icons.keys()),
                            "Count": [
                                latest.get(e, 0)
                                for e in emotion_icons
                            ]
                        })

                        chart_placeholder.bar_chart(
                            chart_data.set_index("Emotion")
                        )

                except Exception as e:
                    st.warning(
                        f"Emotion analysis error: {e}"
                    )

                time.sleep(0.2)

        finally:
            cap.release()

else:
    st.info("Click Start Camera to begin emotion detection.")

# History and CSV download
st.divider()
st.subheader("📊 Emotion History")

if st.session_state.history:

    history_df = pd.DataFrame(st.session_state.history)

    st.dataframe(
        history_df.tail(20),
        use_container_width=True
    )

    csv = history_df.to_csv(index=False)

    st.download_button(
        "📥 Download Emotion Report",
        data=csv,
        file_name="emotion_report.csv",
        mime="text/csv"
    )

else:
    st.info("No emotion history available yet.")
