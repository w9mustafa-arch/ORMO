import glob, re
for file in glob.glob('*.html'):
  with open(file, 'r', encoding='utf-8') as f:
    content = f.read()
  content = content.replace('<aside class="drawer"', '<div class="drawer"')
  content = content.replace('</aside>', '</div>')
  with open(file, 'w', encoding='utf-8') as f:
    f.write(content)
print('Done')
