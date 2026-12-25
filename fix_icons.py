import glob, re
replacements = [
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*KFC', r'\g<1>🍗\g<2>KFC'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*McDonald', r'\g<1>🍔\g<2>McDonald'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*Pizza', r'\g<1>🍕\g<2>Pizza'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*Pharmacie', r'\g<1>💊\g<2>Pharmacie'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*Courses', r'\g<1>🛒\g<2>Courses'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*Pressing', r'\g<1>👔\g<2>Pressing'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*Fleurs', r'\g<1>💐\g<2>Fleurs'),
  (r'(class="(?:drop|drawer)-ico">)\?(</span>)\s*Golf', r'\g<1>⛳\g<2>Golf'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*Accueil', r'\g<1>🏠\g<2>Accueil'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)[^a-zA-Z]*propos', r'\g<1>ℹ️\g<2>À propos'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*Destination', r'\g<1>📍\g<2>Destination'),
  (r'(class="(?:drop|drawer)-ico">)\?\?(</span>)\s*Contact', r'\g<1>📞\g<2>Contact')
]
for file in glob.glob('*.html'):
  with open(file, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()
  for pat, rep in replacements:
    content = re.sub(pat, rep, content)
  content = re.sub(r'<div class="feat-ico">\?</div>(\s*<div>\s*<h3 class="feat-title">Disponible)', r'<div class="feat-ico">🕒</div>\g<1>', content)
  content = re.sub(r'<div class="feat-ico">\?</div>(\s*<div>\s*<h3 class="feat-title">Livraison)', r'<div class="feat-ico">🚀</div>\g<1>', content)
  content = re.sub(r'<div class="feat-ico">\?\?\?</div>(\s*<div>\s*<h3 class="feat-title">Service)', r'<div class="feat-ico">💼</div>\g<1>', content)
  content = re.sub(r'<div class="feat-ico">\?\?</div>(\s*<div>\s*<h3 class="feat-title">Prix)', r'<div class="feat-ico">💰</div>\g<1>', content)
  content = re.sub(r'<div class="testi-stars">\?\?\?\?\?</div>', r'<div class="testi-stars">⭐⭐⭐⭐⭐</div>', content)
  
  with open(file, 'w', encoding='utf-8') as f:
    f.write(content)
print('Icons fixed!')
