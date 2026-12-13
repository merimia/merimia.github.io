import re, sys
SRC, DST = sys.argv[1], sys.argv[2]
s = open(SRC, encoding='utf-8-sig').read()

a = s.index('<!-- 01 MOI -->')
b = s.index('<section id="contact">')

def slide(id_, n, label, title, text, btn, href, img, ar='16/9', extra=''):
    return f'''<!-- {n} {label.upper()} -->
<section class="lb" id="{id_}">
  <img src="{img}" alt="" loading="lazy"{extra}>
  <span class="num">{n}</span>
  <div class="cap rv">
    <span class="lab">{n} · {label}</span>
    <h2>{title}</h2>
    <p>{text}</p>
    <a class="btn" href="{href}">{btn} <i>→</i></a>
  </div>
</section>

'''

books = ''.join(f'<img src="img/livres/{f}.jpg" alt="{t}">' for f, t in
                [('48-laws', '48 Laws of Power'), ('atomic-habits', 'Atomic Habits'), ('the-secret', 'The Secret'),
                 ('neuro-habits', 'Neuro Habits'), ('mountain-is-you', 'The Mountain Is You')])

chapters = (
    slide('moi', '01', 'Moi', 'Curieuse,<br>ambitieuse.', 'Informatique, alternance, et la suite : ingénieure en cybersécurité.', 'Me découvrir', '#', 'img/galerie/route.jpg') +
    slide('projets', '02', 'Projets', 'Concevoir,<br>construire.', 'Quatre piliers, du design à la cybersécurité.', 'Voir les projets', 'ia-cyber.html', 'img/schema-plaques.svg') +
    slide('parcours', '03', 'Parcours', 'Études<br>&amp; travail.', 'BUT, alternance, stages, et une équipe devenue famille.', 'Voir mon parcours', '#', 'img/galerie/mcdo-equipe.jpg') +
    slide('dehors', '04', 'Dehors', 'La vie en dehors<br>de l’écran.', 'Sport, randonnée, ski, et beaucoup de lumière.', 'Voir la galerie', '#', 'img/clip4.jpg') +
    f'''<!-- 05 LIVRES -->
<section class="lb flat" id="livres">
  <div class="books5">{books}</div>
  <span class="num">05</span>
  <div class="cap rv">
    <span class="lab">05 · Bibliothèque</span>
    <h2>Ce que<br>je lis.</h2>
    <p>En ce moment : The Mountain Is You, de Brianna Wiest.</p>
    <a class="btn" href="#">Ouvrir la bibliothèque <i>→</i></a>
  </div>
</section>

'''
)
s = s[:a] + chapters + s[b:]

css = '''/* lookbook : grandes photos pleine largeur, texte court par-dessus, un bouton */
.lb{position:relative;height:min(84vh,56.25vw);min-height:440px;background:var(--panel);display:grid;place-items:center;overflow:hidden}
.lb>img{height:100%;width:auto;max-width:100%;display:block}
.lb::after{content:"";position:absolute;inset:auto 0 0 0;height:55%;background:linear-gradient(180deg,transparent,rgba(28,10,14,.52));pointer-events:none}
.lb.flat::after{display:none}
.lb .num{position:absolute;right:4vw;top:11vh;z-index:3;font:300 clamp(3rem,8vw,6.5rem)/1 'Libre Baskerville',serif;color:#fff;opacity:.35}
.lb .cap{position:absolute;left:5vw;bottom:7vh;z-index:3;max-width:min(520px,80vw);color:#fff}
.lb .cap .lab{display:block;font-size:.72rem;letter-spacing:.26em;text-transform:uppercase;opacity:.85;margin-bottom:10px;color:#fff}
.lb .cap h2{font-size:clamp(1.9rem,3.8vw,3rem);line-height:1.1;color:#fff;margin-bottom:12px}
.lb .cap p{font-size:1rem;line-height:1.55;color:rgba(255,255,255,.88);max-width:34ch;margin-bottom:20px}
.lb .btn{background:var(--soft);color:var(--t);border-color:var(--soft);display:inline-flex;gap:10px;align-items:center}
.lb .btn i{font-style:normal;transition:transform .4s}.lb .btn:hover i{transform:translateX(5px)}
.lb.flat{background:var(--soft)}
.lb.flat .num{color:var(--d)}
.lb.flat .cap,.lb.flat .cap h2,.lb.flat .cap .lab{color:var(--t)}
.lb.flat .cap p{color:var(--m)}
.lb.flat .btn{background:var(--d);color:var(--bt);border-color:var(--d)}
.books5{position:absolute;right:6vw;top:50%;transform:translateY(-52%);display:flex;gap:clamp(8px,1.6vw,22px);align-items:flex-end}
.books5 img{height:min(34vh,300px);width:auto;border-radius:2px 5px 5px 2px;box-shadow:3px 10px 22px rgba(0,0,0,.28)}
.books5 img:last-child{height:min(42vh,370px);outline:2px solid var(--d);outline-offset:4px}
@media(max-width:900px){.lb{height:auto;min-height:0;display:block}.lb>img{width:100%;height:auto}.lb .cap{position:relative;left:auto;bottom:auto;padding:22px 20px 34px;color:var(--t)}.lb .cap h2,.lb .cap .lab{color:var(--t)}.lb .cap p{color:var(--m)}.lb::after,.lb .num{display:none}.lb .btn{background:var(--d);color:var(--bt);border-color:var(--d)}.books5{position:static;transform:none;padding:24px 20px 0;flex-wrap:wrap}.books5 img,.books5 img:last-child{height:130px}}
'''
mark = '/* fonds unis (plus de dégradés flous) */'
s = s.replace(mark, css + mark, 1)
s = s.replace('<title>Ayat Merimi — Portfolio</title>', '<title>Ayat Merimi — Portfolio (lookbook)</title>', 1)
# la navigation haute et l'index pointent déjà vers #moi, #projets, #parcours, #dehors, #livres
open(DST, 'w', encoding='utf-8').write(s)
print('ok', len(s))
