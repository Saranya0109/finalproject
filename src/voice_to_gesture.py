from voice_to_text import listen_voice
from show_gesture import show_gesture

commands = ["hello", "yes", "no"]

while True:

    word = listen_voice()

    if word in commands:
        show_gesture(word)

    elif word == "quit":
        break

    else:
        print("Unknown command")