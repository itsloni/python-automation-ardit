#To capture screenshot we use the mss library
from mss import MSS

with MSS() as screen:
    screen.shot(output="screenshot.png") # THIS IS HOW TO TAKE A SCREENSHOT