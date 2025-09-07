def load_model(model_path):
    import joblib
    return joblib.load(model_path)

def preprocess_image(image):
    import cv2
     
    resized_image = cv2.resize(image, (224, 224))
     
    normalized_image = resized_image / 255.0
    return normalized_image