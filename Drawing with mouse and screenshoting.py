# To run this script ensure to USE WINDOWS NOT VIRTUAL BOX (UBUNTU) BECAUSE WAYLAND BLOCKS PYAUTOGUI and MSS access.
import pyautogui
from mss import MSS, tools

position = pyautogui.position()
print(position)

pyautogui.moveTo(16, 299, duration=1)
pyautogui.click()
pyautogui.moveTo(152, 448, duration=1)
pyautogui.click()
pyautogui.drag(60, 0, duration=1, button="left") # starting line
pyautogui.drag(0, -6, duration=1, button="left") # drags up
pyautogui.drag(60, 0, duration=1, button="left") # drags forward
pyautogui.drag(0, 12, duration=1, button="left") # drags down below teh starting line level
pyautogui.drag(-60, 0, duration=1, button="left") # drags backwards
pyautogui.drag(0, -12, duration=1, button="left") # drags up to the starting line level
pyautogui.drag(60, 0, duration=1, button="left") # drags up again
pyautogui.drag(0, 6, duration=1, button="left") # drags down again
pyautogui.drag(100, 0, duration=1, button="left") # drags forward
pyautogui.drag(0, -120, duration=1, button="left") # drags up
pyautogui.move(0, -40, duration=1) # mouse moves up a bit
pyautogui.drag(0, -40, duration=1, button="left") # drags up
pyautogui.drag(-220, 0, duration=1, button="left") # drags backwards
pyautogui.drag(0, 200, duration=1, button="left") # drags down to starting point
#
with MSS() as screen:
    part = {"top" : 240, "left" : 140, "width" : 245, "height" : 220}
    image = screen.grab(part)
    tools.to_png(image.rgb, image.size, output="2D_plan-of-room_image.png")