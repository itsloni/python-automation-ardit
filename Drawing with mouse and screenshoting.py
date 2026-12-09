import pyautogui
from mss import MSS

position = pyautogui.position()
print(position)

pyautogui.moveTo(position)
pyautogui.click()
pyautogui.drag() # starting line
pyautogui.drag() # drags up
pyautogui.drag() # drags forward
pyautogui.drag() # drags down below teh starting line
pyautogui.drag() # drags backwards