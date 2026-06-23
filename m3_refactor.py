import os
import glob
import re

layout_dir = '/data/data/com.termux/files/home/app_source/app/src/main/res/layout/'

replacements = {
    'androidx.cardview.widget.CardView': 'com.google.android.material.card.MaterialCardView',
    '@color/light_background_color': '?attr/colorSurface',
    '@color/dark_background_color': '?attr/colorSurface',
    '@color/black_background_color': '?attr/colorSurface',
    '@color/light_dialog_background_color': '?attr/colorSurfaceContainerHigh',
    '@color/dark_dialog_background_color': '?attr/colorSurfaceContainerHigh',
    '?attr/contrast_background_color': '?attr/colorSurfaceVariant',
    '?attr/card_item_background_color': '?attr/colorSurfaceContainer',
    '?attr/card_item_contrast_color': '?attr/colorSurfaceVariant',
    '?attr/separator_color': '?attr/colorOutlineVariant',
    '@color/light_separator_color': '?attr/colorOutlineVariant',
    '@color/dark_separator_color': '?attr/colorOutlineVariant',
    '@color/black_separator_color': '?attr/colorOutlineVariant',
    '@color/light_youtube_primary_color': '?attr/colorPrimary',
    '@color/dark_youtube_primary_color': '?attr/colorPrimary',
    '@color/light_youtube_accent_color': '?attr/colorSecondary',
    '@color/dark_youtube_accent_color': '?attr/colorSecondary',
    '@color/light_text_color': '?attr/colorOnSurface',
    '@color/dark_text_color': '?attr/colorOnSurface',
    '@color/white': '?attr/colorOnSurface', # be careful with this, but usually text uses ?android:textColorPrimary
}

for file_path in glob.glob(os.path.join(layout_dir, '*.xml')):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    for old, new in replacements.items():
        if old != '@color/white': # skip global white replace to avoid breaking icons
            new_content = new_content.replace(old, new)
            
    # Convert text colors
    new_content = re.sub(r'android:textColor="@color/(?:dark|light|black)_text_color"', 'android:textColor="?attr/colorOnSurface"', new_content)
    new_content = re.sub(r'android:textColor="@color/(?:dark|light|black)_text_color_secondary"', 'android:textColor="?attr/colorOnSurfaceVariant"', new_content)
    
    # Material Cards should have appropriate M3 styling
    new_content = new_content.replace('<com.google.android.material.card.MaterialCardView', '<com.google.android.material.card.MaterialCardView style="?attr/materialCardViewFilledStyle"')

    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file_path}")
