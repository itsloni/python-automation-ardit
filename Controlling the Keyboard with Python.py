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
# Now we use eh .write() method to write text or symbols, while .press() is for pressing non character keys.
pyautogui.write("Python is good too.\n") # So we have written and notice a  break line was added which was done so that it moves to the next line, not necessary

#NOW IMAGINE YOU WANT TO SELECT(HIGHLIGHT) ALL THE THINGS YOU HAVE WRITTEN IN YOUR TEXT AND THEN COPY THEM. we use the .hotkey() method which expects a combination of keys.
# so for example you know if you want to select all text in windows its control + A and in mac-ios its command + A so those are the way the .hotkey() method acepts but the + becomes a comma ','. see below:
pyautogui.hotkey("control", "a") # This literally means control + a
# Then to copy using the same .hotkey() method we just write control + c
pyautogui.hotkey("control", "c")
pyautogui.press("down") #This is just to moved down a line and note if you want to press the down key multiple time, you simply make it a list like below:
pyautogui.press(["down", "down", "down"]) # so here the down key is pressed 3 times
pyautogui.press(3*["down"]) # This is a faster way if lets say the number of times you want is a lot or cant type the down too much

#Then we can paste the copied text by using control + v
pyautogui.hotkey("control", "v") # You text get pasted.

# Currently to paste those text in lets say pycharm / python right now it's not possible because the copied text is  in the view of the text file SO COPYING FROM ON ETXT FILE TO ANOTHER WORKS BUT FROM TXT TO ANY OTHER TYPE OF File is not possible.
#However it is  POSSIBLE ONLY by using an external library which is designed to process the text that has been copied in the clip board.

# SO FIRST WE ACCESS THE POSITION OF THE FILE THAT CONTAINS WHAT WE WANT TO ACCESS. the we use the pyperclip standard library
import pyperclip

text = pyperclip.paste() # This will automatically give access tpo the most recent text on the clip board and then process it.
print(text) #to see the copied text we print it so we know it actually pasted it
# since we also imported pyautogui, we can use it to show us teh pasted /cop[ied text rather on ou screen by doing belo:
pyautogui.alert(text)

# So whatever you wanna do with the text depends on the scenario, but this is typically how to access the clipoard text in python.
