import os
import glob
import re

directory = r"c:\Users\ali\Desktop\hossain\zovo4-dist"
files = glob.glob(os.path.join(directory, '*.html'))
verification_tag = '\n  <meta name="google-site-verification" content="gszcCrOet4H9jpN4Lco5AIYTKfwyTe8vID69P5hWjK8" />'

def add_meta_tag(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if already added
    if 'google-site-verification' in content:
        print(f"Already verified in {os.path.basename(filepath)}")
        return

    # Add after <meta name="author" content="Zovo">
    if '<meta name="author" content="Zovo">' in content:
        new_content = content.replace(
            '<meta name="author" content="Zovo">', 
            '<meta name="author" content="Zovo">' + verification_tag
        )
    else:
        # fallback, add after <head>
        new_content = content.replace(
            '<head>', 
            '<head>' + verification_tag
        )
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Added verification tag to {os.path.basename(filepath)}")
    else:
        print(f"Could not add to {os.path.basename(filepath)}")

for f in files:
    add_meta_tag(f)

print("Done.")
