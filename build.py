B='https://philharmoniedeparis.fr/fr/activite/'
def P(rows):
    o=''
    for r in rows:
        if r=='E': o+='<li class="e">Entracte</li>'
        else: o+=f'<li><b>{r[0]}</b><span>{r[1]}</span></li>'
    return f'<ul class="p">{o}</ul>'
LVB='Beethoven'
C=[
('#a3392b','dimanche','17','janvier','16h','Les Pêcheurs de perles','Opéra de Bizet, en version de concert','Environ 2h30',
 P([('Georges Bizet','<i>Les Pêcheurs de perles</i>, opéra créé en 1863<br>Livret d’Eugène Cormon et Michel Carré')]),
 'Manon Lamaison (Leïla), Sahy Ratia (Nadir), Önay Köse (Zurga), Louis Morvan (Nourabad)<br>Vlaams Radiokoor, Orchestre national de Lille<br>Direction : Joshua Weilerstein',
 'Pour les voix, et pour un Bizet de 26 ans, bien avant <i>Carmen</i>. Deux amis, Nadir et Zurga, aiment la même prêtresse.',B+'29298'),
('#1f4f8a','lundi','1er','février','19h30','Beethoven, violoncelle et piano','Toutes les sonates et variations en une soirée','Environ 3h15, avec deux entractes',
 P([(LVB,'Sonate n° 1 en <i>fa</i> majeur, op. 5 n° 1'),(LVB,'Douze variations sur « See the conquering hero comes » (Haendel)'),(LVB,'Sonate n° 2 en <i>sol</i> mineur, op. 5 n° 2'),'E',(LVB,'Douze variations sur « Ein Mädchen oder Weibchen » (Mozart)'),(LVB,'Sonate n° 3 en <i>la</i> majeur, op. 69'),(LVB,'Sept variations sur « Bei Männern, welche Liebe fühlen » (Mozart)'),'E',(LVB,'Sonate n° 4 en <i>do</i> majeur, op. 102 n° 1'),(LVB,'Sonate n° 5 en <i>ré</i> majeur, op. 102 n° 2')]),
 'Gautier Capuçon, violoncelle<br>Frank Braley, piano',
 'Pour l’intimité du duo : ils jouent ensemble depuis près de trente ans, et le programme traverse toute la vie de Beethoven. C’est la soirée la plus longue.',B+'29296'),
('#b0660f','samedi','20','février','15h','Symphonie du Nouveau Monde','Un après-midi américain','Environ 1h20',
 P([('Florence Price','<i>Suite of Dances</i>'),('Florence Price','<i>Night</i> et <i>An April Day</i> (arr. Benoît Coutris)'),('George Gershwin','« Summertime », extrait de <i>Porgy and Bess</i>'),('Augusta Read Thomas','<i>Of Paradise and Light</i>'),('George Gershwin','« My man’s gone now », extrait de <i>Porgy and Bess</i>'),('Anonyme','<i>Wade in the Water</i>'),('Antonín Dvořák','Symphonie n° 9 en <i>mi</i> mineur, « Du Nouveau Monde »')]),
 'Mariamielle Lamagat, soprano<br>Orchestre Pasdeloup<br>Direction : Johanna Malangré',
 'Pour la grande symphonie de Dvořák, et pour découvrir Florence Price à côté de Gershwin. Le plus court, en plein après-midi.',B+'29236'),
('#1f6b4a','mardi','27','avril','20h','Peer Gynt et compagnie','Une soirée nordique','Environ 1h40, avec un entracte',
 P([('Carl Nielsen','Ouverture de <i>Maskarade</i>'),('Jean Sibelius','Concerto pour violon en <i>ré</i> mineur, op. 47'),'E',('Edvard Grieg','<i>Peer Gynt</i>, suite n° 1, op. 46'),('Jean Sibelius','Symphonie n° 7 en <i>do</i> majeur, op. 105')]),
 'Inmo Yang, violon<br>Orchestre national d’Île-de-France<br>Direction : Emilia Hoving',
 'Pour le concerto de Sibelius, et le contraste entre la fraîcheur de Grieg et la densité de la <i>Septième</i>, la dernière symphonie de Sibelius.',B+'29443'),
('#6a3580','vendredi','14','mai','20h','Tableaux d’une exposition','Une soirée russe','Environ 1h40, avec un entracte',
 P([('Nikolaï Rimski-Korsakov','Ouverture du <i>Coq d’or</i>'),('Sergueï Prokofiev','Concerto pour piano n° 2 en <i>sol</i> mineur, op. 16'),'E',('Modeste Moussorgski','<i>Tableaux d’une exposition</i>')]),
 'Arsenii Moon, piano<br>Orchestre national d’Île-de-France<br>Direction : Jamie Phillips',
 'Pour les couleurs de l’orchestre, et pour un jeune pianiste, vainqueur du concours Busoni en 2023, dans un concerto redoutable.',B+'29445'),
]
def card(n,c):
    k,j,d,m,h,t,s,du,p,a,w,u=c
    return f'''<article id="c{n}" style="--k:{k}"><div class="d"><small>{j}</small><strong>{d}</strong><small>{m} 2027<br>{h}</small></div>
<div class="t"><p class="n">Concert n° {n}</p><h2>{t}</h2><p class="s">{s}</p><h3>Au programme</h3>{p}<h3>Avec</h3><p>{a}</p><p class="w">{w}</p><p class="m">{du}</p><p><a href="{u}">Voir la page de la Philharmonie</a></p></div></article>'''
def soir(l,d,prog,du,u): return f'<section><h4><span>{l}</span>{d}</h4>{P(prog)}<p class="m">{du}</p><p><a href="{u}">Voir la page de la Philharmonie</a></p></section>'
arg=f'''<article id="c6" class="a" style="--k:#8a6a12"><div class="d"><small>lundi, mardi<br>ou mercredi</small><strong>3, 4, 5</strong><small>mai 2027<br>20h</small></div>
<div class="t"><p class="n">Concert n° 6, la nouvelle proposition</p><h2>Martha Argerich et Maxim Vengerov</h2><p class="s">Les dix sonates pour violon et piano de Beethoven, en trois soirées. Il suffit d’en choisir une.</p>
<h3>Avec</h3><p>Martha Argerich, piano<br>Maxim Vengerov, violon</p>
{soir('Soir A','lundi 3 mai',[(LVB,'Sonate n° 1 en <i>ré</i> majeur, op. 12 n° 1'),(LVB,'Sonate n° 3 en <i>mi</i> bémol majeur, op. 12 n° 3'),'E',(LVB,'Sonate n° 9 en <i>la</i> majeur, op. 47, « À Kreutzer »')],'Environ 2h',B+'29302')}
{soir('Soir B','mardi 4 mai',[(LVB,'Sonate n° 4 en <i>la</i> mineur, op. 23'),(LVB,'Sonate n° 5 en <i>fa</i> majeur, op. 24, « Le Printemps »'),'E',(LVB,'Sonate n° 6 en <i>la</i> majeur, op. 30 n° 1'),(LVB,'Sonate n° 8 en <i>sol</i> majeur, op. 30 n° 3')],'Environ 2h',B+'29823')}
{soir('Soir C','mercredi 5 mai',[(LVB,'Sonate n° 2 en <i>la</i> majeur, op. 12 n° 2'),(LVB,'Sonate n° 7 en <i>do</i> mineur, op. 30 n° 2'),'E',(LVB,'Sonate n° 10 en <i>sol</i> majeur, op. 96')],'Environ 1h50',B+'29824')}
<p class="w">Pour entendre Martha Argerich toute une soirée, en duo. Le soir A pour la « Kreutzer », le soir B pour « Le Printemps », le soir C pour la <i>Septième</i>, dramatique, et la <i>Dixième</i>, la toute dernière.</p></div></article>'''
nav=''.join(f'<li><a href="#c{i}"><b>{c[2]} {c[3]}</b>, {c[4]}<span>{c[5]}</span></a></li>' for i,c in enumerate(C,1))+'<li><a href="#c6"><b>3, 4 ou 5 mai</b>, 20h<span>Martha Argerich et Maxim Vengerov</span></a></li>'
css='''*{box-sizing:border-box;margin:0}html{scroll-behavior:smooth}body{background:#fff;color:#14213d;font:400 1.2rem/1.55 Jost,Verdana,sans-serif;font-variant-numeric:lining-nums}
main,header,footer{max-width:880px;margin:auto;padding:0 20px}header{text-align:center;padding-top:48px}
h1,h2{font-family:"Cormorant Garamond",Georgia,serif}h1{font-size:clamp(2.6rem,8vw,4rem);line-height:1.02;font-weight:500;font-style:italic;margin-bottom:20px;text-wrap:balance}
header p{max-width:36em;margin:0 auto}nav{margin:36px 0 44px}nav ol{padding:0;list-style:none;border-top:1px solid #ccd0da}nav li{border-bottom:1px solid #ccd0da}
nav a{display:block;padding:13px 6px;color:inherit;text-decoration:none}nav a:hover{background:#f3f4f8}nav span{display:block}
article{border:1px solid var(--k);border-radius:10px;margin-bottom:32px;display:flex;overflow:hidden;scroll-margin-top:16px}
.d{flex:0 0 168px;background:var(--k);color:#fff;text-align:center;padding:28px 10px}.d small{display:block;font-size:1.1rem;line-height:1.4}.d strong{display:block;font-size:2.9rem;line-height:1.2;font-weight:500}.a .d strong{font-size:2.3rem}
.t{flex:1;min-width:0;padding:24px 28px 26px}.n{color:var(--k);font-weight:600}h2{font-size:2.2rem;line-height:1.1;font-weight:700;margin:2px 0 6px}.s{font-size:1.25rem}
h3{font-size:1.2rem;font-weight:600;color:var(--k);margin:20px 0 4px}h4{font-size:1.3rem;font-weight:600;margin-bottom:4px}h4 span{background:var(--k);color:#fff;border-radius:5px;padding:1px 10px;margin-right:10px}
section{border-top:1px solid #ccd0da;margin-top:20px;padding-top:18px}
.p{list-style:none;padding:0}.p li{padding:6px 0;display:grid;grid-template-columns:10.5em 1fr;gap:0 14px}.p b{font-weight:600}.p .e{display:block;font-style:italic;color:#50586c}
section .p b,#c2 .p b{display:none}section .p li,#c2 .p li{display:block}
.w{margin:20px 0 12px}.m{font-weight:600}a{color:#1f4f8a;text-underline-offset:3px}a:focus-visible{outline:3px solid #1f4f8a;outline-offset:2px}
footer{text-align:center;padding-top:12px;padding-bottom:56px}footer .g{font:italic 500 2.1rem/1.2 "Cormorant Garamond",Georgia,serif;color:#a3392b;margin:22px 0}
@media(max-width:640px){article{display:block}.d{padding:14px}.d strong{font-size:2.3rem}.t{padding:20px 18px}.p li{display:block}.p b,.p span{display:block}}
@media print{article,section{break-inside:avoid}nav{display:none}body{font-size:11pt}.d{-webkit-print-color-adjust:exact;print-color-adjust:exact}}'''
open('index.html','w').write(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Un concert à la Philharmonie, 2027</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,700;1,500&family=Jost:wght@400;500;600&display=swap"><style>{css}</style></head><body>
<header><h1>Bonne Maman, quel concert te ferait plaisir ?</h1><p>Voici les cinq concerts de ton bon de Noël, avec leur programme complet, et une sixième idée : Martha Argerich. Tous ont lieu à la Philharmonie de Paris, en 2027.</p></header>
<main><nav aria-label="Les six concerts"><ol>{nav}</ol></nav>{''.join(card(i,c) for i,c in enumerate(C,1))}{arg}</main>
<footer><p><b>Pour choisir, dis simplement à Matthieu le numéro du concert.</b><br>Si tu hésites, donne-lui ton premier et ton deuxième choix : certains concerts se remplissent vite.</p><p class="g">On t’embrasse, tes petits-enfants</p><p>Philharmonie de Paris, Grande salle Pierre Boulez<br>221 avenue Jean-Jaurès, Paris 19e, métro Porte de Pantin (ligne 5)</p></footer></body></html>''')
