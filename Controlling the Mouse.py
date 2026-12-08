# How to control the mouse / keyboard via a python script.
# moving mouse, or typing keyboards texts even into a program currently opened on the screen.

# We use a third party python automation called pyautogui.

#we first get the position of teh mouse on the screen
import pyautogui
from google.protobuf import duration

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
pyautogui.click(234,980) #so for mac-ios systems  we have to first move and click using this line
pyautogui.dragTo(234, 980, button="right")# Then we have to repeat the coordinates again and now with the right click button set to "right"

# There is also a pyautogui method called .locateOnScreen() whit take in an image argument and is used to locate and image on the screen and then click the center of teh thing its locationg.
# Here is an example:
pyautogui.locateOnScreen('button.png') # suppose the "button.png" is an image of snapchat, it then looks for that image of the screen and then clicks it.

# So READ this well: You know lets say you have clicked on an app and then ypu want to be able to move the mouse to like other places in the application to click stuff you use moveto the move as shon belo:
pyautogui.moveTo(234,897, duration=1) # This is to move the mouse to the app for example
pyautogui.click(clicks=2)# so lets say this has now opened teh app and there are various sections in the app like settings , file, help, etc and you want to click on file , where you already know the position aspoer teh coordinates, so you simoly do
pyautogui.move(100, 890) # that means the coordinate inside the .move() method moves those coordinates relative to the coordinate of where you first clicked the app.

# SO THIS IS THE SUMMATION OF WHAT I MEAN:
# .moveTo() vs. .move() Quick Check
#
# - pyautogui.moveTo(234, 897) (Absolute):
#   Moves the cursor straight to pixel (234, 897) on your screen, no matter where the mouse started.
#
# - pyautogui.move(100, 890) (Relative):
#   Shifts the cursor +100 pixels right and +890 pixels down from wherever the mouse currently sits:
#   (234 + 100, 897 + 890) = (334, 1787).
#
# Tip: If you know the exact screen pixel of the "File" menu, use .moveTo().
#      If you know how many pixels over/down it sits from your last click, use .move().


#SO NOW USING THE .drag() method the original way.
# So lets say we want to draw on a screen in jspaint.com we have to first know the position of our cursor
# Now you ensure your cursor is in the jspaint page and then run below:
position1 = pyautogui.position()
print(position1) # This lets us know the exact position the mouse is on the website. eg x=300, y=899

pyautogui.moveTo(300, 899, duration=1) # This is to see the mouse move
pyautogui.click() # To click that position
pyautogui.drag(140, 0, duration=1, button="left") # Note that .drag() here is relative to that position of the mouse cause you are dragging from the last position the mouse moved.
pyautogui.drag(0, -140, duration=1, button="left") # This is another line that will just continue drawing what u want as it moves /changes position.
pyautogui.drag(-140, 0, duration=1, button="left")
pyautogui.drag(0,140, duration=1, button="left") # so as you see this literally draws a square because of the alternating positions. and note it is drawing cause the cursor was ion jspaint.come drawing board.





