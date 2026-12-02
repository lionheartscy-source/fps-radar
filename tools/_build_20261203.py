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
IMG.update({'CC':ST+'4651830/74e648073c2d2db0cdbafc3a456b2849bb5d0aaf/capsule_616x353.jpg?t=1796114066',
 'TLS':ST+'3600590/ef7960c8ea8b5f34e65bcd034827bf321779220f/capsule_616x353.jpg?t=1796174579',
 'G8':ST+'4783980/00b44a553fb18b11352263ba42481d917d8d3910/capsule_616x353.jpg?t=1796145006'})
U={'ga':'https://sa.nexon.com/InfoCenter/gmstory/view.aspx?n4ArticleSN=475','sa3':'https://sa.nexon.com/news/notice/view.aspx?ArticleSN=150549','insp':'https://gamebulletin.nexon.com/sa/inspection.aspx',
'pstore':'https://pubg.com/en/news/11420','pbb':'https://www.inven.co.kr/board/battlegrounds/5046?p=1',
'hud':'https://esports.gg/news/overwatch/overwatch-hero-55-hudson-changes-from-support-to-dps-omnic-detective/','owsch':'https://www.inven.co.kr/board/overwatch/4538/5942039','owtr':'https://www.inven.co.kr/board/overwatch/4538/5942040','owlate':'https://www.inven.co.kr/board/overwatch/4538/5942063','owfin':'https://www.inven.co.kr/board/overwatch/4538/5942051','owban':'https://www.inven.co.kr/board/overwatch/4538/5942055','owcs':'https://www.inven.co.kr/board/overwatch/4538/5942042','owb':'https://www.inven.co.kr/board/overwatch/4538?p=1','owwf':'https://esports.gg/news/overwatch/owcs-2026-world-finals-schedule-matches-teams-results/',
'cc':'https://www.inven.co.kr/webzine/news/?news=323327','tls':'https://www.inven.co.kr/webzine/news/?news=323986','tga':'https://thegameawards.com/news/tga-returns-december-10-2026',
'wd428':'https://steamcommunity.com/app/1867240/discussions/0/573808248245715681/','wdlast':'https://steamcommunity.com/app/1867240/discussions/0/573807881774950248/','wdgrief':'https://steamcommunity.com/app/1867240/discussions/0/573808124719280994/','wdd':'https://steamcommunity.com/app/1867240/discussions/',
'bfsb':'https://steamcommunity.com/app/2807960/discussions/0/567052848806772669/','bfdead':'https://steamcommunity.com/app/2807960/discussions/0/567051865431230777/','bfd':'https://steamcommunity.com/app/2807960/discussions/',
'tbfk':'https://steamcommunity.com/app/4653750/discussions/0/567052724594557465/','tbfs':'https://steamcommunity.com/app/4653750/discussions/0/567052848806806368/','tbfd':'https://steamcommunity.com/app/4653750/discussions/',
'hs':'https://www.hotspawn.com/counter-strike/news/pgl-major-singapore-2026-stage-3-results-day-1','gosu':'https://www.gosugamers.net/counterstrike/news/79558-upsets-abound-in-opening-day-of-cs2-singapore-major-stage-3',
'rw':'https://bbs.ruliweb.com/','api':'https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid=1867240'}
mast=open(PREV,encoding='utf-8').read()
mast=mast[mast.find('<body'):mast.find('<div class="wrap">')+len('<div class="wrap">')]+'\n'
mast=mast.replace('2026년 12월 2일 (수)','2026년 12월 3일 (목)').replace('커버기간: 12/1(화) 07시대 – 12/2(수) 07시대','커버기간: 12/2(수) 07시대 – 12/3(목) 07시대')
lead=f'<p class="lead">{B["lead"]}</p>\n'
notice=f'<div class="notice"><span class="k">신선도</span><span><b>스팀·인벤·루리웹은 데스크톱 내장 브라우저로 07:35 전후에 열었습니다.</b>{LB}서든어택 홈페이지는 04:30~09:30 점검 중이라 GM 글을 읽지 못했습니다.{LB}인벤 오버워치 목록은 ?p=1로 불렀지만 최신 글이 12/2 22:48입니다.</span></div>\n'
kpis=('<div class="kpis" id="summary">'
 f'<div class="kpi"><div class="lbl">진행 중 시즌·이벤트</div><div class="big">9건</div><div class="sub">{a(U["hs"],"CS2 Stage 3")}<span class="sep">·</span>{a(U["owwf"],"OWCS 월드 파이널")}<span class="sep">·</span>{a(U["sa3"],"서든어택 NMIXX")}</div></div>'
 f'<div class="kpi risk"><div class="lbl">논란·리스크 신호</div><div class="big">워독스 접속이 3만 7천 명대입니다</div><div class="sub">개발진 휴무 <b>사흘째</b>입니다. <a href="#risk">상세 보기</a></div></div>'
 f'<div class="kpi"><div class="lbl">신작 반응</div><div class="big">헝거가 오늘 19시에 나옵니다</div><div class="sub">루리웹 신설 <b>4위</b>를 지켰습니다. {a(store(1752080),"상점")}</div></div>'
 f'<div class="kpi"><div class="lbl">국내 포커스</div><div class="big">서든어택이 오늘 NMIXX를 냅니다</div><div class="sub">해상도 반발 <b>7일째</b>입니다. {a(U["insp"],"점검 현황")}</div></div></div>\n')
def li(s,txt,win,today=False):
    cls={'on':'진행','start':'시작','end':'종료'}[s]
    return f'<li class="{"today" if today else ""}"><span class="s {s}">{cls}</span><span class="t">{txt}<span class="win">{win}</span></span></li>'
groups=[
 ('12.03 목',True,True,[('start','<b>서든어택 NMIXX 캐릭터</b> 점검 뒤 나옵니다','04:30~09:30 점검'),('start','<b>HUNGER</b> 앞서 해보기로 나옵니다','19시 KST'),('on','<b>OWCS 월드 파이널</b> 광저우에서 이어집니다','~12/6 SOOP'),('on','<b>CS2 메이저 Stage 3</b> 이틀째입니다','~12/6'),('on','<b>워독스 개발진 휴무</b> 사흘째입니다','12월 한 달'),('on','<b>CFS 2026 브래킷 스테이지</b> 나흘째입니다','~12/6 우한'),('on','<b>오버워치 달빛 품은 꽃 신령</b> 9일째입니다','~12/9 09시'),('on','<b>마블 라이벌즈 2주년</b> 이어집니다','~12/11 11시'),('on','<b>오버워치 군림 이벤트</b> 30일째입니다','~12/8')]),
 ('12.04 금',False,True,[('start','<b>오버워치 허드슨 트레일러</b> 공개됩니다','02시 KST'),('start','<b>신더시티 클로즈 알파</b> 열립니다','~12/6 NDA'),('start','<b>VCT 한국 예선 플레이오프</b> 열립니다','~12/6 WDG 홍대'),('start','<b>AGF 2026</b> 개막합니다','~12/6 킨텍스'),('start','<b>Cronos: Lazarus</b> 스팀에 나옵니다','상점 12/4')]),
 ('12.06 일',False,False,[('end','<b>CFS 2026 그랜드 파이널</b> 막을 내립니다','우한'),('end','<b>OWCS 월드 파이널</b> 끝납니다','SOOP 중계'),('end','<b>CS2 메이저 Stage 3</b> 마무리됩니다','8팀 진출'),('start','<b>마블 라이벌즈 한 해 돌아보기</b> 열립니다','200 유닛')]),
 ('12.08 화',False,False,[('start','<b>오버워치 시즌 6</b> 허드슨과 열립니다','새 영웅'),('start','<b>배틀필드 6 Frozen Aces</b> 예고됐습니다','플래툰은 연기'),('end','<b>오버워치 군림 이벤트</b> 끝납니다','패치노트')]),
 ('12.09 수',False,False,[('end','<b>오버워치 달빛 품은 꽃 신령</b> 09시에 끝납니다','수령 동일'),('start','<b>Guns of Eschaton</b> 스팀에 나옵니다','상점 12/9')]),
 ('12.10 목',False,False,[('start','<b>워프레임: 타우</b> 업데이트가 열립니다','전 플랫폼'),('start','<b>배그 업데이트 44.2</b> 콘솔에 적용됩니다','10:00~18:00')]),
 ('12.11 금',False,False,[('start','<b>The Game Awards 2026</b> 열립니다','현지 12/10 LA'),('end','<b>마블 라이벌즈 2주년</b> 11시에 끝납니다','UTC 02시')]),
 ('12.17 목',False,False,[('end','<b>서든어택 NMIXX 스페셜·겨울 빙고</b> 끝납니다','점검 전')]),
]
total=sum(len(g[3]) for g in groups)
tl=[f'<div class="sec" id="today"><span class="idx">01</span><h2>오늘의 일정</h2><span class="rule"></span></div>\n<div class="timeline">\n<h3>움직이는 일정 {total}건</h3>\n<p class="hint">날짜 머리를 누르면 그 날 일정을 접거나 펼칠 수 있습니다. 붉은 묶음이 오늘(12/3)입니다.</p>']
for d,today,op,items in groups:
    dt='<span class="dg-t">오늘</span>' if today else ''
    tl.append(f'<details class="dgroup{" today" if today else ""}"{" open" if op else ""}>\n<summary><span class="dg-d">{d}</span>{dt}<span class="dg-n">{len(items)}건</span></summary>\n<ol class="tl">'+''.join(li(s,t,w,today) for s,t,w in items)+'</ol>\n</details>')
tl.append('</div>\n')
tl='\n'.join(tl)
def hero(url,k,rank,flag,gm,h3,under):
    m,n=NAME[k]
    return f'<a class="hero" href="{url}" {T}>\n<div class="shot" data-mono="{m}" data-name="{n}"><img src="{IMG[k]}" alt=""><span class="rank">{rank}</span><span class="flag n">{flag}</span><div class="over"><div class="gm">{gm}</div><h3>{h3}</h3></div></div>\n<div class="under">{under}</div>\n</a>'
heroes=('<div class="sec" id="headline"><span class="idx">02</span><h2>오늘의 헤드라인</h2><span class="rule"></span></div>\n<section class="heroes">\n'
 +hero(U['wd428'],'WD','01','휴무 사흘째','워독스 · Bulkhead','접속 37,730명, 하락 글에 답글 105개',B['02-1'])+'\n'
 +hero(U['hs'],'CS2','02','이변','Counter-Strike 2 · PGL','Stage 3 첫날 Vitality·MOUZ 패배',B['02-2'])+'\n'
 +hero(store(1752080),'HG','03','오늘 출시','HUNGER · GOOD FUN CORP','오늘 19시 출시, 루리웹 신설 4위',B['02-3'])+'\n</section>\n')
def row(k,gname,sub,n,date,dsub,typ):
    return (f'<tr>\n<td><div class="g-cell">{thumb(k)}<span class="g-name">{gname}<em>{sub}</em></span></div></td>\n'
     f'<td class="ev2"><button class="e2" type="button" aria-expanded="false"><span class="d1">{B[n+"-d1"]}</span></button><span class="d2">{B[n+"-d2"]}</span></td>\n'
     f'<td>{date}<span class="dsub">{dsub}</span></td>\n<td><span class="typ">{typ}</span></td>\n<td>{B[n+"-반응"]}</td>\n</tr>')
TH='<thead><tr><th>게임</th><th>이벤트 / 업데이트</th><th>날짜</th><th>유형</th><th>커뮤니티 반응 · 관전 포인트</th></tr></thead>'
kr=('<div class="sec" id="kr"><span class="idx">03</span><h2>국내 포커스</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">국내 서비스·국내 배경 IP·국내 커뮤니티(<b>인벤·루리웹·아카라이브</b>) 반응 중심.</p>\n'
 '<div class="evkey"><b>근거 표기</b><span><span class="ev kr">KR·기사</span><span class="d">국내 매체</span></span><span><span class="ev gl">글로벌·기사</span><span class="d">해외 매체</span></span><span><span class="ev cm">커뮤니티</span><span class="d">원문 직접 확인</span></span><span><span class="ev of">공식</span><span class="d">공식 공지</span></span><span><span class="ev mt">지표</span><span class="d">수치</span></span><span><span class="ev na">국내 반응 미확인</span><span class="d">국내 소스 미확인</span></span></div>\n'
 '<div class="tablewrap"><table>\n'+TH+'\n<tbody>\n'
 +row('SA','서든어택','해상도 반발 7일째 · 넥슨','03-1','11/26~','오늘 정기점검','패치 · 여론')+'\n'
 +row('PUBG','배틀그라운드','12월 상점 · IVE 외형 · 크래프톤','03-2','12/2','콘솔 12/10','상점 · 콜라보')+'\n'
 +row('OW','오버워치2','허드슨 공개 D-1 · 넥슨','03-3','12/4~8','트레일러 02시','영웅 · 대회')+'\n'
 +row('CC','신더시티','클로즈 알파 D-1 · 엔씨','03-4','12/4~6','NDA 적용','테스트')+'\n</tbody>\n</table></div>\n')
def ek(cls,lab,link,d):
    return f'<span><span class="ev {cls}">{lab}</span>{link}<span class="d">{d}</span></span>'
gl=('<div class="sec" id="gl"><span class="idx">04</span><h2>글로벌 포커스</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">근거는 <b>스팀 커뮤니티 토론·리뷰 원문</b>과 <b>SiegeGG·Dot Esports·Liquipedia</b> 등 전문지, 그리고 공식 패치노트입니다.</p>\n'
 '<div class="evkey">\n<b>오늘 연 해외 커뮤니티</b>\n'
 +ek('cm','확인',a(U['wdd'],'워독스'),'상위 22건 · 방금 전부터 · 활성 주제 1,909건 · 글 2건 본문')+'\n'
 +ek('cm','확인',a(U['bfd'],'배틀필드 6'),'상위 22건 · 12분 전부터 · 활성 주제 1,107건 · 글 1건 본문')+'\n'
 +ek('cm','확인',a(U['tbfd'],'The Brave Few'),'상위 22건 · 6분 전부터 · 활성 주제 118건 · 글 2건 본문')+'\n'
 +ek('mt','확인','','스팀 Web API 현재 접속자 17종 · 07:35 한 번 · 스팀 상점 11종')+'\n'
 +ek('gl','매체만','','CS2 메이저: Hotspawn·GosuGamers · OWCS: esports.gg')+'\n'
 +ek('na','제외','','CS2·오버워치·마블 라이벌즈 토론은 이번 판에 열지 않았습니다')+'\n'
 +ek('na','축 없음','','발로란트와 서든어택은 스팀 미등록')+'\n</div>\n'
 '<div class="tablewrap"><table>\n'+TH+'\n<tbody>\n'
 +row('WD','워독스 (WARDOGS)','휴무 사흘째 · 접속 하락','04-1','12/1~','접속 37,730명','운영 · 여론')+'\n'
 +row('BF6','배틀필드 6','서버 브라우저 불만','04-2','11/21~','Frozen Aces 12/8','매칭 · 여론')+'\n'
 +row('BFW','The Brave Few','출시 사흘째 · 긍정 50%','04-3','12/1~','평가 228개','출시 · 결함')+'\n'
 +row('CS2','Counter-Strike 2','PGL 메이저 Stage 3 첫날','04-4','12/2','~12/6','대회')+'\n</tbody>\n</table></div>\n')
def lrow(k,name,sub,tag,tagc,dt,dtem,mk,sig,links,grp=False):
    g=' class="grp"' if grp else ''
    return (f'<tr{g}>\n<td class="g"><div class="g-cell">{thumb(k)}<span class="g-name">{name}<em>{sub}</em></span></div></td>\n'
      f'<td><span class="tag {tagc}">{tag}</span></td>\n<td class="dt">{dt}<em>{dtem}</em></td>\n<td class="mk">{mk}</td>\n<td class="sig">{sig}</td>\n<td class="lk">{links}</td>\n</tr>')
launch=('<div class="sec" id="launch"><span class="idx">05</span><h2>신작 출시·발표</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">최근 나온 슈터와 곧 나올 슈터를 한 표에 모읍니다.</p>\n'
 '<div class="tablewrap launch"><table>\n<colgroup><col class="c-g"><col class="c-s"><col class="c-d"><col class="c-m"><col class="c-sig"><col class="c-l"></colgroup>\n'
 '<thead><tr><th>게임</th><th>상태</th><th>날짜</th><th>개발 · 배급</th><th>관심 신호</th><th>링크</th></tr></thead>\n<tbody>\n'
 +lrow('DK','DERELIKT','레트로 SF 호러 FPS','출시','t-new','11.14','해외 11.13','Visuwyg','평가 <b>409개</b> 중 <b>85%</b>(전날 399개) · 접속 <b>44명</b>(전날 50명)',lk(store(3810510),'pc','스팀'))+'\n'
 +lrow('G8','GUNBOAT-8','해상 탄막 로그라이크','출시','t-new','11.27','앞서 해보기','Orange Acorn Games','평가 <b>34개</b> 중 <b>91%</b>(전날 31개·90%) · 접속 <b>86명</b>(전날 78명)',lk(store(4783980),'pc','스팀'))+'\n'
 +lrow('BFW','The Brave Few','2차대전 폭격기 협동 슈팅','출시','t-new','12.01','IGDB 11.30','Indub','평가 <b>228개</b> 중 <b>50%</b>(전날 187개·48%) · 접속 <b>145명</b> · 토론 <b>118건</b>',lk(store(4653750),'pc','스팀'))+'\n'
 +lrow('TLS','더 라스트 스쿼드','협동 좀비 탑다운 슈팅','출시','t-new','12.01','앞서 해보기','STOIC Ent.','평가 <b>4개</b>(전날 1개) · 접속 <b>3명</b>(전날 8명)',lk(store(3600590),'pc','스팀')+'<br>'+lk(U['tls'],'mail','정리 기사'))+'\n'
 +lrow('HG','HUNGER','1인칭 약탈 슈팅','예정','t-live','12.03','19시 KST · 캐시 일치','GOOD FUN CORP','루리웹 신설 <b>4위</b>(전날 4위) · 평가 <b>0개</b> · 한국어 없음',lk(store(1752080),'pc','스팀'))+'\n'
 +lrow('CC','신더시티','근미래 서울 오픈월드 3인칭 슈팅','테스트','t-live','12.04','~12.06 클로즈 알파','BIG FIRE GAMES · NC','상점 <b>출시 예정</b> · 테스트 D-<b>1</b> · NDA',lk(store(4651830),'pc','스팀')+'<br>'+lk(U['cc'],'mail','정리 기사'))+'\n'
 +lrow('CL','Cronos: Lazarus','생존 공포 3인칭 슈팅','예정','t-live','12.04','IGDB 12.03','Bloober Team · PixelAnt Games','IGDB와 <b>1일</b> 차이 · 평가 <b>0개</b> · 한국어 지원',lk(store(4768180),'pc','스팀'))+'\n'
 +lrow('GE','Guns of Eschaton','웨스턴 소울라이크 FPS','예정','t-live','12.09','IGDB 12.08','Eschatology Entertainment','루리웹 신설 <b>2위</b>(전날 2위) · IGDB와 <b>1일</b> 차이 · 한국어 지원',lk(store(3734220),'pc','스팀'))+'\n'
 +'</tbody>\n</table></div>\n')
def obs(k):
    return f'<div class="obs"><button class="e2" type="button" aria-expanded="false"><span class="k">관전 포인트</span></button><span class="d2">{B[k]}</span></div>'
def tcard(k,chips,gm,n,src):
    m,nm=NAME[k]
    ban=f'<span class="tbanner" data-mono="{m}" data-name="{nm}"><img src="{IMG[k]}" alt=""></span>'
    ch=''.join(f'<span class="tag {c}">{t}</span>' for t,c in chips)
    return f'<div class="tcard">\n{ban}\n<div class="tin">\n<div class="chips">{ch}</div>\n<div class="gm">{gm}</div>\n<h3>{B[n+"-h3"]}</h3><p>{B[n+"-p"]}</p>\n{obs(n+"-obs")}\n<div class="src">{src}</div>\n</div>\n</div>'
trend=('<div class="sec" id="trend"><span class="idx">06</span><h2>신작 동향</h2><span class="rule"></span></div>\n<div class="trend-grid">\n'
 +tcard('BFW',[('출시 사흘째','t-new'),('긍정 50%','t-live')],'신작 출시 · 12/1 출시작','06-1',' · '.join([a(store(4653750),'The Brave Few 상점'),a(store(3600590),'더 라스트 스쿼드 상점'),a(store(4714830),'Desert Echo 상점')]))+'\n'
 +tcard('GE',[('루리웹 2위','t-live'),('헝거 오늘 출시','t-warn')],'국내 관심 · 루리웹 신설 게시판','06-2',' · '.join([a(U['rw'],'루리웹 신설 게시판'),a(store(3734220),'Guns of Eschaton 상점'),a(store(1752080),'HUNGER 상점')]))+'\n'
 +tcard('CC',[('알파 12/4~6','t-live'),('TGA 12/11','t-warn')],'다음 주 · 공개와 시연','06-3',' · '.join([a(U['cc'],'인벤 신더시티 알파'),a(U['tga'],'TGA 2026 일정'),a(U['hud'],'esports.gg 허드슨')]))+'\n</div>\n')
def risk(cls,lvl,n):
    c=' '+cls if cls else ''
    return (f'<article class="risk{c}"><div class="lvl">{lvl}</div><h3>{B[n+"-h3"]}</h3>'
     f'<div class="row"><span class="k">무엇이</span><span>{B[n+"-무엇이"]}</span></div><div class="row"><span class="k">맥락</span><span>{B[n+"-맥락"]}</span></div>'
     f'<div class="lesson"><span class="k">우리 운영 교훈</span><ol>{B[n+"-교훈"]}</ol></div></article>')
riskh=('<div class="sec" id="risk"><span class="idx">07</span><h2>리스크 신호와 운영 교훈</h2><span class="rule"></span></div>\n'
 +risk('high','HIGH · 휴무 중 이탈','07-1')+risk('','MID · 화면 개편 반발','07-2')+'\n')
act=('<div class="sec" id="action"><span class="idx">08</span><h2>CM 액션 제안</h2><span class="rule"></span></div>\n'
 +''.join(f'<article class="act"><div class="num">{i}</div><div><h3>{B[f"08-{i}-h3"]}</h3><p>{B[f"08-{i}-p"]}</p></div></article>' for i in (1,2))+'\n')
cv=[('방법','12/3 07시대에 데스크톱 내장 브라우저로 읽었습니다.','토론 수치는 목록 첫 페이지 상위 글에서 셌습니다.'),
    ('측정','동시 접속은 스팀 Web API로 07:35에 한 번 잰 값입니다.','목요일 아침을 수요일 아침과 견줘 요일 영향이 섞였습니다.'),
    ('일정','IGDB 캐시는 12/2 09:20 갱신본을 썼습니다.','상점과 맞춘 3건 중 2건이 하루씩 어긋났습니다.'),
    ('신선','인벤 오버워치 목록에 12/3 새벽 글이 한 건도 없습니다.','?p=1로 불렀어도 밤사이 스냅샷일 가능성이 있습니다.'),
    ('점검','서든어택 홈페이지가 09:30까지 닫혀 GM 글 수치는 12/2 값입니다.','오늘 판에서 해당 증감은 계산하지 않았습니다.'),
    ('미확인','OWCS 월드 파이널 개막일 결과는 찾지 못했습니다.','핫벤과 아카라이브는 이번 판에도 열지 않았습니다.')]
caveat='<div class="caveat">\n<span class="k">유의사항</span>\n'+''.join(f'<span class="crow"><b class="ck">{k}</b><span>{x}{LB}{y}</span></span>' for k,x,y in cv)+'\n</div>\n'
srcs=[('스팀 토론',[(U['wd428'],'워독스 428K→36K 글'),(U['wdlast'],'워독스 마지막 근무일 글'),(U['wdgrief'],'워독스 그리핑 글'),(U['wdd'],'워독스 토론'),(U['bfsb'],'배틀필드 6 서버 브라우저 글'),(U['bfdead'],'배틀필드 6 BF6 IS DEAD 글'),(U['bfd'],'배틀필드 6 토론'),(U['tbfk'],'The Brave Few 알려진 문제 고정글'),(U['tbfs'],'The Brave Few 사기 같다 글'),(U['tbfd'],'The Brave Few 토론')]),
 ('스팀 상점·지표',[(store(1867240),'워독스 상점'),(store(2807960),'배틀필드 6 상점'),(store(4653750),'The Brave Few 상점'),(store(3600590),'더 라스트 스쿼드 상점'),(store(4714830),'Desert Echo 상점'),(store(3810510),'DERELIKT 상점'),(store(4783980),'GUNBOAT-8 상점'),(store(1752080),'HUNGER 상점'),(store(4651830),'신더시티 상점'),(store(4768180),'Cronos: Lazarus 상점'),(store(3734220),'Guns of Eschaton 상점'),(U['api'],'스팀 Web API 현재 접속자')]),
 ('공식',[(U['insp'],'서든어택 12/3 점검 진행 현황'),(U['sa3'],'서든어택 12/3 점검 공지'),(U['ga'],'서든어택 GM이야기 개선패치 7'),(U['pstore'],'배그 12월 상점 업데이트'),(U['tga'],'TGA 2026 일정')]),
 ('기사',[(U['hs'],'Hotspawn Stage 3 1일차'),(U['gosu'],'GosuGamers Stage 3 이변'),(U['owwf'],'esports.gg OWCS 월드 파이널'),(U['hud'],'esports.gg 허드슨'),(U['cc'],'인벤 신더시티 알파'),(U['tls'],'인벤 더 라스트 스쿼드')]),
 ('국내 커뮤니티',[(U['owsch'],'인벤 허드슨 스케줄표 글'),(U['owtr'],'인벤 허드슨 트레일러 글'),(U['owcs'],'인벤 OWCS 중계 글'),(U['owlate'],'인벤 경기 지연 글'),(U['owfin'],'인벤 파이널즈 일정 글'),(U['owban'],'인벤 제재 내역 글'),(U['owb'],'인벤 오버워치 자유게시판'),(U['pbb'],'인벤 배그 게시판'),(U['rw'],'루리웹 메인 신설 게시판')])]
nsrc=sum(len(x[1]) for x in srcs)
sources=(f'<!-- 09 출처 -->\n<details class="sources" id="sources" open>\n<summary>출처 링크 {nsrc}건</summary>\n<div class="body">\n<ul>\n'
 +'\n'.join(f'<li><b>{h}</b>'+' · '.join(a(u,t) for u,t in L)+'</li>' for h,L in srcs)
 +'\n</ul>\n<div class="colophon">\n<b>FPS 이벤트 동향 레이더</b> · 라이온하트 · 자동 생성 리포트 · No.147<br>\n모니터링: 루리웹 · 인벤 · 아카라이브 · 스팀 커뮤니티 · 해외 전문지 (국내+글로벌 병행)\n</div>\n</div>\n</details>\n</div>\n')
html=head+mast+lead+notice+kpis+tl+'\n'+heroes+kr+gl+launch+trend+riskh+act+caveat+sources+tail
open(OUT,'w',encoding='utf-8').write(html)
print(len(html),total,nsrc)
