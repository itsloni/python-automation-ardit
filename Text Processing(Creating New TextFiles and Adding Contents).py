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
file_path = list(root_dir.glob("**/*"))
#
# for file in file_path:
#
#     with open(file, "r") as text:
#         contents = text.read()
#         new_content = contents.replace("amount", "units")
#
#     with open(file, "w") as file_0:
#         file_0.write(new_content)


# # Merging content of all Text files within a folder into one. Particularly csv files
for file in file_path:
    if file.name == "file_merge":
        continue
    with open(file, "r") as text:
        contents = text.read()

    with open(f"{root_dir}/file_merge", "a") as file_0:
        file_0.write(contents + "\n")
#
# # Another method for merging text files into one is having an empty string just like below:
#
merged = ""
for file in file_path:
    with open(file, "r") as text:
        contents = text.read()
        merged += contents + "\n"

    with open("file_merge", "w") as file_0:
        file_0.write(merged)


# Merging Text files without the header
# merged = ""
# for index, file in enumerate(file_path):
#     with open(file, "r") as text:
#         contents = text.readlines() # Note the readline is used to get the content on a line by line basis.
#         if index == 0:
#             content = "".join(contents)
#             merged += content + "\n"
#         else:
#             content = "".join(contents[1:])
#             merged += content + "\n"
#
#     with open("without_merge", "w") as file_0:
#         file_0.write(merged)

# # REPLACING LINES FROM TEXT
with open("without_merge", "r") as file:
    contents = file.readlines()

contents[0] = "ID, AMOUNT,COST\n"

with open("without_merge", "w") as file:
    file.writelines(contents)