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
# from pathlib import Path
#
# root_dir = Path("fylez")
# file_path = root_dir.glob("**/*")
#
# for file in file_path:
#
#     with open(file, "r") as text:
#         contents = text.read()
#         new_content = contents[:-1]
#
#     with open(file, "w") as file_0:
#         file_0.write(new_content)
#
# Replacing words from multiple files
from pathlib import Path

root_dir = Path("fylez")
file_path = root_dir.glob("**/*")

for file in file_path:

    with open(file, "r") as text:
        contents = text.read()
        new_content = contents.replace("amount", "units")

    with open(file, "w") as file_0:
        file_0.write(new_content)


