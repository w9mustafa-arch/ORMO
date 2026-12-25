import glob, re
unfixed = 0
for file in glob.glob('*.html'):
    with open(file, 'r', encoding='utf-8') as f:
        c = f.read()
    if '>?' in c or '??' in c:
        # Check specifically for our known broken classes if they contain ?
        if re.search(r'class="(?:drop|drawer|feat)-ico">[^<]*\?[^<]*<', c):
            print(f'{file} still has broken icons')
            unfixed += 1
if unfixed == 0:
    print('All clear!')
