import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
from detector.face_detector import FaceDetector
from emotion.emotion_recognizer import EmotionRecognizer
from activity.activity_tracker import ActivityTracker
from utils.helpers import preprocess_image
from HandTrackingModule import handDetector

class MeetingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Google Meet - AI Demo")
        self.root.configure(bg="#202124")

        # Header
        header = tk.Frame(root, bg="#28292c")
        header.pack(fill=tk.X)
        tk.Label(header, text="Google Meet - AI Demo", bg="#28292c", fg="#000", font=("Roboto", 16)).pack(side=tk.LEFT, padx=20, pady=10)
        tk.Label(header, text="🔴 Live", bg="#28292c", fg="#000", font=("Roboto", 14)).pack(side=tk.RIGHT, padx=20)

        # Video area
        self.video_frame = tk.Frame(root, bg="#202124")
        self.video_frame.pack(pady=24)
        self.video_label = tk.Label(
            self.video_frame,
            bg="#303134",
            width=800,
            height=600,
            bd=8,
            relief="solid",
            highlightbackground="#4285f4",
            highlightcolor="#4285f4",
            highlightthickness=8
        )
        self.video_label.pack()
        self.video_label.config(borderwidth=0)

        # User name badge
        self.name_badge = tk.Label(
            self.video_frame,
            text="You",
            bg="#4285f4",
            fg="#000",   
            font=("Roboto", 13, "bold"),
            padx=18,
            pady=6
        )
        self.name_badge.place(x=20, y=560)

        # Controls
        controls = tk.Frame(root, bg="#28292c")
        controls.pack(fill=tk.X, side=tk.BOTTOM, pady=10)
        style = ttk.Style()
        style.configure("TButton", font=("Roboto", 12), padding=10, borderwidth=0, relief="flat", background="#444", foreground="#000")  # Black text
        style.map("TButton", background=[("active", "#4285f4")])
        style.configure("Leave.TButton", background="#ea4335", foreground="#000")
        style.map("Leave.TButton", background=[("active", "#c5221f")])

        ttk.Button(controls, text="🎤 Mute", command=self.mute, style="TButton").pack(side=tk.LEFT, padx=18)
        ttk.Button(controls, text="🎥 Stop Video", command=self.stop_video, style="TButton").pack(side=tk.LEFT, padx=18)
        ttk.Button(controls, text="🖥️ Present", command=self.share_screen, style="TButton").pack(side=tk.LEFT, padx=18)
        ttk.Button(controls, text="🚪 Leave", command=self.leave, style="Leave.TButton").pack(side=tk.RIGHT, padx=18)

        # AI models and detectors
        face_model_path = r"C:\Users\sahoo\Desktop\New folder (2)\ai-face-detector\models\haarcascade_frontalface_default.xml"
        eye_model_path = r"C:\Users\sahoo\Desktop\New folder (2)\ai-face-detector\models\haarcascade_eye.xml"
        emotion_model_path = "models/emotion_recognizer_model.h5"
        self.face_detector = FaceDetector(face_model_path)
        self.emotion_recognizer = EmotionRecognizer(emotion_model_path)
        self.activity_tracker = ActivityTracker()
        self.eye_cascade = cv2.CascadeClassifier(eye_model_path)
        self.hand_detector = handDetector()

        # Video capture
        self.cap = cv2.VideoCapture(1)
        self.is_video_on = True
        self.is_muted = False
        self.update_video()

    def update_video(self):
        if self.is_video_on:
            ret, frame = self.cap.read()
            if ret:
                # Hand detection
                frame = self.hand_detector.findHands(frame)
                lmList, bbox = self.hand_detector.findPosition(frame)
                if lmList:
                    for id, lm in enumerate(lmList):
                        x, y = int(lm[0]), int(lm[1])
                        cv2.circle(frame, (x, y), 5, (0, 0, 255), -1)

                # Face, eye, emotion, activity detection
                processed_image = preprocess_image(frame)
                faces = self.face_detector.detect_faces(processed_image)
                if faces:
                    for face in faces:
                        x, y, w, h = face
                        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                        cx, cy = x + w // 2, y + h // 2
                        cv2.circle(frame, (cx, cy), 5, (0, 255, 255), -1)
                        roi_gray = cv2.cvtColor(frame[y:y+h, x:x+w], cv2.COLOR_BGR2GRAY)
                        eyes = self.eye_cascade.detectMultiScale(roi_gray)
                        for (ex, ey, ew, eh) in eyes:
                            ecx, ecy = x + ex + ew // 2, y + ey + eh // 2
                            cv2.circle(frame, (ecx, ecy), 5, (255, 0, 0), -1)
                        emotion = self.emotion_recognizer.recognize_emotion(face)
                        activity_status = self.activity_tracker.track_activity(face, frame.shape)
                        cv2.putText(frame, f'Emotion: {emotion}', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
                        cv2.putText(frame, f'Activity: {activity_status}', (x, y+h+20), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
                else:
                    activity_status = self.activity_tracker.track_activity(None, frame.shape)
                    cv2.putText(frame, f'Activity: {activity_status}', (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)

                # Mute overlay
                if self.is_muted:
                    cv2.putText(frame, "Muted", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 50, 50), 3)

                # Convert for Tkinter
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(frame)
                img = img.resize((800, 600))
                imgtk = ImageTk.PhotoImage(image=img)
                self.video_label.imgtk = imgtk
                self.video_label.config(image=imgtk)
        else:
            self.video_label.config(image="", text="Video Off", fg="#fff", bg="#303134")
        self.root.after(20, self.update_video)

    def mute(self):
        self.is_muted = not self.is_muted

    def stop_video(self):
        self.is_video_on = not self.is_video_on

    def share_screen(self):
        print("Presenting...")

    def leave(self):
        self.cap.release()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = MeetingApp(root)
    root.mainloop()