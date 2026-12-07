# -*- coding: utf-8 -*-
# 2026-12-07 실행: 12-05·12-06 소급판 + 12-07 오늘 판을 만든다.
import re, os, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=ROOT+'/w'
PREV=ROOT+'/reports/2026-12/FPS레이더_2026-12-04.html'
P=open(PREV,encoding='utf-8').read()
HEAD0=P[:P.find('<body')]
TAIL=P[P.find('</main>'):]
MAST0=P[P.find('<body'):P.find('<div class="wrap">')+len('<div class="wrap">')]+'\n'

def blocks(d):
    out={}
    for i in range(1,6):
        fn=f'{W}/b{d}_{i}.txt'
        t=open(fn,encoding='utf-8').read()
        for m in re.finditer(r'===(.+?)===\n(.*?)(?=\n===|\Z)',t,re.S):
            out[m.group(1).strip()]=m.group(2).strip()
    return out

T='target="_blank" rel="noopener"'
def a(u,t): return f'<a href="{u}" {T}>{t}</a>'
SVG={'pc':'<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><rect x="1.5" y="2.5" width="13" height="9" rx="1.5"/><path d="M5.5 14h5M8 11.5V14"/></svg>',
 'mail':'<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><rect x="1.5" y="3.3" width="13" height="9.4" rx="1.4"/><path d="m2.3 4.7 5.7 3.9 5.7-3.9"/></svg>'}
def lk(u,k,l): return f'<a href="{u}" {T}>{SVG[k]}<span>{l}</span></a>'
ST='https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/'
IMG={'SA':'../../assets/thumbs/sudden-attack.jpg','VAL':'../../assets/thumbs/valorant.jpg',
'OW':'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/2357570/26446ff05a359d4942e277f82fd347e89b275be3/header.jpg?t=1786471282',
'WD':ST+'1867240/24c0b6c0621560e922fbed18545921e7eaa9036e/capsule_616x353.jpg?t=1794488577',
'BF6':ST+'2807960/7e2c49a006723ab7d859c6e332aed94b7b85a55e/capsule_616x353_alt_assets_27_koreana.jpg?t=1794834044',
'CS2':'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/730/162664aa5da85f418105350c5d67ca565f6c3713/header.jpg?t=1784564069',
'DK':ST+'3810510/ecd586ce4f242e46d4febaf9209c3d09d5f9d4c8/capsule_616x353.jpg?t=1794855109',
'G8':ST+'4783980/00b44a553fb18b11352263ba42481d917d8d3910/capsule_616x353.jpg?t=1796145006',
'HG':ST+'1752080/capsule_616x353.jpg?t=1796336786',
'BFW':ST+'4653750/01164ac838c4305df20612eb3eddf57dd85cb893/capsule_616x353.jpg?t=1796052452',
'TLS':ST+'3600590/ef7960c8ea8b5f34e65bcd034827bf321779220f/capsule_616x353.jpg?t=1796174579',
'CL':ST+'4768180/411a12bf6a84488dfa98243ac44afd670beb3166/capsule_616x353.jpg?t=1796319064',
'GE':ST+'3734220/d7bbf1a79027e0d819187cf7e17f785375887d1d/capsule_616x353.jpg?t=1796388680',
'CC':ST+'4651830/74e648073c2d2db0cdbafc3a456b2849bb5d0aaf/capsule_616x353.jpg?t=1796114066'}
NAME={'SA':('SA','서든어택'),'VAL':('VAL','VALORANT'),'OW':('OW','OVERWATCH 2'),'WD':('WD','WARDOGS'),'BF6':('BF6','BATTLEFIELD 6'),'CS2':('CS2','COUNTER-STRIKE 2'),
'DK':('DK','DERELIKT'),'G8':('G8','GUNBOAT-8'),'HG':('HG','HUNGER'),'BFW':('TBF','THE BRAVE FEW'),'TLS':('TLS','THE LAST SQUAD'),'CL':('CL','CRONOS: LAZARUS'),
'GE':('GE','GUNS OF ESCHATON'),'CC':('CC','CINDER CITY'),'AGF':('AGF','AGF 2026'),'WK':('WEEK','이번 주 슈터 일정')}
def thumb(k,cls='thumb'):
    m,n=NAME[k]
    if k in IMG: return f'<span class="{cls}" data-mono="{m}" data-name="{n}"><img src="{IMG[k]}" alt=""></span>'
    return f'<span class="{cls} noimg" data-mono="{m}" data-name="{n}"></span>'
LB='<span class="lb"></span>'
def store(i): return f'https://store.steampowered.com/app/{i}/?l=koreana'
U={}
for line in open(W+'/common.md',encoding='utf-8'):
    m=re.match(r'^([A-Z0-9_]+) = (\S+)\s+\((.+)\)',line)
    if m: U[m.group(1)]=(m.group(2),m.group(3))
def au(k,label=None): u,l=U[k]; return a(u,label or l)
API='https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid=1867240'

def li(s,txt,win,today=False):
    cls={'on':'진행','start':'시작','end':'종료'}[s]
    return f'<li class="{"today" if today else ""}"><span class="s {s}">{cls}</span><span class="t">{txt}<span class="win">{win}</span></span></li>'
def timeline(groups,mmdd):
    total=sum(len(g[3]) for g in groups)
    out=[f'<div class="sec" id="today"><span class="idx">01</span><h2>오늘의 일정</h2><span class="rule"></span></div>\n<div class="timeline">\n<h3>움직이는 일정 {total}건</h3>\n<p class="hint">날짜 머리를 누르면 그 날 일정을 접거나 펼칠 수 있습니다. 붉은 묶음이 오늘({mmdd})입니다.</p>']
    for d,today,op,items in groups:
        dt='<span class="dg-t">오늘</span>' if today else ''
        out.append(f'<details class="dgroup{" today" if today else ""}"{" open" if op else ""}>\n<summary><span class="dg-d">{d}</span>{dt}<span class="dg-n">{len(items)}건</span></summary>\n<ol class="tl">'+''.join(li(s,t,w,today) for s,t,w in items)+'</ol>\n</details>')
    out.append('</div>\n')
    return '\n'.join(out),total

def build(cfg):
    B=blocks(cfg['d'])
    head=HEAD0.replace('2026-12-04',cfg['date'])
    mast=MAST0.replace('2026년 12월 4일 (금)',cfg['kdate']).replace('커버기간: 12/3(목) 07시대 – 12/4(금) 07시대',cfg['cover']).replace('스팀·웹 07시대까지 수집',cfg['collect'])
    lead=f'<p class="lead">{B["lead"]}</p>\n'
    notice=f'<div class="notice"><span class="k">{cfg["notice"][0]}</span><span>'+LB.join(cfg['notice'][1:])+'</span></div>\n'
    kp='<div class="kpis" id="summary">'
    for cls,lbl,big,sub in cfg['kpis']:
        kp+=f'<div class="kpi{" "+cls if cls else ""}"><div class="lbl">{lbl}</div><div class="big">{big}</div><div class="sub">{sub}</div></div>'
    kp+='</div>\n'
    tl,total=timeline(cfg['groups'],cfg['mmdd'])
    def hero(url,k,rank,flag,gm,h3,n):
        m,nn=NAME[k]
        img=f'<img src="{IMG[k]}" alt="">' if k in IMG else ''
        return f'<a class="hero" href="{url}" {T}>\n<div class="shot{"" if k in IMG else " noimg"}" data-mono="{m}" data-name="{nn}">{img}<span class="rank">{rank}</span><span class="flag n">{flag}</span><div class="over"><div class="gm">{gm}</div><h3>{h3}</h3></div></div>\n<div class="under">{B[n]}</div>\n</a>'
    heroes=('<div class="sec" id="headline"><span class="idx">02</span><h2>오늘의 헤드라인</h2><span class="rule"></span></div>\n<section class="heroes">\n'
      +'\n'.join(hero(*h,f'02-{i+1}') for i,h in enumerate(cfg['heroes']))+'\n</section>\n')
    def row(k,gname,sub,n,date,dsub,typ):
        return (f'<tr>\n<td><div class="g-cell">{thumb(k)}<span class="g-name">{gname}<em>{sub}</em></span></div></td>\n'
         f'<td class="ev2"><button class="e2" type="button" aria-expanded="false"><span class="d1">{B[n+"-d1"]}</span></button><span class="d2">{B[n+"-d2"]}</span></td>\n'
         f'<td>{date}<span class="dsub">{dsub}</span></td>\n<td><span class="typ">{typ}</span></td>\n<td>{B[n+"-반응"]}</td>\n</tr>')
    TH='<thead><tr><th>게임</th><th>이벤트 / 업데이트</th><th>날짜</th><th>유형</th><th>커뮤니티 반응 · 관전 포인트</th></tr></thead>'
    kr=('<div class="sec" id="kr"><span class="idx">03</span><h2>국내 포커스</h2><span class="rule"></span></div>\n'
     '<p class="sub-lead">국내 서비스·국내 배경 IP·국내 커뮤니티(<b>인벤·루리웹·아카라이브</b>) 반응 중심.</p>\n'
     '<div class="evkey"><b>근거 표기</b><span><span class="ev kr">KR·기사</span><span class="d">국내 매체</span></span><span><span class="ev gl">글로벌·기사</span><span class="d">해외 매체</span></span><span><span class="ev cm">커뮤니티</span><span class="d">원문 직접 확인</span></span><span><span class="ev of">공식</span><span class="d">공식 공지</span></span><span><span class="ev mt">지표</span><span class="d">수치</span></span><span><span class="ev na">국내 반응 미확인</span><span class="d">국내 소스 미확인</span></span></div>\n'
     '<div class="tablewrap"><table>\n'+TH+'\n<tbody>\n'+'\n'.join(row(*r) for r in cfg['kr'])+'\n</tbody>\n</table></div>\n')
    def ek(cls,lab,link,d): return f'<span><span class="ev {cls}">{lab}</span>{link}<span class="d">{d}</span></span>'
    gl=('<div class="sec" id="gl"><span class="idx">04</span><h2>글로벌 포커스</h2><span class="rule"></span></div>\n'
     '<p class="sub-lead">근거는 <b>스팀 커뮤니티 토론·리뷰 원문</b>과 <b>SiegeGG·Dot Esports·Liquipedia</b> 등 전문지, 그리고 공식 패치노트입니다.</p>\n'
     '<div class="evkey">\n<b>오늘 연 해외 커뮤니티</b>\n'+'\n'.join(ek(*e) for e in cfg['evkey'])+'\n</div>\n'
     '<div class="tablewrap"><table>\n'+TH+'\n<tbody>\n'+'\n'.join(row(*r) for r in cfg['gl'])+'\n</tbody>\n</table></div>\n')
    def lrow(k,name,sub,tag,tagc,dt,dtem,mk,sig,links,grp=False):
        g=' class="grp"' if grp else ''
        return (f'<tr{g}>\n<td class="g"><div class="g-cell">{thumb(k)}<span class="g-name">{name}<em>{sub}</em></span></div></td>\n'
          f'<td><span class="tag {tagc}">{tag}</span></td>\n<td class="dt">{dt}<em>{dtem}</em></td>\n<td class="mk">{mk}</td>\n<td class="sig">{sig}</td>\n<td class="lk">{links}</td>\n</tr>')
    launch=('<div class="sec" id="launch"><span class="idx">05</span><h2>신작 출시·발표</h2><span class="rule"></span></div>\n'
     f'<p class="sub-lead">{cfg["launch_lead"]}</p>\n'
     '<div class="tablewrap launch"><table>\n<colgroup><col class="c-g"><col class="c-s"><col class="c-d"><col class="c-m"><col class="c-sig"><col class="c-l"></colgroup>\n'
     '<thead><tr><th>게임</th><th>상태</th><th>날짜</th><th>개발 · 배급</th><th>관심 신호</th><th>링크</th></tr></thead>\n<tbody>\n'
     +'\n'.join(lrow(*r) for r in cfg['launch'])+'\n</tbody>\n</table></div>\n')
    def obs(k): return f'<div class="obs"><button class="e2" type="button" aria-expanded="false"><span class="k">관전 포인트</span></button><span class="d2">{re.sub(r"^<span class=\"k\">관전 포인트</span>\s*","",B[k])}</span></div>'
    def tcard(k,chips,gm,n,src):
        m,nm=NAME[k]
        ban=thumb(k,'tbanner')
        ch=''.join(f'<span class="tag {c}">{t}</span>' for t,c in chips)
        return f'<div class="tcard">\n{ban}\n<div class="tin">\n<div class="chips">{ch}</div>\n<div class="gm">{gm}</div>\n<h3>{B[n+"-h3"]}</h3><p>{B[n+"-p"]}</p>\n{obs(n+"-obs")}\n<div class="src">{src}</div>\n</div>\n</div>'
    trend=('<div class="sec" id="trend"><span class="idx">06</span><h2>신작 동향</h2><span class="rule"></span></div>\n<div class="trend-grid">\n'
     +'\n'.join(tcard(*c[:3],f'06-{i+1}',c[3]) for i,c in enumerate(cfg['trend']))+'\n</div>\n')
    def risk(cls,lvl,n):
        c=' '+cls if cls else ''
        les=B[n+"-교훈"]
        if not les.lstrip().startswith('<ol'): les=f'<ol>{les}</ol>'
        return (f'<article class="risk{c}"><div class="lvl">{lvl}</div><h3>{B[n+"-h3"]}</h3>'
         f'<div class="row"><span class="k">무엇이</span><span>{B[n+"-무엇이"]}</span></div><div class="row"><span class="k">맥락</span><span>{B[n+"-맥락"]}</span></div>'
         f'<div class="lesson"><span class="k">우리 운영 교훈</span>{les}</div></article>')
    riskh=('<div class="sec" id="risk"><span class="idx">07</span><h2>리스크 신호와 운영 교훈</h2><span class="rule"></span></div>\n'
     +risk('high',cfg['risks'][0],'07-1')+risk('',cfg['risks'][1],'07-2')+'\n')
    act=('<div class="sec" id="action"><span class="idx">08</span><h2>CM 액션 제안</h2><span class="rule"></span></div>\n'
     +''.join(f'<article class="act"><div class="num">{i}</div><div><h3>{B[f"08-{i}-h3"]}</h3><p>{B[f"08-{i}-p"]}</p></div></article>' for i in (1,2))+'\n')
    caveat='<div class="caveat">\n<span class="k">유의사항</span>\n'+''.join(f'<span class="crow"><b class="ck">{k}</b><span>{x}{LB}{y}</span></span>' for k,x,y in cfg['caveat'])+'\n</div>\n'
    srcs=cfg['sources']
    nsrc=sum(len(x[1]) for x in srcs)
    sources=(f'<!-- 09 출처 -->\n<details class="sources" id="sources" open>\n<summary>출처 링크 {nsrc}건</summary>\n<div class="body">\n<ul>\n'
     +'\n'.join(f'<li><b>{h}</b>'+' · '.join(x for x in L)+'</li>' for h,L in srcs)
     +f'\n</ul>\n<div class="colophon">\n<b>FPS 이벤트 동향 레이더</b> · 라이온하트 · 자동 생성 리포트 · {cfg["no"]}<br>\n모니터링: 루리웹 · 인벤 · 아카라이브 · 스팀 커뮤니티 · 해외 전문지 (국내+글로벌 병행)\n</div>\n</div>\n</details>\n</div>\n')
    html=head+mast+lead+notice+kp+tl+'\n'+heroes+kr+gl+launch+trend+riskh+act+caveat+sources+TAIL
    out=f'{ROOT}/reports/2026-12/FPS레이더_{cfg["date"]}.html'
    open(out,'w',encoding='utf-8').write(html)
    print(cfg['date'],len(html),'일정',total,'출처',nsrc)

# ---------- 공통 05 행 ----------
def L(key,label=None):
    u,l=U[key]; return lk(u,'mail' if not 'store.steam' in u else 'pc',label or ('스팀' if 'store.steam' in u else '정리 기사'))
SNOTE='12/7 12:40 무렵 값'
def launch_rows(late):
    # late=True면 오늘 판(전 판과 비교 가능), False면 소급판(증감 없이 사후 값만)
    if late:
        return [
 ('DK','DERELIKT','레트로 SF 호러 FPS','출시','t-new','11.14','해외 11.13','Visuwyg · Hyperstrange','평가 <b>432개</b> 중 <b>86%</b>(금 411개·85%) · 접속 <b>40명</b>(금 50명)',lk(store(3810510),'pc','스팀')),
 ('G8','GUNBOAT-8','해상 탄막 로그라이크','출시','t-new','11.27','앞서 해보기','Orange Acorn Games','평가 <b>44개</b> 중 <b>88%</b>(금 34개·91%) · 접속 <b>64명</b>(금 58명)',lk(store(4783980),'pc','스팀')),
 ('BFW','The Brave Few','2차대전 폭격기 협동 슈팅','출시','t-new','12.01','IGDB 11.30','Indub','평가 <b>354개</b> 중 <b>58%</b>(금 259개·50%) · 접속 <b>163명</b>(금 101명)',lk(store(4653750),'pc','스팀')),
 ('TLS','더 라스트 스쿼드','협동 좀비 탑다운 슈팅','출시','t-new','12.01','앞서 해보기','STOIC Ent.','평가 <b>21개</b> 중 <b>76%</b>(금 7개) · 접속 <b>21명</b>(금 5명)',lk(store(3600590),'pc','스팀')),
 ('HG','HUNGER','1인칭 약탈 슈팅','출시','t-new','12.03','19시 KST · 앞서 해보기','GOOD FUN CORP','평가 <b>2,562개</b> 중 <b>74%</b>(금 708개·76%) · 접속 <b>10,782명</b> · 토론 <b>583건</b>',lk(store(1752080),'pc','스팀')),
 ('CL','Cronos: Lazarus','생존 공포 확장 DLC','출시','t-new','12.04','IGDB 12.03','Bloober Team · PixelAnt','평가 <b>282개</b> 중 <b>83%</b>(금 63개·79%) · 한국어 지원',lk(store(4768180),'pc','스팀')),
 ('CC','신더시티','근미래 서울 오픈월드 3인칭 슈팅','테스트','t-warn','12.07','KST 마지막 세션 · 알파 종료','BIG FIRE GAMES · NC','평가 <b>0개</b> · 던전 <b>3종</b> · 루리웹 신설 상위 14개 밖',lk(store(4651830),'pc','스팀')+'<br>'+L('CC_ALPHA')),
 ('GE','Guns of Eschaton','웨스턴 소울라이크 FPS','예정','t-live','12.09','IGDB 12.08','Eschatology · 4Divinity','루리웹 신설 <b>2위</b>(금 2위) · IGDB와 <b>1일</b> 차이 · 평가 <b>0개</b>',lk(store(3734220),'pc','스팀')),
        ]
    return [
 ('DK','DERELIKT','레트로 SF 호러 FPS','출시','t-new','11.14','해외 11.13','Visuwyg · Hyperstrange',f'평가 <b>432개</b> 중 <b>86%</b>({SNOTE})',lk(store(3810510),'pc','스팀')),
 ('G8','GUNBOAT-8','해상 탄막 로그라이크','출시','t-new','11.27','앞서 해보기','Orange Acorn Games',f'평가 <b>44개</b> 중 <b>88%</b>({SNOTE})',lk(store(4783980),'pc','스팀')),
 ('BFW','The Brave Few','2차대전 폭격기 협동 슈팅','출시','t-new','12.01','IGDB 11.30','Indub',f'평가 <b>354개</b> 중 <b>58%</b>({SNOTE}) · 첫날 <b>82개</b> 중 <b>39%</b>',lk(store(4653750),'pc','스팀')),
 ('TLS','더 라스트 스쿼드','협동 좀비 탑다운 슈팅','출시','t-new','12.01','앞서 해보기','STOIC Ent.',f'평가 <b>21개</b> 중 <b>76%</b>({SNOTE}) · 한국어 지원',lk(store(3600590),'pc','스팀')),
 ('HG','HUNGER','1인칭 약탈 슈팅','출시','t-new','12.03','19시 KST · 앞서 해보기','GOOD FUN CORP',f'평가 <b>2,562개</b> 중 <b>74%</b>({SNOTE}) · 첫날 접속 <b>13,398명</b>(12/4 판)',lk(store(1752080),'pc','스팀')),
 ('CL','Cronos: Lazarus','생존 공포 확장 DLC','출시','t-new','12.04','IGDB 12.03','Bloober Team · PixelAnt',f'평가 <b>282개</b> 중 <b>83%</b>({SNOTE}) · IGDB와 <b>1일</b> 차이',lk(store(4768180),'pc','스팀')),
 ('CC','신더시티','근미래 서울 오픈월드 3인칭 슈팅','테스트','t-live','12.05','KST 첫 세션 10~16시 · PST 12.04','BIG FIRE GAMES · NC','던전 <b>3종</b> · 지역 <b>4배</b> · 평가 <b>0개</b>',lk(store(4651830),'pc','스팀')+'<br>'+L('CC_ALPHA')),
 ('GE','Guns of Eschaton','웨스턴 소울라이크 FPS','예정','t-live','12.09','IGDB 12.08','Eschatology · 4Divinity','루리웹 신설 <b>2위</b>(12/7 확인) · IGDB와 <b>1일</b> 차이',lk(store(3734220),'pc','스팀')),
    ]

NEXT=[
 ('12.08 화',False,False,[('start','<b>오버워치 시즌 6</b> 허드슨과 열립니다','PT 기준'),('start','<b>배틀필드 6 Frozen Aces</b> 예고됐습니다','플래툰은 연기'),('end','<b>오버워치 군림 이벤트</b> 끝납니다','패치노트')]),
 ('12.09 수',False,False,[('end','<b>오버워치 달빛 품은 꽃 신령</b> 09시에 끝납니다','수령 동일'),('start','<b>Guns of Eschaton</b> 스팀에 나옵니다','상점 12/9')]),
 ('12.10 목',False,False,[('start','<b>CS2 메이저 플레이오프</b> 8강이 시작됩니다','~12/13'),('start','<b>워프레임: 타우</b> 업데이트가 열립니다','전 플랫폼'),('start','<b>배그 업데이트 44.2</b> 콘솔에 적용됩니다','10:00~18:00')]),
 ('12.11 금',False,False,[('start','<b>The Game Awards 2026</b> 열립니다','현지 12/10 LA'),('end','<b>마블 라이벌즈 2주년</b> 11시에 끝납니다','UTC 02시')]),
 ('12.17 목',False,False,[('end','<b>서든어택 NMIXX 스페셜·겨울 빙고</b> 끝납니다','점검 전')]),
]
def opn(g,flag=True): return (g[0],g[1],flag,g[3])

def common_sources(extra_comm, extra_news):
    return [
 ('스팀 토론',extra_comm),
 ('스팀 상점·지표',[a(store(1867240),'워독스 상점'),a(store(1752080),'HUNGER 상점'),a(store(2807960),'배틀필드 6 상점'),a(store(4653750),'The Brave Few 상점'),a(store(3600590),'더 라스트 스쿼드 상점'),a(store(3810510),'DERELIKT 상점'),a(store(4783980),'GUNBOAT-8 상점'),a(store(4768180),'Cronos: Lazarus 상점'),a(store(4651830),'신더시티 상점'),a(store(3734220),'Guns of Eschaton 상점'),a(API,'스팀 Web API 현재 접속자')]),
 ('공식',[au('SA_REWARD'),au('SA_GM'),au('SA_LIST'),au('TGA')]),
 ('기사',extra_news),
]

# ================= 12-05 (토) 소급 =================
C05=dict(d='0505',date='2026-12-05',kdate='2026년 12월 5일 (토)',cover='커버기간: 12/4(금) 07시대 – 12/5(토) 07시대 · 사후 작성',collect='12/7(월) 12시대 사후 수집',mmdd='12/5',no='No.149',
notice=('사후','<b>이 판은 12/5 아침 자동 작업이 실행되지 않아 12/7(월) 12:40 무렵 사후 작성했습니다.</b>','스팀·서든어택 홈페이지·루리웹은 12/7 12:37~12:50에 데스크톱 내장 브라우저로 열었습니다.','그때 읽은 조회·답글·평가 수는 당일 값이 아니라 증감 계산에 쓰지 않았습니다.'),
kpis=[('','진행 중 시즌·이벤트','10건',f'{au("CS2_R3","CS2 Stage 3")}<span class="sep">·</span>{au("AGF","AGF 2026")}<span class="sep">·</span>{au("CC_ALPHA","신더시티 알파")}'),
 ('risk','논란·리스크 신호','워독스 치트 증가 글이 나왔습니다','휴무 <b>5일째</b>에 올라왔습니다. <a href="#risk">상세 보기</a>'),
 ('','신작 반응','Cronos: Lazarus가 나왔습니다',f'12/7 기준 평가 <b>282개</b>입니다. {a(store(4768180),"상점")}'),
 ('','국내 포커스','서든어택이 시즌 보상을 공지했습니다',f'해상도 반발은 <b>9일째</b>입니다. {au("SA_REWARD","공지")}')],
groups=[
 ('12.05 토',True,True,[('start','<b>신더시티 클로즈 알파</b> 첫 한국 세션이 열립니다','10~16시 KST'),('on','<b>CS2 메이저 Stage 3</b> 4라운드입니다','~12/6'),('on','<b>OWCS 월드 파이널</b> 광저우에서 이어집니다','~12/6'),('on','<b>AGF 2026</b> 이틀째입니다','~12/6 킨텍스'),('on','<b>VCT 한국 예선</b> 이어집니다','~12/6 WDG 홍대'),('on','<b>HUNGER</b> 출시 사흘째입니다','앞서 해보기'),('on','<b>워독스 개발진 휴무</b> 5일째입니다','12월 한 달'),('on','<b>서든어택 NMIXX 스페셜·겨울 빙고</b> 이어집니다','~12/17')]),
 ('12.06 일',False,True,[('end','<b>OWCS 월드 파이널</b> 결승이 열립니다','광저우'),('end','<b>CS2 메이저 Stage 3</b> 마무리됩니다','8팀 진출'),('end','<b>AGF 2026</b> 막을 내립니다','킨텍스'),('on','<b>신더시티 알파</b> 둘째 세션입니다','07~11시 KST'),('start','<b>마블 라이벌즈 한 해 돌아보기</b> 열립니다','200 유닛')]),
 ('12.07 월',False,False,[('end','<b>신더시티 알파</b> 마지막 세션이 끝납니다','07~11시 KST')]),
]+NEXT,
heroes=[(U['CS2_R3'][0],'CS2','01','3전 전승','Counter-Strike 2 · PGL','FUT·FURIA 3-0 진출, Astralis 탈락'),
 (U['SA_REWARD'][0],'SA','02','보상 공지','서든어택 · 넥슨','시즌 계급 최종 보상, 해상도 언급 없음'),
 (U['WD_RAMP'][0],'WD','03','휴무 5일째','워독스 · Bulkhead','개발진 휴무 뒤 치터가 늘었다는 글')],
kr=[('SA','서든어택','반발 9일째 · 시즌 보상 공지','03-1','11/26~','보상 공지 12/4','보상 · 여론'),
 ('AGF','AGF 2026','킨텍스 개막 · 106개사','03-2','12/4~6','엔씨 150부스','행사'),
 ('CC','신더시티','클로즈 알파 2차 · 엔씨','03-3','12/5 10시~','KST 첫 세션','테스트')],
evkey=[('cm','사후 확인',au('WD_D','워독스'),'12/7 12:4x 열람 · Ramp it up·Cheaters won 글 본문 · 당일 목록 미열람'),
 ('mt','사후 확인','','스팀 상점 평가 10종 · 12/7 12:40 무렵 값'),
 ('gl','매체만','','CS2 메이저: GosuGamers·Dust2.in'),
 ('na','당일 미확인','','HUNGER·배틀필드 6 토론의 12/5 아침 상태는 남아 있지 않습니다'),
 ('na','축 없음','','발로란트와 서든어택은 스팀 미등록')],
gl=[('CS2','Counter-Strike 2','PGL 메이저 Stage 3 3라운드','04-1','12/4','~12/6','대회'),
 ('WD','워독스 (WARDOGS)','휴무 5일째 · 치트 글','04-2','12/1~','12/5 04:46 글','운영 · 여론'),
 ('CL','Cronos: Lazarus','본편 확장 DLC 출시','04-3','12/4','IGDB 12/3','출시')],
launch_lead='최근 나온 슈터와 곧 나올 슈터를 한 표에 모읍니다. 수치는 12/7 12:40 무렵에 읽은 사후 값입니다.',
trend=[('AGF',[('106개사','t-live'),('슈터 0종','t-warn')],'국내 행사 · AGF 2026',' · '.join([au('AGF','바이라인네트워크 AGF 2026'),au('RW','루리웹 메인')])),
 ('CC',[('KST 12/5 10시','t-live'),('NDA','t-warn')],'국내 개발 · 테스트 시각',' · '.join([au('CC_ALPHA','Inven Global 신더시티'),a(store(4651830),'신더시티 상점')])),
 ('CL',[('12/4 출시','t-new'),('긍정 83%','t-live')],'신작 출시 · 12/4 출시작',' · '.join([a(store(4768180),'Cronos: Lazarus 상점'),a(store(4653750),'The Brave Few 상점'),a(store(1752080),'HUNGER 상점')]))],
risks=('HIGH · 휴무 중 치트','MID · 폰트 반발'),
caveat=[('사후','이 판은 12/7(월) 12:40 무렵 사후 작성했습니다.','12/5 아침 자동 작업이 실행되지 않았습니다.'),
 ('결손','12/5·12/6 두 판이 빠져 이번 실행에서 함께 채웠습니다.','당일 동시 접속과 게시판 목록은 남아 있지 않습니다.'),
 ('수치','조회·답글·평가 수는 모두 12/7에 읽은 값입니다.','그래서 전날 대비 증감은 계산하지 않았습니다.'),
 ('시각','스팀 글 작성 시각은 원문 표시를 그대로 옮겼습니다.','브라우저 표시 기준이라 한국 시각으로 봤습니다.'),
 ('일정','IGDB 캐시는 12/7 09:20 갱신본을 썼습니다.','Cronos: Lazarus는 상점보다 하루 이릅니다.'),
 ('미확인','AGF 현장 반응과 OWCS 4일차 결과는 원문을 못 봤습니다.','핫벤과 아카라이브도 열지 않았습니다.')],
sources=common_sources([au('WD_RAMP','워독스 Ramp it up 글'),au('WD_CW','워독스 Cheaters won 글'),au('WD_D')],
  [au('CS2_R3'),au('CS2_RECAP'),au('AGF'),au('CC_ALPHA')])+[('국내 커뮤니티',[au('RW')])],
)

# ================= 12-06 (일) 소급 =================
C06=dict(d='0506',date='2026-12-06',kdate='2026년 12월 6일 (일)',cover='커버기간: 12/5(토) 07시대 – 12/6(일) 07시대 · 사후 작성',collect='12/7(월) 12시대 사후 수집',mmdd='12/6',no='No.150',
notice=('사후','<b>이 판은 12/6 아침 자동 작업이 실행되지 않아 12/7(월) 12:40 무렵 사후 작성했습니다.</b>','스팀·서든어택 홈페이지·인벤·루리웹은 12/7 12:37~12:50에 데스크톱 내장 브라우저로 열었습니다.','그때 읽은 조회·답글·평가 수는 증감 계산에 쓰지 않았습니다.'),
kpis=[('','진행 중 시즌·이벤트','10건',f'{au("CS2_R4","CS2 Stage 3")}<span class="sep">·</span>{au("CC_ALPHA","신더시티 알파")}<span class="sep">·</span>{au("AGF","AGF 2026")}'),
 ('risk','논란·리스크 신호','HUNGER 패치 뒤 튕김 글이 올라왔습니다','재접속이 안 된다는 답이 붙었습니다. <a href="#risk">상세 보기</a>'),
 ('','신작 반응','HUNGER 캠핑 논쟁이 커졌습니다',f'12/7 기준 답글 <b>84개</b>입니다. {au("HG_CAMP","글")}'),
 ('','국내 포커스','신더시티 첫 한국 세션이 열렸습니다',f'국내 반응은 <b>미확인</b>입니다. {au("CC_ALPHA","일정")}')],
groups=[
 ('12.06 일',True,True,[('end','<b>OWCS 월드 파이널</b> 결승이 열립니다','광저우'),('end','<b>CS2 메이저 Stage 3</b> 5라운드로 마무리됩니다','8팀 진출'),('end','<b>AGF 2026</b> 막을 내립니다','킨텍스'),('end','<b>VCT 한국 예선</b> 마지막 날입니다','WDG 홍대'),('on','<b>신더시티 알파</b> 둘째 세션입니다','07~11시 KST'),('on','<b>워독스 개발진 휴무</b> 6일째입니다','12월 한 달'),('start','<b>마블 라이벌즈 한 해 돌아보기</b> 열립니다','200 유닛')]),
 ('12.07 월',False,True,[('end','<b>신더시티 알파</b> 마지막 세션이 끝납니다','07~11시 KST')]),
]+NEXT,
heroes=[(U['CS2_R4'][0],'CS2','01','챔피언 탈락','Counter-Strike 2 · PGL','Falcons 탈락, Vitality·The One·G2 진출'),
 (U['HG_PATCH'][0],'HG','02','패치 뒤 튕김','HUNGER · GOOD FUN CORP','"crashes a lot more now" 글'),
 (U['WD_S3'][0],'WD','03','성장 속도','워독스 · Bulkhead','시즌 3 소감 글, 성장 느리다는 답')],
kr=[('CC','신더시티','첫 한국 세션 · 엔씨','03-1','12/5 10시','~12/7 오전','테스트'),
 ('SA','서든어택','반발 10일째 · 넥슨','03-2','11/26~','12/5 제재 4명','패치 · 여론'),
 ('OW','오버워치2','시즌 6 D-2 · OWCS 주말','03-3','12/8(PT)','결승 12/6','시즌 · 대회')],
evkey=[('cm','사후 확인',au('HG_D','HUNGER'),'12/7 12:4x 열람 · 패치·캠핑 글 본문'),
 ('cm','사후 확인',au('WD_D','워독스'),'12/7 12:4x 열람 · 시즌 3 소감 글 본문'),
 ('mt','사후 확인','','스팀 상점 평가 10종 · 12/7 12:40 무렵 값'),
 ('gl','매체만','','CS2 메이저: GosuGamers·Dust2.in'),
 ('na','당일 미확인','','배틀필드 6 토론의 12/6 아침 상태는 남아 있지 않습니다'),
 ('na','축 없음','','발로란트와 서든어택은 스팀 미등록')],
gl=[('CS2','Counter-Strike 2','Stage 3 4라운드 · Falcons 탈락','04-1','12/5','~12/6','대회'),
 ('HG','HUNGER','패치 뒤 튕김 · 캠핑 논쟁','04-2','12/5','출시 사흘째','패치 · 여론'),
 ('WD','워독스 (WARDOGS)','휴무 6일째 · 성장 속도','04-3','12/1~','12/6 03:37 글','운영 · 여론')],
launch_lead='최근 나온 슈터와 곧 나올 슈터를 한 표에 모읍니다. 수치는 12/7 12:40 무렵에 읽은 사후 값입니다.',
trend=[('BFW',[('평가 354개','t-new'),('긍정 58%','t-live')],'신작 유지 · 12/1 출시작',' · '.join([a(store(4653750),'The Brave Few 상점'),a(store(3600590),'더 라스트 스쿼드 상점')])),
 ('GE',[('루리웹 2위','t-live'),('12/9 출시','t-warn')],'국내 관심 · 루리웹 신설 게시판',' · '.join([au('RW'),a(store(3734220),'Guns of Eschaton 상점'),a(store(1752080),'HUNGER 상점')])),
 ('WK',[('KST 환산','t-live'),('5건 몰림','t-warn')],'다음 주 · 일정',' · '.join([au('CS2_R5','GosuGamers 8강 대진'),au('TGA'),a(store(3734220),'Guns of Eschaton 상점')]))],
risks=('HIGH · 패치 뒤 튕김','MID · 성장 속도'),
caveat=[('사후','이 판은 12/7(월) 12:40 무렵 사후 작성했습니다.','12/6 아침 자동 작업이 실행되지 않았습니다.'),
 ('결손','12/5·12/6 두 판이 빠져 이번 실행에서 함께 채웠습니다.','당일 동시 접속과 게시판 목록은 남아 있지 않습니다.'),
 ('수치','답글·평가 수는 모두 12/7에 읽은 값입니다.','그래서 전날 대비 증감은 계산하지 않았습니다.'),
 ('시각','스팀 글 작성 시각은 원문 표시를 그대로 옮겼습니다.','브라우저 표시 기준이라 한국 시각으로 봤습니다.'),
 ('범위','오버워치 행의 인벤 글은 커버 기간 뒤인 12/6 오후 글입니다.','사후 확인으로 따로 표시했습니다.'),
 ('미확인','신더시티 첫 세션 국내 반응과 OWCS 준결승 결과는 못 봤습니다.','핫벤과 아카라이브도 열지 않았습니다.')],
sources=common_sources([au('HG_PATCH','HUNGER patch broke 글'),au('HG_CAMP','HUNGER Extract Campers 글'),au('HG_D'),au('WD_S3','워독스 시즌 3 소감 글'),au('WD_D')],
  [au('CS2_R4'),au('CS2_R5'),au('CS2_RECAP'),au('CC_ALPHA')])+[('국내 커뮤니티',[au('INV_DROPQ'),au('INV_OWB'),au('RW')])],
)

# ================= 12-07 (월) 오늘 =================
C07=dict(d='0507',date='2026-12-07',kdate='2026년 12월 7일 (월)',cover='커버기간: 12/4(금) 저녁 – 12/7(월) 12시대 · 주말 포함',collect='스팀·웹 12시대 수집',mmdd='12/7',no='No.151',
notice=('신선도','<b>이번 실행은 12:36에 시작해 스팀·인벤·루리웹·서든어택 홈페이지를 12:37~12:50에 열었습니다.</b>','인벤 오버워치 목록은 ?p=1로 불러 12:07 글까지 보여 신선합니다.','12/5·12/6 판은 빠져 이번에 사후 작성했고, 비교는 12/4(금) 07시대 값과 했습니다.'),
kpis=[('','진행 중 시즌·이벤트','9건',f'{au("OW_WIN","OWCS 우승")}<span class="sep">·</span>{au("CS2_R5","CS2 8강")}<span class="sep">·</span>{au("SA_REWARD","서든어택 보상")}'),
 ('risk','논란·리스크 신호','워독스 치트 글이 상위 7건입니다','휴무 <b>7일째</b>입니다. <a href="#risk">상세 보기</a>'),
 ('','신작 반응','HUNGER 평가가 2,562개로 늘었습니다',f'긍정은 <b>74%</b>입니다. {a(store(1752080),"상점")}'),
 ('','국내 포커스','T1이 월드 파이널에서 우승했습니다',f'결승 <b>4:3</b>입니다. {au("INV_T1","인벤")}')],
groups=[
 ('12.07 월',True,True,[('end','<b>신더시티 알파</b> 마지막 세션이 끝났습니다','07~11시 KST'),('on','<b>HUNGER</b> 출시 5일째입니다','앞서 해보기'),('on','<b>워독스 개발진 휴무</b> 7일째입니다','12월 한 달'),('on','<b>오버워치 달빛 품은 꽃 신령</b> 13일째입니다','~12/9 09시'),('on','<b>마블 라이벌즈 2주년</b> 이어집니다','~12/11 11시'),('on','<b>마블 라이벌즈 한 해 돌아보기</b> 이틀째입니다','200 유닛'),('on','<b>오버워치 군림 이벤트</b> 마지막 주입니다','~12/8'),('on','<b>서든어택 NMIXX 스페셜·겨울 빙고</b> 이어집니다','~12/17')]),
 opn(NEXT[0]),
]+NEXT[1:],
heroes=[(U['OW_WIN'][0],'OW','01','우승','오버워치2 · OWCS','T1, ZETA DIVISION 꺾고 월드 파이널 우승'),
 (U['WD_KICK'][0],'WD','02','치트 글 7건','워독스 · Bulkhead','휴무 7일째, 상위 22건 중 치트 7건'),
 (store(1752080),'HG','03','출시 5일째','HUNGER · GOOD FUN CORP','평가 2,562개 중 74%, 트리오 격차 불만')],
kr=[('OW','오버워치2','T1 우승 · 컨텐더스 부활 · 블리자드','03-1','12/6','시즌 6 12/8(PT)','대회 · 영웅'),
 ('SA','서든어택','반발 11일째 · 넥슨','03-2','11/26~','보상 공지 12/4','패치 · 여론'),
 ('CC','신더시티','클로즈 알파 2차 마무리 · 엔씨','03-3','12/5~7','오늘 오전 종료','테스트'),
 ('VAL','발로란트','VCT 한국 예선 · DRX 탈락','03-4','12/4~6','패자조 준결승','대회')],
evkey=[('cm','확인',au('WD_D','워독스'),'상위 22건 · 방금 전부터 · 활성 주제 1,910건 · 글 4건 본문'),
 ('cm','확인',au('HG_D','HUNGER'),'상위 20건 · 5분 전부터 · 활성 주제 583건 · 글 5건 본문'),
 ('cm','확인',au('BF_D','배틀필드 6'),'상위 22건 · 11분 전부터 · 활성 주제 1,071건 · 글 2건 본문'),
 ('mt','확인','','스팀 Web API 현재 접속자 18종 · 12:37 한 번 · 스팀 상점 10종'),
 ('gl','매체만','','CS2 메이저: GosuGamers·Dust2.in · OWCS: STRAFE·OWTV'),
 ('na','제외','','CS2·오버워치·The Brave Few 토론은 이번 판에 열지 않았습니다'),
 ('na','축 없음','','발로란트와 서든어택은 스팀 미등록')],
gl=[('WD','워독스 (WARDOGS)','휴무 7일째 · 치트 글 7건','04-1','12/1~','접속 34,687명','운영 · 여론'),
 ('HG','HUNGER','출시 5일째 · 평가 2,562개','04-2','12/3~','접속 10,782명','출시 · 여론'),
 ('BF6','배틀필드 6','Frozen Aces D-1 · 토론 불만','04-3','12/8','접속 19,704명','시즌 · 여론'),
 ('CS2','Counter-Strike 2','메이저 Stage 3 종료 · 8강 대진','04-4','12/6','8강 12/10~','대회')],
launch_lead='최근 나온 슈터와 곧 나올 슈터를 한 표에 모읍니다. 괄호 안 금 값은 12/4 07시대, 오늘 값은 12:37~12:50입니다.',
trend=[('BFW',[('긍정 58%','t-new'),('접속 163명','t-live')],'신작 유지 · 12/1 출시작',' · '.join([a(store(4653750),'The Brave Few 상점'),a(store(3600590),'더 라스트 스쿼드 상점')])),
 ('GE',[('루리웹 2위','t-live'),('12/9 출시','t-warn')],'국내 관심 · 루리웹 신설 게시판',' · '.join([au('RW'),a(store(3734220),'Guns of Eschaton 상점'),a(store(1752080),'HUNGER 상점')])),
 ('WK',[('KST 환산','t-live'),('나흘 5건','t-warn')],'이번 주 · 일정',' · '.join([au('CS2_R5','GosuGamers 8강 대진'),au('TGA'),au('OW_HUDF','허드슨 게임플레이 글')]))],
risks=('HIGH · 휴무 중 치트','MID · 폰트 반발'),
caveat=[('측정','동시 접속은 스팀 Web API로 12:37에 한 번 잰 값입니다.','월요일 정오 값을 금요일 아침과 견줘 요일·시간대 영향이 섞였습니다.'),
 ('결손','12/5·12/6 판은 자동 작업 미실행으로 빠져 사후 작성했습니다.','그 두 판의 수치도 12/7에 읽은 값입니다.'),
 ('일정','IGDB 캐시는 12/7 09:20 갱신본을 썼습니다.','상점과 맞춘 4건 중 3건이 하루씩 어긋났습니다.'),
 ('허드슨','게임플레이 능력은 포럼 글 기준이라 일부 추정이 섞였습니다.','공식 능력 설명 원문은 열지 못했습니다.'),
 ('주장','워독스 18만 7천 명 제재 수치는 이용자 답글의 주장입니다.','공식 발표 값은 확인하지 못했습니다.'),
 ('미확인','신더시티 알파와 VCT 예선의 국내 반응은 못 봤습니다.','핫벤과 아카라이브는 이번 판에도 열지 않았습니다.')],
sources=common_sources([au('WD_KICK','워독스 can\'t kick 글'),au('WD_CW','워독스 Cheaters won 글'),au('WD_20','워독스 20+ aimbot 글'),au('WD_D'),au('HG_TRIO','HUNGER Trios 글'),au('HG_PVE','HUNGER PVE 글'),au('HG_D'),au('BF_DS','배틀필드 6 Dead Space 글'),au('BF_CB','배틀필드 6 Casual Breakthrough 글'),au('BF_D')],
  [au('OW_WIN'),au('OW_2027'),au('OW_HUDF'),au('CS2_R5'),au('CS2_RECAP'),au('VCT_DRX'),au('VCT_Q'),au('CC_ALPHA')])+[('국내 커뮤니티',[au('INV_T1'),au('INV_DREAM'),au('INV_CARGO'),au('INV_CONT'),au('INV_2027'),au('INV_HUD'),au('INV_DROP'),au('INV_DROPQ'),au('INV_OWB'),au('RW')])],
)
C05['launch']=launch_rows(False); C06['launch']=launch_rows(False); C07['launch']=launch_rows(True)
for c in (C05,C06,C07):
    if len(sys.argv)<2 or c['date'] in sys.argv[1:]: build(c)
