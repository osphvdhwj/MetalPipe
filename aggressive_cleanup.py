import os
import glob
import re

project_dir = '/data/data/com.termux/files/home/app_source/app/src/main'

# Regexes
pattern_xml_color_text = re.compile(r'android:textColor="@color/(?!transparent|black|white)[a-zA-Z0-9_]+"')
pattern_xml_color_bg = re.compile(r'android:background="@color/(?!transparent|black|white)[a-zA-Z0-9_]+"')
pattern_xml_color_tint = re.compile(r'(android|app):tint="@color/(?!transparent|black|white)[a-zA-Z0-9_]+"')

pattern_java_get_color = re.compile(r'ContextCompat\.getColor\(([^,]+),\s*R\.color\.[a-zA-Z0-9_]+\)')

for root, _, files in os.walk(project_dir):
    for file in files:
        filepath = os.path.join(root, file)
        
        # 1. Branding (XML Strings)
        if file.endswith('.xml') and 'values' in root:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            new_content = content.replace('PipePipe', 'Metal Pipe')
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
        
        # 1. Branding (Java/KT Strings)
        elif file.endswith(('.java', '.kt')):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            new_content = content.replace('"PipePipe"', '"Metal Pipe"')
            new_content = new_content.replace('"PipePipe ', '"Metal Pipe ')
            new_content = new_content.replace(' PipePipe"', ' Metal Pipe"')
            
            # 2. Java Colors
            new_content = pattern_java_get_color.sub(r'ThemeHelper.resolveColorFromAttr(\1, com.google.android.material.R.attr.colorOnSurface)', new_content)
            
            if new_content != content:
                if 'ThemeHelper.resolveColorFromAttr' in new_content and 'import org.schabi.newpipe.util.ThemeHelper;' not in new_content:
                    new_content = new_content.replace('import ', 'import org.schabi.newpipe.util.ThemeHelper;\nimport ', 1)
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)

        # 3 & 4. XML Layouts
        elif file.endswith('.xml') and 'layout' in root:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Colors
            new_content = pattern_xml_color_text.sub('android:textColor="?attr/colorOnSurface"', content)
            new_content = pattern_xml_color_bg.sub('android:background="?attr/colorSurfaceVariant"', new_content)
            new_content = pattern_xml_color_tint.sub(r'\1:tint="?attr/colorOnSurfaceVariant"', new_content)
            
            # Widgets
            new_content = new_content.replace('<androidx.appcompat.widget.AppCompatTextView', '<com.google.android.material.textview.MaterialTextView')
            new_content = new_content.replace('</androidx.appcompat.widget.AppCompatTextView>', '</com.google.android.material.textview.MaterialTextView>')
            
            new_content = new_content.replace('<androidx.appcompat.widget.AppCompatButton', '<com.google.android.material.button.MaterialButton')
            new_content = new_content.replace('</androidx.appcompat.widget.AppCompatButton>', '</com.google.android.material.button.MaterialButton>')
            
            new_content = new_content.replace('<androidx.appcompat.widget.AppCompatCheckBox', '<com.google.android.material.checkbox.MaterialCheckBox')
            new_content = new_content.replace('</androidx.appcompat.widget.AppCompatCheckBox>', '</com.google.android.material.checkbox.MaterialCheckBox>')
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)

print("Aggressive cleanup complete.")
