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
