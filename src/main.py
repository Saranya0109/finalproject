import cv2
from predict_gesture import predict_gesture
from text_to_voice import speak

cap = cv2.VideoCapture(0)
last_gesture = ""

print("Show hand gesture to camera")
print("Press Q to quit")

while True:
    success, frame = cap.read()
    if not success:
        break

    gesture = predict_gesture(frame)

    if gesture != last_gesture:
        speak(gesture)
        last_gesture = gesture

    cv2.putText(frame, f"Gesture: {gesture}",
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2)

    cv2.imshow("Hand Gesture to Text & Voice", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()