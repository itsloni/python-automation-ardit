# How to control the mouse / keyboard via a python script.
# moving mouse, or typing keyboards texts even into a program currently opened on the screen.

# We use a third party python automation called pyautogui.

#we first get the position of teh mouse on the screen
import pyautogui

position = pyautogui.position() # This gives us the pixel position of the mouse on the screen
print(position)

