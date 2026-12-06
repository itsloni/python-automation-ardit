# Reddit is a social media platform that  consists of sub reddit are like forums and each forums have specific interests.
# so there are subreddits for all possible things that you can imagine.

# Normally we would have used praw but recently reddit changed their api access and stopped post requests so
# we have to use a third party free  to search for a reddit API and then use that Api with requests library to extract the info we want / call the reddit platform

import requests

url = ""
querstrings = {
    "subreddit" : "teslamotors",
    "sort" : "hot"
}

headers = {
    "X-RapidAPI-Key" : "",
    "X-RapidAPI-Host" : ""
}


