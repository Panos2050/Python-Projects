import os
import pprint as p

search_path = '/home/panos/Documents'
matches = []

# Define folders to ignore
ignored_folders = ['.venv', '.git', '__pycache__', '.idea', 'VirtualEnvironment']

for folder, subfolders, files in os.walk(search_path):
    # Skip folder if it contains any ignored name
    if any(ignored in folder for ignored in ignored_folders):
        continue
    
    for file in files:
        if file.lower().endswith('.txt'):
            full_path = os.path.join(folder, file)
            matches.append(full_path)

print("\n📄 Clean list of .txt files:")
p.pprint(matches)
