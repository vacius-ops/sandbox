import pyautogui
import time
import threading
from pynput import keyboard

running = True

def on_press(key):
    global running
    if key == keyboard.Key.esc:
        running = False
        return False  # Stop listener

def move_mouse_continuously():
    x, y = 100, 200
    dx, dy = 10, 10
    while running:
        pyautogui.moveTo(x, y)
        x = (x + dx) % pyautogui.size().width
        y = (y + dy) % pyautogui.size().height
        time.sleep(0.1)

listener = keyboard.Listener(on_press=on_press)
listener.start()

move_mouse_continuously()
listener.join()
