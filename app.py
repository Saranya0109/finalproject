from flask import Flask, send_file
import subprocess

app = Flask(__name__)

@app.route("/")
def home():
    return send_file("home.html")


@app.route("/gesture_to_text")
def gesture_to_text():
    subprocess.Popen(["python", "src/main.py"])
    return "Gesture recognition started"


@app.route("/voice_to_gesture")
def voice_to_gesture():
    subprocess.Popen(["python", "src/voice_to_gesture.py"])
    return "Voice to gesture started"


if __name__ == "__main__":
    app.run(debug=True)