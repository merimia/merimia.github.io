import re, sys
P = sys.argv[1]
s = open(P, encoding='utf-8-sig').read()

marks = ['<!-- 01 MOI -->', '<!-- 02 DEHORS -->', '<!-- 03 PROJETS -->', '<!-- 04 LIVRES -->', '<!-- 05 PARCOURS -->']
end = '<section id="contact">'
pos = [s.index(m) for m in marks] + [s.index(end)]
blocks = {}
for i, key in enumerate(['moi', 'dehors', 'projets', 'livres', 'parcours']):
    blocks[key] = s[pos[i]:pos[i + 1]]
head, tail = s[:pos[0]], s[pos[-1]:]
order = ['moi', 'projets', 'parcours', 'dehors', 'livres']
titles = {'moi': 'MOI', 'projets': 'PROJETS', 'parcours': 'PARCOURS', 'dehors': 'DEHORS', 'livres': 'LIVRES'}
out = []
for n, key in enumerate(order, 1):
    b = blocks[key]
    b = re.sub(r'^<!-- \d\d [A-Z]+ -->', '<!-- %02d %s -->' % (n, titles[key]), b)
    b = re.sub(r'<span class="num">\d\d</span>', '<span class="num">%02d</span>' % n, b, count=1)
    out.append(b)
s = head + ''.join(out) + tail

# menu du haut
s = re.sub(r'<nav><a href="#moi">.*?</nav>',
           '<nav><a href="#moi">Moi</a><a href="#projets">Projets</a><a href="#parcours">Parcours</a><a href="#dehors">Dehors</a><a href="#livres">Livres</a><a href="#contact">Contact</a></nav>', s, count=1, flags=re.S)

# index
idx = ('<div class="idx" id="idx">\n'
       '      <a href="#moi" data-i="0" class="on"><small>01</small>Moi<em>portrait</em></a>\n'
       '      <a href="#projets" data-i="1"><small>02</small>Projets<em>4 piliers</em></a>\n'
       '      <a href="#parcours" data-i="2"><small>03</small>Parcours<em>2023 → 2027</em></a>\n'
       '      <a href="#dehors" data-i="3"><small>04</small>Dehors<em>photos</em></a>\n'
       '      <a href="#livres" data-i="4"><small>05</small>Bibliothèque<em>livres</em></a>\n'
       '    </div>')
s = re.sub(r'<div class="idx" id="idx">.*?</div>', idx, s, count=1, flags=re.S)
imgs = ('<div class="r">\n'
        '    <img class="on" src="img/portrait-ayat.jpg" alt="Portrait d\'Ayat Merimi">\n'
        '    <img src="img/galerie/setup-nuit.jpg" alt="">\n'
        '    <img src="img/galerie/thermes.jpg" alt="">\n'
        '    <img src="img/galerie/lac.jpg" alt="">\n'
        '    <img src="img/livres/mountain-is-you.jpg" alt="" style="padding:150px 170px 120px">\n'
        '    ')
s = re.sub(r'<div class="r">.*?(?=<span class="cap" id="cap">)', imgs, s, count=1, flags=re.S)

# scripts
s = s.replace("const names=['Moi','Dehors','Projets','Bibliothèque','Parcours'];", "const names=['Moi','Projets','Parcours','Dehors','Bibliothèque'];")
s = s.replace("['moi','dehors','projets','livres','parcours','contact'].forEach", "['moi','projets','parcours','dehors','livres','contact'].forEach")
s = s.replace("const nm={moi:'Moi',dehors:'Dehors',projets:'Projets',livres:'Livres',parcours:'Parcours',contact:'Contact'};",
              "const nm={moi:'Moi',projets:'Projets',parcours:'Parcours',dehors:'Dehors',livres:'Livres',contact:'Contact'};")

# fonds : moi/dehors = fond, parcours/livres = doux, projets = panneau
s = s.replace('#moi,#livres{background:var(--bg)}\n#dehors,#parcours{background:var(--soft)}', '#moi,#dehors{background:var(--bg)}\n#parcours,#livres{background:var(--soft)}')
s = s.replace('#dehors .card,#parcours .card{background:var(--bg)}', '#parcours .card,#livres .card{background:var(--bg)}')
s = s.replace(".rv{transition:none!important}", ".rv{transition:none!important}body{transition:none!important}")
open(P, 'w', encoding='utf-8').write(s)
print('ok')
