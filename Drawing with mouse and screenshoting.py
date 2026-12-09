import pyautogui
from mss import MSS, tools

position = pyautogui.position()
print(position)

pyautogui.moveTo(position)
pyautogui.click()
pyautogui.drag() # starting line
pyautogui.drag() # drags up
pyautogui.drag() # drags forward
pyautogui.drag() # drags down below teh starting line level
pyautogui.drag() # drags backwards
pyautogui.drag() # drags up to the starting line level
pyautogui.drag() # drags up again
pyautogui.drag() # drags forward again
pyautogui.drag() # drags down to the starting line level
pyautogui.drag() # drags forward
pyautogui.drag() # drags up
pyautogui.move() # mouse moves up a bit
pyautogui.drag() # drags up
pyautogui.drag() # drags backwards
pyautogui.drag() # drags down to starting point

with MSS() as screen:

    part = {"top" : , "left" : , "width" : , "height" : }
    image = screen.grab(part)
    tools.to_png(image.rgb, image.size, output="2D_plan-of-room_image.png")