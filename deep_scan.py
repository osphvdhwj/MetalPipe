import os
import glob
import re

project_dir = '/data/data/com.termux/files/home/app_source/app/src/main'
report_file = '/data/data/com.termux/files/home/.suroot/.gemini/antigravity-cli/brain/5556c7c8-ea10-4c37-8279-b9da34ef620c/m3_deep_scan_report.md'

# Patterns to search for
pattern_old_name = re.compile(r'PipePipe', re.IGNORECASE)
pattern_get_color = re.compile(r'ContextCompat\.getColor\(')
pattern_hardcoded_color = re.compile(r'android:(?:background|textColor|tint|backgroundTint)="?@color/(?!transparent|black|white)[a-zA-Z0-9_]+"?')
pattern_legacy_widget = re.compile(r'<(?:androidx\.appcompat\.widget|android\.support)\.')

report = ["# Deep Scan Report: M3 & Branding Migration\n"]
report.append("This report highlights remaining elements in the codebase that may require manual attention to achieve a 100% perfect Material 3 implementation and branding update.\n\n")

# 1. Branding Check
report.append("## 1. Remaining Branding References (PipePipe)\n")
branding_issues = []
for root, _, files in os.walk(project_dir):
    for file in files:
        if file.endswith(('.java', '.kt', '.xml', '.gradle', '.pro')):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    for i, line in enumerate(f):
                        if pattern_old_name.search(line):
                            branding_issues.append(f"- **{os.path.relpath(filepath, project_dir)}** (Line {i+1})")
            except Exception:
                pass

if branding_issues:
    report.append(f"Found {len(branding_issues)} remaining references:\n")
    report.extend(branding_issues[:50])
    if len(branding_issues) > 50:
        report.append(f"- *...and {len(branding_issues) - 50} more.*")
else:
    report.append("✅ No legacy branding references found.\n")

report.append("\n## 2. Hardcoded Java Colors\n")
java_color_issues = []
for root, _, files in os.walk(os.path.join(project_dir, 'java')):
    for file in files:
        if file.endswith(('.java', '.kt')):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                for i, line in enumerate(f):
                    if pattern_get_color.search(line):
                        java_color_issues.append(f"- **{os.path.relpath(filepath, project_dir)}** (Line {i+1})")

if java_color_issues:
    report.append("The following files still use `ContextCompat.getColor`, which may bypass M3 Dynamic Colors:\n")
    report.extend(java_color_issues)
else:
    report.append("✅ No programmatic color overrides found.\n")

report.append("\n## 3. Legacy XML Color Hardcoding\n")
xml_color_issues = []
for root, _, files in os.walk(os.path.join(project_dir, 'res', 'layout')):
    for file in files:
        if file.endswith('.xml'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                for i, line in enumerate(f):
                    if pattern_hardcoded_color.search(line):
                        xml_color_issues.append(f"- **{file}** (Line {i+1}): `{line.strip()}`")

if xml_color_issues:
    report.append("These layouts use specific `@color/` values instead of M3 `?attr/` roles:\n")
    report.extend(xml_color_issues[:50])
    if len(xml_color_issues) > 50:
        report.append(f"- *...and {len(xml_color_issues) - 50} more.*")
else:
    report.append("✅ Layouts are using proper semantic attributes.\n")

report.append("\n## 4. Legacy Widgets (AppCompat/Support)\n")
widget_issues = []
for root, _, files in os.walk(os.path.join(project_dir, 'res', 'layout')):
    for file in files:
        if file.endswith('.xml'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                for i, line in enumerate(f):
                    if pattern_legacy_widget.search(line):
                        widget_issues.append(f"- **{file}** (Line {i+1})")

if widget_issues:
    report.append("These layouts still use older AppCompat widgets instead of standard/Material versions:\n")
    report.extend(widget_issues[:20])
    if len(widget_issues) > 20:
        report.append(f"- *...and {len(widget_issues) - 20} more.*")
else:
    report.append("✅ No legacy AppCompat/Support widgets found.\n")

report.append("\n## 5. PNG Icon Assets\n")
png_count = 0
for root, _, files in os.walk(os.path.join(project_dir, 'res')):
    if 'drawable' in root or 'mipmap' in root:
        for file in files:
            if file.endswith('.png'):
                png_count += 1

if png_count > 0:
    report.append(f"⚠️ Found **{png_count}** legacy `.png` files in the resources. These cannot be dynamically styled by Material 3 and should ideally be replaced with VectorDrawables (`.xml`).\n")
else:
    report.append("✅ No PNG assets found. App uses vector graphics exclusively.\n")

with open(report_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(report))

print(f"Report generated at {report_file}")
