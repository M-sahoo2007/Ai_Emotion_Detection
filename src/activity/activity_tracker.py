class ActivityTracker:
    def __init__(self):
        pass

    def track_activity(self, face, frame_shape):
        if face is None:
            return "Warning: No face detected!"
        x, y, w, h = face
        frame_h, frame_w = frame_shape[:2]
         
        margin = 50
        if x < margin or x + w > frame_w - margin:
            return "Warning: Looking away from camera!"
        return "Active"