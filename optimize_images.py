import os
import glob
import re

files = glob.glob('*.html')

# 1. Logo replacement
# Original: <img src="images/logo.svg" alt="Zovo" style="height: 36px; width: auto; object-fit: contain;">
# Note: Indentation and spaces might vary, so using a flexible replacement.
logo_pattern = r'<img src="images/logo\.svg" alt="Zovo" style="height: 36px; width: auto; object-fit: contain;">'
logo_replacement = '<img src="images/logo.svg" alt="Zovo" width="120" height="36" style="height: 36px; width: auto; object-fit: contain;">'

# 2. Service images (usually in index.html or service pages)
# Example: <img src="images/kfc.webp" alt="KFC" class="svc-img">
service_pattern = r'<img src="images/(.*?)\.(png|svg|jpg)" alt="(.*?)" class="svc-img">'
service_replacement = r'<img src="images/\1.\2" alt="\3" width="80" height="80" class="svc-img" loading="lazy">'

def optimize_images(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    # Replace Logo
    new_content = re.sub(logo_pattern, logo_replacement, new_content)
    
    # Replace service images (only if class="svc-img" is present)
    new_content = re.sub(service_pattern, service_replacement, new_content)
    
    # Also handle the logo in the drawer and footer which might have slight variations
    # <img src="images/logo.svg" alt="Zovo" style="height: 36px; width: auto; object-fit: contain;">
    # It seems they are mostly identical based on grep.
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Optimized images in {filepath}")
    else:
        print(f"No optimization needed for {filepath}")

for f in files:
    optimize_images(f)

print("Done.")
