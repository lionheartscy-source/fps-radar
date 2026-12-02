# -*- coding: utf-8 -*-
import re, os, json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREV=ROOT+'/reports/2026-12/FPS레이더_2026-12-02.html'
OUT=ROOT+'/reports/2026-12/FPS레이더_2026-12-03.html'
s=open(PREV,encoding='utf-8').read()
head=s[:s.find('<body')]
tail=s[s.find('</main>'):]
head=head.replace('2026-12-02','2026-12-03')
def blocks(p):
    t=open(os.path.expanduser(p),encoding='utf-8').read()
    out={}
    for m in re.finditer(r'===(.+?)===\n(.*?)(?=\n===|\Z)',t,re.S):
        out[m.group(1)]=m.group(2).strip()
    return out
B={}
for i in range(1,4): B.update(blocks(f'~/w/b{i}.txt'))
T='target="_blank" rel="noopener"'
def a(u,t): return f'<a href="{u}" {T}>{t}</a>'
SVG={'pc':'<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><rect x="1.5" y="2.5" width="13" height="9" rx="1.5"/><path d="M5.5 14h5M8 11.5V14"/></svg>',
 'mail':'<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><rect x="1.5" y="3.3" width="13" height="9.4" rx="1.4"/><path d="m2.3 4.7 5.7 3.9 5.7-3.9"/></svg>'}
def lk(u,k,l): return f'<a href="{u}" {T}>{SVG[k]}<span>{l}</span></a>'
ST='https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/'
IMG={'SA':'../../assets/thumbs/sudden-attack.jpg',
'OW':ST+'2357570/26446ff05a359d4942e277f82fd347e89b275be3/header.jpg?t=1786471282',
'WD':ST+'1867240/24c0b6c0621560e922fbed18545921e7eaa9036e/capsule_616x353.jpg?t=1794488577',
'BF6':ST+'2807960/c12d12ce3c7d217398d3fcad77427bfc9d57c570/header.jpg?t=1789484400',
'CS2':ST+'730/162664aa5da85f418105350c5d67ca565f6c3713/header.jpg?t=1784564069',
'TF':ST+'2073850/61f55ef49a74c76bf9fda9ec35bc3101eeee2b3e/header.jpg?t=1787220389',
'DK':ST+'3810510/ecd586ce4f242e46d4febaf9209c3d09d5f9d4c8/capsule_616x353.jpg?t=1794855109',
'G8':ST+'4783980/00b44a553fb18b11352263ba42481d917d8d3910/capsule_616x353.jpg?t=1795723209',
'HG':ST+'1752080/capsule_616x353.jpg?t=1795644705',
'DE':ST+'4714830/4a97eb208fd69d19ef11766a1be85b054284f271/capsule_616x353.jpg?t=1795966233',
'BFW':ST+'4653750/01164ac838c4305df20612eb3eddf57dd85cb893/capsule_616x353.jpg?t=1795816227',
'CL':ST+'4768180/411a12bf6a84488dfa98243ac44afd670beb3166/capsule_616x353.jpg?t=1793200387',
'PUBG':ST+'578080/841ea38bc58cabb70aef65365cf50bc2d79329d9/header.jpg?t=1786493086',
'GE':ST+'3734220/d7bbf1a79027e0d819187cf7e17f785375887d1d/capsule_616x353.jpg?t=1795618362'}
NAME={'SA':('SA','서든어택'),'OW':('OW','OVERWATCH 2'),'WD':('WD','WARDOGS'),'BF6':('BF6','BATTLEFIELD 6'),'CS2':('CS2','COUNTER-STRIKE 2'),'TF':('TF','THE FINALS'),'DK':('DK','DERELIKT'),'G8':('G8','GUNBOAT-8'),'HG':('HG','HUNGER'),'DE':('DE','DESERT ECHO'),'BFW':('TBF','THE BRAVE FEW'),'CL':('CL','CRONOS: LAZARUS'),'GE':('GE','GUNS OF ESCHATON'),'CF':('CF','CROSSFIRE'),'PUBG':('PUBG','PUBG: BATTLEGROUNDS'),'IG':('IGDB','IGDB 슈터 예정')}
def thumb(k,cls='thumb'):
    m,n=NAME[k]
    if k in IMG: return f'<span class="{cls}" data-mono="{m}" data-name="{n}"><img src="{IMG[k]}" alt=""></span>'
    return f'<span class="{cls} noimg" data-mono="{m}" data-name="{n}"></span>'
LB='<span class="lb"></span>'
def store(i): return f'https://store.steampowered.com/app/{i}/?l=koreana'
IMG.update({'TLS':ST+'3600590/ef7960c8ea8b5f34e65bcd034827bf321779220f/capsule_616x353.jpg?t=1796091430',
 'CC':ST+'4651830/74e648073c2d2db0cdbafc3a456b2849bb5d0aaf/capsule_616x353.jpg?t=1796114066',
 'G8':ST+'4783980/00b44a553fb18b11352263ba42481d917d8d3910/capsule_616x353.jpg?t=1796145006',
 'BFW':ST+'4653750/01164ac838c4305df20612eb3eddf57dd85cb893/capsule_616x353.jpg?t=1796052452',
 'HG':ST+'1752080/capsule_616x353.jpg?t=1796028801',
 'GE':ST+'3734220/d7bbf1a79027e0d819187cf7e17f785375887d1d/capsule_616x353.jpg?t=1796048823'})
NAME.update({'TLS':('TLS','THE LAST SQUAD'),'CC':('CC','CINDER CITY')})
