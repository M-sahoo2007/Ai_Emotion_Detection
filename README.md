# Google Meet - AI Demo 🔴 Live

An AI-powered video conferencing demo inspired by Google Meet, integrating real-time **face detection**, **emotion recognition**, **activity tracking**, and **hand tracking** using Python, OpenCV, and Tkinter.

---

## Features

* **Real-time Face Detection**: Detects faces and highlights them with bounding boxes.
* **Emotion Recognition**: Identifies emotions like happy, sad, angry, etc., for each participant.
* **Activity Tracking**: Monitors user activity (e.g., idle, speaking) during the meeting.
* **Eye Detection**: Highlights detected eyes for better analysis.
* **Hand Tracking**: Detects hand landmarks and gestures in real-time.
* **Dynamic Overlays**: Displays statuses like `Muted` and `Presenting` on video.
* **Interactive Controls**:

  * 🎤 Mute / Unmute
  * 🎥 Stop / Start Video
  * 🖥️ Present / Share Screen
  * 🚪 Leave Meeting

---

## Technologies Used

* Python 3.10+
* OpenCV
* Tkinter
* Pillow (PIL)
* Custom AI Models:

  * Haar Cascade for face and eye detection
  * Emotion recognition model (`emotion_recognizer_model.h5`)
  * Hand tracking module (`HandTrackingModule.py`)
  * Activity tracker (`ActivityTracker`)

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/sahoomahes07/ai-face-detector.git
cd ai-face-detector
```

2. Install dependencies:

```bash
pip install opencv-python pillow
```

3. Ensure model files are present in the `models/` folder:

```
models/
├── haarcascade_frontalface_default.xml
├── haarcascade_eye.xml
├── emotion_recognizer_model.h5
```

4. Run the application:

```bash
python main.py
```

> Note: Adjust the webcam index in the code if needed (`cv2.VideoCapture(0)` or `cv2.VideoCapture(1)`).

---

## Usage

* Launch the app to see your live video feed.
* Detected faces, emotions, and activities are overlaid on the video.
* Use the control buttons to mute, stop/start video, present, or leave the meeting.
* Hand tracking landmarks are displayed in real-time.

---

## Project Structure

```
ai-face-detector/
├── src/
│   ├── main.py           # Main Tkinter application
│   ├── detector/         # Face detection module
│   ├── emotion/          # Emotion recognition module
│   ├── activity/         # Activity tracker module
│   ├── utils/            # Helper functions
│   └── HandTrackingModule.py
├── models/               # Pre-trained models
├── README.md             # Project documentation
└── requirements.txt      # Python dependencies
```

---

## Future Improvements

* Add multi-user support for group video calls.
* Integrate speech recognition to identify speakers.
* Implement AI-based hand gesture commands.
* Develop a web-based version using Gradio or Streamlit.

---

## Author

**Maheswar Sahoo**
GitHub: [sahoomahes07](https://github.com/sahoomahes07)

---

## License

MIT License. See `LICENSE` file for details.


# AI Face Detector

This project implements an AI face detection system that tracks emotions and activities during meetings. It utilizes machine learning models to detect faces, recognize emotions, and track activities in real-time.

## Features

- **Face Detection**: Detects faces in images and returns their coordinates.
- **Emotion Recognition**: Analyzes detected faces to recognize emotions such as happiness, sadness, anger, etc.
- **Activity Tracking**: Monitors the activity of detected faces to provide insights into engagement levels.

## Project Structure

```
ai-face-detector/
├── src/
│   ├── main.py                # Entry point of the application
│   ├── detector/
│   │   └── face_detector.py    # Contains the FaceDetector class
│   ├── emotion/
│   │   └── emotion_recognizer.py # Contains the EmotionRecognizer class
│   ├── activity/
│   │   └── activity_tracker.py  # Contains the ActivityTracker class
│   └── utils/
│       └── helpers.py          # Utility functions
├── requirements.txt            # Project dependencies
├── README.md                   # Project documentation
└── .gitignore                  # Files to ignore in version control
```

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/ai-face-detector.git
   cd ai-face-detector
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command:
```
python src/main.py
```

Make sure to have a webcam or a video source connected to your system for real-time detection.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.