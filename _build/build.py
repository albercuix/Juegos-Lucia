import re, shutil, os, json, hashlib, sys
SRC='/mnt/project-files'; OUT='app'
GAMES=[ # slug, title, subtitle, color
 ('aprender-a-leer','Aprendo a leer','Letras, sílabas y palabras','#F5B700'),
 ('sumas','La rana Tula','Sumas y restas','#3FAE4A'),
 ('tren','El tren de Lucía','Viaja y resuelve','#E8453C'),
 ('avion-lucia','El avión de Lucía','Pilota con pasajeros y aterriza','#FF5D8F'),
 ('gatitos','Mis gatitos','Cuida a Misi','#F28C28'),
 ('entretenimiento','La isla de los juegos','Burbujas, fruta y monstruos','#2FA7D8'),
 ('aviones','Capitán Emiliano','Simulador de vuelo','#3B5BDB'),
 ('colorear','Colorea por números','Pinta dibujos con números','#12A79D'),
]
extra=json.load(open('extra-games.json')) if os.path.exists('extra-games.json') else []
GAMES+= [tuple(g) for g in extra]
shutil.copytree('fonts',OUT+'/fonts',dirs_exist_ok=True)
open(OUT+'/fonts/fonts.css','w').write(open('fonts-local.css').read().replace('FONTDIR',''))
files=['./','index.html','jugar.html','manifest.webmanifest','fonts/fonts.css']+['fonts/'+f for f in sorted(os.listdir('fonts'))]+['icons/'+f for f in sorted(os.listdir(OUT+'/icons'))]
for slug,*_ in GAMES:
    h=open(f'{SRC}/{slug}/index.html',encoding='utf-8').read()
    h=re.sub(r'<link[^>]*fonts\.(googleapis|gstatic)\.com[^>]*>\s*','',h)
    h=h.replace('</head>','<link rel="stylesheet" href="../../fonts/fonts.css">\n</head>',1)
    assert 'fonts.googleapis' not in h, slug
    os.makedirs(f'{OUT}/juegos/{slug}',exist_ok=True)
    open(f'{OUT}/juegos/{slug}/index.html','w',encoding='utf-8').write(h)
    files+= [f'juegos/{slug}/index.html', f'img/{slug}.jpg']
open(OUT+'/games.js','w').write('const GAMES='+json.dumps([dict(slug=s,title=t,sub=u,color=c) for s,t,u,c in GAMES],ensure_ascii=False)+';')
files.append('games.js')
for f in ['index.html','jugar.html','manifest.webmanifest']:
    shutil.copy('src/'+f, OUT+'/'+f)
# version from content hash
hsh=hashlib.sha1()
for f in files:
    if f!='./': hsh.update(open(OUT+'/'+f,'rb').read())
ver=hsh.hexdigest()[:10]
sw=open('src/sw.js').read().replace('__VERSION__',ver).replace('__FILES__',json.dumps(files))
open(OUT+'/sw.js','w').write(sw)
open(OUT+'/.nojekyll','w').write('')
print('version',ver,len(files),'files')
