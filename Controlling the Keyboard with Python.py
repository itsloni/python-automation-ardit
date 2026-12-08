# Here we're going to look at controlling the keyboard using python
import pyautogui
import time
#First to test this we create a text file eg "sample.txt" so we can control the keyboard and actually practice writing text inside the keyboard.
# After we must get the position of the cursor as it hovers over the text file.

position = pyautogui.position()
print(position) # so it gives you the position which is Point(x=132, y=200)

# Then we double-click the file to open it

pyautogui.doubleClick(132, 200)

# Then because teh cursor for text that constantly blink could be anywhere we need to make it be at the end of teh line hence here we then control the keyboard
# To press teh down arrow key which automatically moves the cursor in a text to the end of the line.
# The method we are to use it the .press() method which expects one of the keyboards keys e.g "down" which means the down arrow key.

time.sleep(3)
pyautogui.press("down") # This happens quite fast so if you wanna see it happen gradually we can import time and use the .sleep() method so we see it
pyautogui.press("enter") # This is used so then now that the cursor of the text is at the end of the line, we can now press "enter" so it moves to a new empty line.
