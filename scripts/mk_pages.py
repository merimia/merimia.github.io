import re, sys, os
M = sys.argv[1]
src = open(os.path.join(M, 'index.html'), encoding='utf-8-sig').read()

head = src[:src.index('<body')]
pet = src[src.index('<div id="pet"'):src.index('<header id="hd">')].strip()
foot = src[src.index('<footer>'):src.index('</footer>') + len('</footer>')]
hdr = src[src.index('<header id="hd">'):src.index('</header>') + len('</header>')]
js_a = src[src.index('const $='):src.index('/* index : survol = photo */')]
js_pet = src[src.index('/* petit nuage compagnon */'):src.index('/* vidéos de fond')]

pages = [  # fichier, titre, entrée active du menu
    ('moi.html', 'Moi', 'moi'),
    ('projets.html', 'Projets', 'projets'),
    ('scanner.html', 'Scanner de vulnérabilités web', 'projets'),
    ('intrusion.html', 'Détection d’intrusion', 'projets'),
    ('parcours.html', 'Parcours', 'parcours'),
    ('galerie.html', 'La vie en dehors de l’écran', 'dehors'),
]

def make(fn, title, active):
    h = head
    h = re.sub(r'<title>.*?</title>', '<title>%s — Ayat Merimi</title>' % title, h, count=1, flags=re.S)
    extra = ('<style>\n'
             'body.sub main{min-height:calc(100svh - 120px)}\n'
             'body.sub header .logo{display:inline-block}\n'
             '</style>\n')
    h = h.replace('</head>', extra + '</head>', 1)
    hd = hdr.replace('href="#top"', 'href="index.html"')
    tg = {'top': 'index.html', 'moi': 'moi.html', 'projets': 'projets.html', 'parcours': 'parcours.html', 'dehors': 'galerie.html',
          'livres': 'index.html#livres', 'contact': 'index.html#contact'}
    nav = ''.join('<a href="%s"%s>%s</a>' % (tg[i], ' class="act"' if i == active else '', l)
                  for i, l in [('top', 'Accueil'), ('moi', 'Moi'), ('projets', 'Projets'), ('parcours', 'Parcours'),
                               ('dehors', 'Dehors'), ('livres', 'Livres'), ('contact', 'Contact')])
    hd = re.sub(r'<nav[^>]*>.*?</nav>', '<nav id="menu">' + nav + '</nav>', hd, count=1, flags=re.S)
    hd = hd.replace('<header id="hd">', '<header id="hd" class="on">')
    fp = os.path.join(M, 'contenu', fn)
    frag = open(fp, encoding='utf-8').read() if os.path.exists(fp) else ''
    body = ('<body data-pal="1" class="sub">\n<div id="bar"></div>\n' + pet + '\n' + hd + '\n\n'
            '<main id="contenu" aria-label="%s">\n' % title + frag + '\n</main>\n\n' + foot + '\n\n<script>\n' + js_a +
            "const bar=$('#bar');addEventListener('scroll',()=>{const h=document.documentElement.scrollHeight-innerHeight;bar.style.width=(h>0?scrollY/h*100:0)+'%'},{passive:true});\n" +
            js_pet + '</script>\n</body></html>\n')
    open(os.path.join(M, fn), 'w', encoding='utf-8').write(h + body)

for fn, t, a in pages:
    make(fn, t, a)

# boutons de la page principale
s = src
rep = [
    ('<a class="btn" href="#">Me découvrir', '<a class="btn" href="moi.html">Me découvrir'),
    ('<a class="btn" href="ia-cyber.html">Voir les projets', '<a class="btn" href="projets.html">Voir les projets'),
    ('<a class="btn" href="#">Voir mon parcours', '<a class="btn" href="parcours.html">Voir mon parcours'),
    ('<a class="btn" href="#">Voir la galerie', '<a class="btn" href="galerie.html">Voir la galerie'),
]
for a, b in rep:
    if a in s:
        s = s.replace(a, b)
open(os.path.join(M, 'index.html'), 'w', encoding='utf-8').write(s)
print('ok')
