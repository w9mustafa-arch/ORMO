import glob, re
for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Preload style.css
    if '<link rel="preload" href="style.css" as="style">' not in content:
        content = content.replace('<link rel="stylesheet" href="style.css">', '<link rel="preload" href="style.css" as="style">\n  <link rel="stylesheet" href="style.css">')
    
    # Google fonts render block fix
    font_pattern = r'<link\s*href="https://fonts\.googleapis\.com/css2\?[^"]+"\s*rel="stylesheet">'
    def font_replacer(match):
        return match.group(0).replace('rel="stylesheet"', 'rel="stylesheet" media="print" onload="this.media=\'all\'"')
    content = re.sub(font_pattern, font_replacer, content)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
print("Done")
