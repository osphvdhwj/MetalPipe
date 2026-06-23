import os
import glob

layout_dir = '/data/data/com.termux/files/home/app_source/app/src/main/res/layout/'

for file_path in glob.glob(os.path.join(layout_dir, '*.xml')):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content.replace('androidx.appcompat.widget.Toolbar', 'com.google.android.material.appbar.MaterialToolbar')
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file_path}")
