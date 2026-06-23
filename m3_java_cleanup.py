import os
import glob
import re

java_dir = '/data/data/com.termux/files/home/app_source/app/src/main/java/'

replacements = {
    'ContextCompat.getColor(activity, R.color.duration_background_color)': 'ThemeHelper.resolveColorFromAttr(activity, com.google.android.material.R.attr.colorSurfaceVariant)',
    'ContextCompat.getColor(activity, R.color.live_duration_background_color)': 'ThemeHelper.resolveColorFromAttr(activity, com.google.android.material.R.attr.colorErrorContainer)',
    'ContextCompat.getColor(itemBuilder.getContext(), R.color.duration_background_color)': 'ThemeHelper.resolveColorFromAttr(itemBuilder.getContext(), com.google.android.material.R.attr.colorSurfaceVariant)',
    'ContextCompat.getColor(itemBuilder.getContext(), R.color.live_duration_background_color)': 'ThemeHelper.resolveColorFromAttr(itemBuilder.getContext(), com.google.android.material.R.attr.colorErrorContainer)',
    'ContextCompat.getColor(context, R.color.duration_background_color)': 'ThemeHelper.resolveColorFromAttr(context, com.google.android.material.R.attr.colorSurfaceVariant)',
    'ContextCompat.getColor(context, R.color.live_duration_background_color)': 'ThemeHelper.resolveColorFromAttr(context, com.google.android.material.R.attr.colorErrorContainer)'
}

for root, _, files in os.walk(java_dir):
    for file in files:
        if file.endswith('.java') or file.endswith('.kt'):
            file_path = os.path.join(root, file)
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            new_content = content
            for old, new in replacements.items():
                new_content = new_content.replace(old, new)
                
            if new_content != content:
                # Add ThemeHelper import if missing
                if 'import org.schabi.newpipe.util.ThemeHelper;' not in new_content:
                    new_content = new_content.replace('import ', 'import org.schabi.newpipe.util.ThemeHelper;\nimport ', 1)
                
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Updated Java Color in {file_path}")
