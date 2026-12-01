# To read a file ypu ise teh open() function

file = open("fileone.txt", "w")
file.write("""Hello Eledumare, How are you I hope you're fine?
Be of good cheer for Unimaginable miracles are on the way, my SON loni!
""")
file.write("Happiness\n\n")
file.write("LFG!!!")
file.close()

# removing last character from a file:
with open("file3.csv", "r") as file:
    content = file.read()

modified_file = content[:-1]

with open("file3.csv", "w") as file:
    file.write(modified_file)


# Removing the last characters from multiple files


