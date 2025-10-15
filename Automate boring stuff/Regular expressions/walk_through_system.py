import os

# where = os.getcwd()
# print(where)
for folder, subfolders, files in os.walk('/home/panos/Documents/python/PanosPyhtons/Automate boring stuff'):
    print(folder)
    print(subfolders)
    print(files)
