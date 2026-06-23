import os

file_path = '/data/data/com.termux/files/home/app_source/app/src/main/res/values/strings.xml'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

new_content = content.replace('PipePipe', 'Metal Pipe')

if new_content != content:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Renamed PipePipe to Metal Pipe in strings.xml")
else:
    print("No changes made.")
