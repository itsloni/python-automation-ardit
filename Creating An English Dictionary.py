import json

file = open("data.json") # reading the json file that's why load was used
data = json.load(file)
print(data["island"])

# We can create a function where we do:
def define(word):
    if word in data:
        return data[word]

word = input("Please enter a word: ")
definition = define(word.lower())
if definition:
    for item in definition:
        print(item)
else:
    print("Word not found")
