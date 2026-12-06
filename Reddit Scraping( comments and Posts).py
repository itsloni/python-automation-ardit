# Reddit is a social media platform that  consists of sub reddit are like forums and each forums have specific interests.
# so there are subreddits for all possible things that you can imagine.

# Normally we would have used praw but recently reddit changed their api access and stopped post requests so
# we have to use a third party free  to search for a reddit API and then use that Api with requests library to extract the info we want / call the reddit platform

import requests
import json
url = ""
querstrings = {
    "subreddit" : "teslamotors",
    "sort" : "hot"
}

headers = {
    "X-RapidAPI-Key" : "",
    "X-RapidAPI-Host" : ""
}

response = requests.get(url, headers=headers, params=querstrings)
print(response.json()) # This converts an API response into a python dictionary
json.dumps(response.json(), indent=4) # This converts the python dictionary into a json string
