#Downloading a file from a website with python
import requests
link = "https://filesamples.com/samples/audio/mp3/Symphony%20No.6%20(1st%20movement).mp3"

req = requests.get(link)
content = req.content

with open("download.mp3", "wb") as file:
    file.write(content)

#Uploading a file using Python
url = "https://cgi-lib.berkeley.edu/ex/fup.cgi"
file = open("uploading.txt", "rb")# or you can use from pathlib import Path like below :
# filepath = Path("uploading.txt")
# with filepath.open("rb) as f:
#    re = requests.post(url, files={"file": f}) # same outcome

re = requests.post(url, files={"file": file})
