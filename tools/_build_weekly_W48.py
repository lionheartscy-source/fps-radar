# -*- coding: utf-8 -*-
import re, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=open(ROOT+'/reports/weekly/FPS레이더_주간_2026-W47.html',encoding='utf-8').read()
OUT=ROOT+'/reports/weekly/FPS레이더_주간_2026-W48.html'
head=W[:W.find('<body')]; tail=W[W.find('</main>'):]
head=re.sub(r'<title>.*?</title>','<title>주간 FPS·슈터 레이더 · 2026-W48 (11.23–11.29)</title>',head)
mast=W[W.find('<body'):W.find('<div class="wrap">')+len('<div class="wrap">')]+'\n'
mast=mast.replace('2026-W47','2026-W48').replace('11/16(월) – 11/22(일)','11/23(월) – 11/29(일)').replace('No.130 – No.136','No.137 – No.143')
def blocks(p):
    t=open(os.path.expanduser(p),encoding='utf-8').read()
    return {m.group(1):m.group(2).strip() for m in re.finditer(r'===(.+?)===\n(.*?)(?=\n===|\Z)',t,re.S)}
B={}; B.update(blocks('~/w/wk1.txt')); B.update(blocks('~/w/wk2.txt'))
LB='<span class="lb"></span>'
DAY=lambda d: open(ROOT+f'/reports/2026-11/FPS레이더_2026-11-{d}.html',encoding='utf-8').read()
lead=f'<p class="lead">{B["lead"]}</p>\n'
kpis=('<div class="kpis" id="summary">\n'
 '<div class="kpi"><div class="lbl">다룬 날</div><div class="big">7일 연속</div><div class="sub">일간 <b>No.137</b>부터 <b>No.143</b>까지 빠짐없이 나왔습니다</div></div>\n'
 '<div class="kpi risk"><div class="lbl">서든어택 공지 댓글</div><div class="big">158 → 177 → 186개</div><div class="sub">11/27·11/28·11/29 판 값입니다</div></div>\n'
 '<div class="kpi warn"><div class="lbl">워독스 07시대 접속</div><div class="big">65,271 → 45,247 → 63,920명</div><div class="sub">11/23·11/27·11/29 판 값입니다</div></div>\n'
 '<div class="kpi"><div class="lbl">CS2 07시대 접속</div><div class="big">634,855 → 848,070명</div><div class="sub">메이저 주간 11/24에서 <b>11/29</b>까지입니다</div></div>\n</div>\n')
flow=('<div class="sec" id="flow"><span class="idx">01</span><h2>이번 주 지배적 흐름</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">일간 리포트 <b>No.137–No.143</b>을 다시 읽어 여러 날에 걸친 변화만 골랐습니다. 새로 검색하지 않았습니다.</p>\n'
 +''.join(f'<article class="act">\n<div class="num">{i}</div>\n<div><h3>{B[f"F{i}-h3"]}</h3>\n<p>{B[f"F{i}-p"]}</p>\n</div>\n</article>\n' for i in range(1,5)))
def trow(n,g,sub,tr):
    cls={'↑':'up','↓':'down','→':'flat'}[tr]
    return (f'<tr>\n<td><span class="game">{g}</span><span class="game-sub">{sub}</span></td>\n'
      f'<td class="ev2"><button class="e2" type="button" aria-expanded="false"><span class="d1">{B[n+"-d1"]}</span></button><span class="d2">{B[n+"-d2"]}</span></td>\n'
      f'<td class="tr"><span class="trend {cls}">{tr}</span></td>\n<td>{B[n+"-근거"]}</td>\n</tr>\n')
w47=W[W.find('id="temp"'):W.find('id="newgames"')]
evkey=w47[w47.find('<div class="evkey">'):w47.find('</div>',w47.find('<div class="evkey">'))+6]
temp=('<div class="sec" id="temp"><span class="idx">02</span><h2>게임별 온도 변화</h2><span class="rule"></span></div>\n'+evkey+'\n'
 '<div class="tablewrap temp"><table>\n<thead><tr><th>게임</th><th>이번 주 흐름</th><th>온도</th><th>근거</th></tr></thead>\n<tbody>\n'
 +trow('T1','서든어택','해상도 반발 · 무응답','↓')+trow('T2','워독스 WARDOGS','주중 최저 · 주말 반등','→')+trow('T3','Counter-Strike 2','PGL 메이저 주간','↑')
 +trow('T4','배틀필드 6','접속 반등 · 설정 불만','→')+trow('T5','오버워치2','이벤트 피로 · 대기열 불만','↓')+trow('T6','HUNGER','루리웹 1위 5일','↑')
 +'</tbody>\n</table></div>\n')
# launch rows reused from daily tables
def lrows(d):
    s=DAY(d); L=s[s.find('id="launch"'):s.find('id="trend"')]
    return {re.sub(r'<[^>]+>','',re.search(r'<span class="g-name">(.*?)<em>',r,re.S).group(1)).strip():r for r in re.findall(r'<tr[^>]*>\n<td class="g">.*?</tr>',L,re.S)}
def pick(d,name,sig):
    r=lrows(d)[name]
    return re.sub(r'<td class="sig">.*?</td>',f'<td class="sig">{sig}</td>',r,flags=re.S)
rows=[pick(29,'DERELIKT','평가 <b>275개</b>(11/23)에서 <b>371개</b>(11/29)로 · 긍정 82% → <b>85%</b>'),
 pick(26,'Blackout Route','첫날 평가 <b>16개</b> 81% → 11/27 <b>44개</b> 79% · 접속 13명 → <b>4명</b>'),
 pick(27,'Strato Alto','11/27 평가 <b>2개</b> · 접속 <b>1명</b> · IGDB 캐시에서 빠짐'),
 pick(29,'GUNBOAT-8','평가 0개(11/27)에서 <b>12개</b>·<b>91%</b>(11/29) · 접속 38명 → <b>42명</b>'),
 pick(29,'HUNGER','루리웹 신설 <b>1위 5일</b>(11/24~28) 뒤 11/29 <b>2위</b> · 찜 <b>70만 건</b> 이상(보도자료)'),
 pick(26,'스페셜포스 2 스킬','기사 조회 <b>2,875회</b> · 댓글 <b>0개</b> · 출시 일자 미공개'),
 pick(29,'Cronos: Lazarus','IGDB와 <b>1일</b> 차이가 주 내내 유지 · 한국어 지원'),
 pick(29,'12/1 IGDB 슈터 예정','하루치 <b>12건</b>(11/23)에서 <b>14건</b>(11/29)으로 · 대조한 건은 모두 하루 차이')]
launch=('<div class="sec" id="newgames"><span class="idx">03</span><h2>이번 주 신작 출시·발표</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">일간 05 표를 주 단위로 합쳤습니다. 날짜와 링크는 일간 판에서 확인된 값만 옮겼습니다.</p>\n'
 '<div class="tablewrap launch"><table>\n<colgroup><col class="c-g"><col class="c-s"><col class="c-d"><col class="c-m"><col class="c-sig"><col class="c-l"></colgroup>\n'
 '<thead><tr><th>게임</th><th>상태</th><th>날짜</th><th>개발 · 배급</th><th>관심 신호</th><th>링크</th></tr></thead>\n<tbody>\n'+'\n'.join(rows)+'\n</tbody>\n</table></div>\n')
rep=('<div class="sec" id="repeat"><span class="idx">04</span><h2>반복 관찰</h2><span class="rule"></span></div>\n'
 +''.join(f'<article class="risk plain">\n<div class="lvl">{B[f"R{i}-lvl"]}</div>\n<h3>{B[f"R{i}-h3"]}</h3>\n<div class="row"><span class="k">관찰</span><span>{B[f"R{i}-관찰"]}</span></div>\n</article>\n' for i in (1,2,3)))
def li(s,txt,win):
    cls={'on':'진행','start':'시작','end':'종료'}[s]
    return f'<li><span class="s {s}">{cls}</span><span class="t">{txt}<span class="win">{win}</span></span></li>'
groups=[('11.30 월',True,[('start','<b>배그 운영정책 개정</b> 적용됩니다','공지')]),
 ('12.01 화',True,[('start','<b>Desert Echo·The Brave Few</b> 스팀에 나옵니다','상점'),('end','<b>스팀 어워드 추천</b> 03시에 마감됩니다','PT 11/30 10시')]),
 ('12.02 수',False,[('start','<b>배그 아이브 외형 개선</b> PC에 적용됩니다','티켓 10장')]),
 ('12.03 목',False,[('start','<b>HUNGER</b> 앞서 해보기로 나옵니다','19시 KST'),('end','<b>TGM26 이벤트 패스</b> 판매가 끝납니다','공식'),('start','<b>OWCS 월드 파이널</b> 방송 시작합니다','~12/7')]),
 ('12.04 금',False,[('start','<b>AGF 2026</b> 개막합니다','~12/6 킨텍스'),('start','<b>Cronos: Lazarus</b> 스팀에 나옵니다','상점')]),
 ('12.06 일',False,[('end','<b>CFS 2026 그랜드 파이널</b> 막을 내립니다','우한')])]
tot=sum(len(g[2]) for g in groups)
nxt=('<div class="sec" id="next"><span class="idx">05</span><h2>다음 주 일정</h2><span class="rule"></span></div>\n<div class="timeline">\n'
 f'<h3>다음 주 일정 {tot}건</h3>\n<p class="hint">11월 30일부터 12월 6일까지입니다. 11/29·11/30 판 일정표에서 옮겼고 IGDB 소규모 항목은 뺐습니다.</p>\n'
 +''.join(f'<details class="dgroup"{" open" if op else ""}>\n<summary><span class="dg-d">{d}</span><span class="dg-n">{len(it)}건</span></summary>\n<ol class="tl">'+''.join(li(*x) for x in it)+'</ol>\n</details>\n' for d,op,it in groups)
 +'</div>\n')
act=('<div class="sec" id="action"><span class="idx">06</span><h2>CM 액션 제안</h2><span class="rule"></span></div>\n'
 +''.join(f'<article class="act">\n<div class="num">{i}</div>\n<div><h3>{B[f"A{i}-h3"]}</h3>\n<p>{B[f"A{i}-p"]}</p>\n</div>\n</article>\n' for i in (1,2)))
import json
R={x['date']:x for x in json.load(open(ROOT+'/reports.json',encoding='utf-8'))}
WD=['월','화','수','목','금','토','일']
items=''.join(f'<li><span class="no">{R[f"2026-11-{d}"]["no"]}</span><span class="dt">11.{d} ({WD[i]})</span><span class="hl"><a href="../2026-11/FPS레이더_2026-11-{d}.html">{R[f"2026-11-{d}"]["title"]}</a></span></li>\n' for i,d in enumerate(range(23,30)))
dig=('<div class="sec" id="digest"><span class="idx">07</span><h2>날짜별 다이제스트</h2><span class="rule"></span></div>\n<div class="digest">\n<ol class="dg">\n'+items+'</ol>\n</div>\n')
cv=[('재료','수치는 일간 7편에서 가져왔고 새 검색은 하지 않았습니다.'),('측정','접속자는 매일 07시대 스팀 Web API 한 번 값이라 요일 효과가 섞였습니다.'),
    ('표본','토론 수치는 날마다 연 목록 첫 페이지 상위 글에서 셌습니다.'),('공백','아카라이브는 이번 주도 열지 못했고 CFS 그룹 결과도 확인하지 못했습니다.'),
    ('정정','CS2 메이저 Stage 1 개막일은 11/25 판에서 11/24로 바로잡았습니다.')]
caveat='<div class="caveat">\n<span class="k">유의사항</span>\n'+''.join(f'<span class="crow"><b class="ck">{k}</b><span>{x}</span></span>' for k,x in cv)+'\n</div>\n'
lab={23:'초기화 피로와 지스타 폐막',24:'환불 청원과 메이저 전야',25:'치트 체감 180개와 꽃 신령',26:'엑조프라이멀 종료와 배그 정책 예고',27:'서든어택 해상도 반발 시작',28:'롤백 요구 이틀째와 접속 반등',29:'반발 사흘째와 TGM26 결승'}
src=('<details class="sources" id="sources" open>\n<summary>출처 링크 7건</summary>\n<div class="body">\n<ul>\n'
 +''.join(f'<li><b>{R[f"2026-11-{d}"]["no"]} · 11.{d}</b><a href="../2026-11/FPS레이더_2026-11-{d}.html">{lab[d]}</a></li>\n' for d in range(23,30))
 +'</ul>\n<div class="colophon">\n<b>FPS 이벤트 동향 레이더 · 주간판</b> · 라이온하트 · 자동 생성 리포트 · 2026-W48<br>\n모니터링: 루리웹 · 인벤 · 아카라이브 · 스팀 커뮤니티 · 해외 전문지 (국내+글로벌 병행)\n</div>\n</div>\n</details>\n</div>\n')
html=head+mast+lead+kpis+flow+temp+launch+rep+nxt+act+dig+caveat+src+tail
open(OUT,'w',encoding='utf-8').write(html); print('ok',len(html),tot)
