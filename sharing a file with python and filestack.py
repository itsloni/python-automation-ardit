# S o basically how this works is that we need to get what we want to upload and put it on a webserver and then
# then a public link to that file is generated and python brings create the public link as a string. btw python does the uploading of the fie.we can use a popular free service called filestack.com
# First you get your api key:
from filestack import Client
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("FILESTACK_API_KEY")

client = Client(api_key)
new_link = client.upload(filepath="uploading.txt")

print(new_link.url)