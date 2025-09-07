import cv2


class FaceDetector:
    def __init__(self, model_path):
        self.model = self.load_model(model_path)

    def load_model(self, model_path):
         
        return cv2.CascadeClassifier(model_path)

    def detect_faces(self, image):
         
        if image.dtype != 'uint8':
            image = (image * 255).clip(0, 255).astype('uint8')
         
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
         
        faces = self.model.detectMultiScale(gray_image, scaleFactor=1.1, minNeighbors=5)
         
        if hasattr(faces, 'tolist'):
            return faces.tolist()
        else:
            return []