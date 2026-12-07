# Reddit is a social media platform that  consists of sub reddit are like forums and each forums have specific interests.
# so there are subreddits for all possible things that you can imagine.

# Normally we would have used praw but recently reddit changed their api access and stopped post requests so
# we have to use a third party free  to search for a reddit API and then use that Api with requests library to extract the info we want / call the reddit platform

#ANOTHER IMPORTANT REDDIT UPDATE!!!!!!!!!!!!! as of Dec 2026
# Reddit is a social media platform made up of forums called subreddits, each focused on a specific topic.
# Because Reddit closed self-service API keys for external Python scripts (PRAW) and moved bots onto
# their own hosted Devvit platform, external Python scripts can no longer log in to create posts.
# Instead, we use a third-party read-only API (via RapidAPI) with Python's requests library to fetch public posts and comments.


import requests
import json
import os
from dotenv import load_dotenv
load_dotenv()
url = "https://reddit3.p.rapidapi.com/v1/reddit/search"
querstrings = {
    "search" : "Optimus",
    "subreddit" : "teslamotors",
    "sortType" : "relevance",
    "timeFilter" : "day"
}

headers = {
    "X-RapidAPI-Key" : os.getenv("X-RapidAPI-Key"),
    "X-RapidAPI-Host" : "reddit3.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querstrings)
data= response.json() # This converts an API response into a python dictionary
clean_data = json.dumps(response.json(), indent=4) # This converts the python dictionary into a json string
print(f"{clean_data}\n\n\n")

post_url = "https://reddit3.p.rapidapi.com/v1/reddit/post"

for body in data["body"]:
    title = body["title"]
    link = body["url"]

    single_post = requests.get(post_url, headers=headers, params={"url" : link}).json()

    for comment in single_post["body"]["post_comments"]:
        author = comment["author"]
        content = comment["content"]

        print(f"{author} : {content}")

    break
