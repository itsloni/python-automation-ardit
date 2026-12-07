
#To capture screenshot we use the mss library
from mss import MSS
from pathlib import Path
from datetime import datetime
import time
root_dir = Path("Screenshots-Folder")

count = 1
while True:
    with MSS() as screen:
        now = datetime.now()
        print(now)
        clean_time = now.strftime("%Y-%m-%d %H:%M:%S")
        print(clean_time)
        if now:

            screen.shot(output=f"{root_dir}/{clean_time}.png") # THIS IS HOW TO TAKE A SCREENSHOT
            print(count)
            count += 1
        time.sleep(600)

