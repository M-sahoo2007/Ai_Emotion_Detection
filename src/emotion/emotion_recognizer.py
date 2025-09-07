import random


class EmotionRecognizer:
    def __init__(self, model_path):
        pass   
    def recognize_emotion(self, face):
         
        emotions = ["Happy", "Sad", "Angry", "Tension"]
        return random.choice(emotions)