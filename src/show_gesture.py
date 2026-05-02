import cv2
import os

def show_gesture(word):

    # Get project root directory
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Build image path
    image_path = os.path.join(BASE_DIR, "gestures_display", f"{word}.jpg")

    print("Loading image:", image_path)

    img = cv2.imread(image_path)

    if img is None:
        print("Gesture image not found")
        return

    cv2.imshow("Hand Gesture", img)
    cv2.waitKey(2000)
    cv2.destroyAllWindows()