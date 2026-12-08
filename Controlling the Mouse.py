# How to control the mouse / keyboard via a python script.
# moving mouse, or typing keyboards texts even into a program currently opened on the screen.

# We use a third party python automation called pyautogui.

#we first get the position of teh mouse on the screen
import pyautogui

position = pyautogui.position() # This gives us the pixel position of the mouse on the screen
# print(position) # It gives Point(x=334, y=777) so it gives the pixel position of the mouse on the screen.

# so the idea is we use the .position()
#method to know where the mouse it so we can identify the location of where what we want tpo click is.
#then we then use the .moveTo() method after you have gotten the position of the place you want to click and then teh mouse moves there. libe below:
pyautogui.moveTo(139, 124, duration=1) # The duration basically means that the mouse moves there in the duration of a second which makes it smoother.

# to click the position you use the .click() method. NOTE: IT IS A SINGLE CLICK
pyautogui.click()

#Now for a double click you add a parameter inside the .click() method like below:
pyautogui.click(clicks=2)
# ALTERNATIVELY YOU CAN USE TEHE .doubleclick() method
pyautogui.doubleClick()

# if you want to automatically move and click a position you put the coordinates inside the .click() method
pyautogui.click(139,280) # so here we don't have to move the mouse  to a position and click we just directly do that combined.

# Now to right-click you simple do teh below: Note: by default the .click() method clicks the left button normally
pyautogui.click(134, 890, button="right") # So this will move mouse to the location and then right click that location. NOTE: THIS IS THE WAY U RIGHT-CLICK ON WINDOWS

#BUT IF YOU WANT TO RIGHT-CLICK ON MAC-IOS YOU WILL HAVE TO USE TEH .dragTo()method
pyautogui.click(234,980) # so for mac-ios systems  we have to first move and click using this line
pyautogui.dragTo(234, 980, button="right")# Then we have to repeat the coordinates again and now with the right click button set to "right"

# There is also a pyautogui method called .locateOnScreen() whit take in an image argument and is used to locate and image on the screen and then click the center of teh thing its locationg.
# Here is an example:
pyautogui.locateOnScreen('button.png') # suppose the "button.png" is an image of snapchat, it then looks for that image of the screen and then clicks it.

