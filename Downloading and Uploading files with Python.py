#Downloading a file from a website with python
import requests
link = "https://filesamples.com/samples/audio/mp3/Symphony%20No.6%20(1st%20movement).mp3"

req = requests.get(link)
content = req.content

with open("download.mp3", "wb") as file:
    file.write(content)