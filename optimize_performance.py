import os
import glob
import re

directory = "."
files = glob.glob(os.path.join(directory, '*.html'))

def optimize_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    
    # 1. Fix Accessibility (H1 -> H3 skip)
    new_content = new_content.replace('<h3 class="soc-title">', '<h2 class="soc-title">')
    
    # We need to replace the closing tag for soc-title specifically.
    # Since we can't easily target just that </h3>, we use regex
    new_content = re.sub(r'(<h2 class="soc-title">.*?)</h3>', r'\1</h2>', new_content, flags=re.DOTALL)

    # 2. Add defer to script to speed up rendering
    new_content = new_content.replace('<script src="script.js"></script>', '<script src="script.js" defer></script>')

    # 3. Preload Hero Image to fix 17s LCP
    # Find inline background hero images like url('images/pizzahut-hero.webp')
    match = re.search(r"url\('images/([^']+)'\)", new_content)
    if match and 'hero' in new_content[match.start()-50:match.start()]:
        img_name = match.group(1)
        preload_tag = f'\n  <link rel="preload" as="image" href="images/{img_name}">'
        if preload_tag not in new_content:
            # Add after <title>
            new_content = re.sub(r'(</title>)', r'\1' + preload_tag, new_content)
            
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Optimized {os.path.basename(filepath)}")
    else:
        print(f"Already optimized {os.path.basename(filepath)}")

for f in files:
    optimize_file(f)

print("Optimization complete!")
