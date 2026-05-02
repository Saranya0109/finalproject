import cv2
import os

gesture = input("Enter gesture name: ")  # hello / yes / no
folder = f"../dataset/{gesture}"
os.makedirs(folder, exist_ok=True)

cap = cv2.VideoCapture(0)
count = 0

print("Press 's' to save image | 'q' to quit")

while True:
    success, img = cap.read()
    cv2.imshow("Capture Gesture", img)

    key = cv2.waitKey(1)

    if key == ord('s'):
        cv2.imwrite(f"{folder}/{count}.jpg", img)
        print(f"Saved image {count}")
        count += 1

    if key == ord('q') or count == 200:
        break

cap.release()
cv2.destroyAllWindows()
