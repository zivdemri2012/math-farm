# builds v8: the site (index.html + packs/ + lang/) and one self-contained file
import base64,json,os,re,sys
S='/tmp/claude-0/s/158498998712/scratchpad/';r=lambda f:open(S+f,encoding='utf8').read();b64=lambda f:base64.b64encode(open(S+f,'rb').read()).decode()
SITE='/home/user/kishur/v8/';ONE='/home/user/havat-hamatematika-v8.html';VER=8
RG={'hebrew':'U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F','latin':'U+0000-00FF,U+2000-206F,U+2212,U+2215','arabic':'U+0600-06FF,U+0750-077F,U+200C-200E,U+2010-2011,U+FB50-FDFF,U+FE70-FE74,U+FE76-FEFC','cyrillic':'U+0301,U+0400-045F,U+0490-0491,U+2116'}
face=lambda fam,pk,s,w:f'@font-face{{font-family:"{fam}";font-weight:{w};src:url(data:font/woff2;base64,{b64(f"fonts/{pk}/package/files/{pk}-{s}-{w}-normal.woff2")}) format("woff2");unicode-range:{RG[s]}}}\n'
fonts=''.join(face(*a) for s in('hebrew','latin') for a in(('Rubik','rubik',s,400),('Rubik','rubik',s,700),('Suez One','suez-one',s,400)))
lfonts={'en':'','ar':face('Rubik','rubik','arabic',400)+face('Rubik','rubik','arabic',700)+face('Lalezar','lalezar','arabic',400),'ru':face('Rubik','rubik','cyrillic',400)+face('Rubik','rubik','cyrillic',700)+face('Yeseva One','yeseva-one','cyrillic',400)}
art={k:r(f'icons/noto-{v}.svg') for k,v in dict(carrot='carrot',bone='bone',yarn='yarn',apple='red-apple',clover='four-leaf-clover',ros='rosette',note='musical-note',heart='red-heart',f_horse='horse-face',f_dog='dog-face',f_cat='cat-face',f_cow='cow-face',f_sheep='ewe').items()}
J=lambda p:'data:image/jpeg;base64,'+b64(p);C=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def pack(a):
    if a!='horse': return json.load(open(S+f'pk/{a}.json'))
    return dict(h=[J(f'ph/out/{i}.jpg') for i in range(7)],race=J('ph/out/race.jpg'),bg=J('ph/out/bg.jpg'),strip=J('ph/out/strip.jpg'),snd='data:audio/mpeg;base64,'+b64('neigh/h2.mp3'),D={k:v for k,v in json.load(open(S+'dress.json')).items() if k!='tt'})
AN=['horse','dog','cat','cow','sheep'];packs={a:C(pack(a)) for a in AN}
langs={l:C({**json.loads(r(f'src8/lang/{l}.json')),'css':lfonts[l]}) for l in('en','ar','ru') if os.path.exists(S+f'src8/lang/{l}.json')}
js='\n'.join(r(f'src8/{f}.js') for f in('i18n','gen','units','anchors','animals','dress','app'))
assert '</script' not in js
gate={a:J(f'gate/{a}.jpg') for a in AN} if os.path.exists(S+'gate/horse.jpg') else {a:'' for a in AN}
OG='''<meta property="og:title" content="חוות המתמטיקה"><meta property="og:description" content="תרגול מתמטיקה לכיתה ז' עם סוסים, כלבים, חתולים, פרות וכבשים"><meta property="og:type" content="website"><meta property="og:url" content="https://zivdemri2012.github.io/math-farm/"><meta property="og:image" content="https://zivdemri2012.github.io/math-farm/cover.jpg"><meta name="twitter:card" content="summary_large_image">'''
def page(inl):
    pk=''.join(f'<script type="application/json" id="pk-{a}">{p}</script>\n' for a,p in packs.items())+''.join(f'<script type="application/json" id="lg-{l}">{p}</script>\n' for l,p in langs.items()) if inl else ''
    h=r('src8/shell.html')
    if not inl: h=re.sub(r'<meta name="claude:search"[^>]*>\n','',h)
    for k,v in dict(OG='' if inl else OG,FONTS=fonts,CSS=r('src8/style.css'),GATEBG=J('gate/bg.jpg') if os.path.exists(S+'gate/bg.jpg') else '',PRINT="1",GATE=C(gate),ART=C(art),CRED=C(json.loads(r('cred8.json'))),JS=js,PACKS=pk).items():
        assert h.count(f'__{k}__')==1,(k,h.count(f'__{k}__'));h=h.replace(f'__{k}__',v)
    return h
os.makedirs(SITE+'packs',exist_ok=True);os.makedirs(SITE+'lang',exist_ok=True)
w=lambda p,s:(open(p,'w',encoding='utf8').write(s),print(p.replace('/home/user/',''),len(s.encode())//1024,'KB'))
w(SITE+'index.html',page(0));w(ONE,page(1))
for a,p in packs.items(): w(SITE+f'packs/{a}.js',f'PACK("{a}",{p})')
for l,p in langs.items(): w(SITE+f'lang/{l}.js',f'LANG("{l}",{p})')
