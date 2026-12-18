import os

FLAG = os.environ.get("FLAG", "Alpaca{DUMMY}")

directory_path = input("New directory path > ")

# If the directory already exists, FileExistsError is raised.
os.mkdir(directory_path)

file_count = 0
for name in os.listdir(directory_path):
    if os.path.isfile(os.path.join(directory_path, name)):
        file_count += 1

if file_count == 0:
    print("There are no files as expected.")
else:
    print(f"Unbelievable! {FLAG}")

os.rmdir(directory_path)
