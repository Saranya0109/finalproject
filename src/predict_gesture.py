import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Load trained model
model = load_model("model/gesture_model.h5")

# IMPORTANT: order must match folder names
labels = ["hello", "no", "yes"]

def predict_gesture(frame):
    img = cv2.resize(frame, (64, 64))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)
    index = np.argmax(prediction)
    return labels[index]
