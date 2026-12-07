# -*- coding: utf-8 -*-
import re, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=open(ROOT+'/reports/weekly/FPS레이더_주간_2026-W48.html',encoding='utf-8').read()
OUT=ROOT+'/reports/weekly/FPS레이더_주간_2026-W49.html'
head=W[:W.find('<body')]; tail=W[W.find('</main>'):]
head=re.sub(r'<title>.*?</title>','<title>주간 FPS·슈터 레이더 · 2026-W49 (11.30–12.06)</title>',head)
mast=W[W.find('<body'):W.find('<div class="wrap">')+len('<div class="wrap">')]+'\n'
mast=mast.replace('2026-W48','2026-W49').replace('11/23(월) – 11/29(일)','11/30(월) – 12/6(일)').replace('No.137 – No.143','No.144 – No.150')
def blocks(p):
    t=open(os.path.expanduser(p),encoding='utf-8').read()
    return {m.group(1):m.group(2).strip() for m in re.finditer(r'===(.+?)===\n(.*?)(?=\n===|\Z)',t,re.S)}
B={}
for i in range(1,5): B.update(blocks(ROOT+f'/w/wk{i}.txt'))
LB='<span class="lb"></span>'
DAY=lambda d: open(ROOT+f'/reports/{d[:7]}/FPS레이더_{d}.html',encoding='utf-8').read()
lead=f'<p class="lead">{B["lead"]}</p>\n'
kpis=('<div class="kpis" id="summary">\n'
 '<div class="kpi warn"><div class="lbl">다룬 날</div><div class="big">7일 · 사후 2일</div><div class="sub">일간 <b>No.144</b>–<b>No.150</b> 중 12/5·12/6은 12/7에 사후 작성했습니다</div></div>\n'
 '<div class="kpi risk"><div class="lbl">워독스 07시대 접속</div><div class="big">56,982 → 37,730명</div><div class="sub">11/30에서 12/3까지 줄었고 12/4는 <b>38,326명</b>입니다</div></div>\n'
 '<div class="kpi risk"><div class="lbl">서든어택 개선패치 7 댓글</div><div class="big">212 → 222개</div><div class="sub">12/1·12/4 판 값이며 해상도 공지는 <b>0건</b>입니다</div></div>\n'
 '<div class="kpi"><div class="lbl">HUNGER 첫날 접속</div><div class="big">13,398명</div><div class="sub">12/4 07시대 값이며 평가 708개 중 <b>76%</b>입니다</div></div>\n</div>\n')
flow=('<div class="sec" id="flow"><span class="idx">01</span><h2>이번 주 지배적 흐름</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">일간 리포트 <b>No.144–No.150</b>을 다시 읽어 여러 날에 걸친 변화만 골랐습니다. 새로 검색하지 않았습니다.</p>\n'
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
 +trow('T1','서든어택','해상도 반발 · 무응답 9일','↓')+trow('T2','워독스 WARDOGS','휴무 첫 주 · 접속 하락','↓')+trow('T3','HUNGER','출시 · 첫날 1만 3천 명','↑')
 +trow('T4','The Brave Few','첫날 39% → 50%','↑')+trow('T5','Counter-Strike 2','메이저 Stage 3 이변','↑')+trow('T6','배틀필드 6','접속 하락 · 규칙 개편 예고','→')
 +'</tbody>\n</table></div>\n')
# launch rows reused from daily tables
def lrows(d):
    s=DAY(d); L=s[s.find('id="launch"'):s.find('id="trend"')]
    return {re.sub(r'<[^>]+>','',re.search(r'<span class="g-name">(.*?)<em>',r,re.S).group(1)).strip():r for r in re.findall(r'<tr[^>]*>\n<td class="g">.*?</tr>',L,re.S)}
def pick(d,name,sig):
    r=lrows(d)[name]
    return re.sub(r'<td class="sig">.*?</td>',f'<td class="sig">{sig}</td>',r,flags=re.S)
rows=[pick('2026-12-04','The Brave Few','평가 <b>82개</b>·39%(12/1) → <b>259개</b>·<b>50%</b>(12/4) · 접속 258명 → <b>101명</b>'),
 pick('2026-12-04','더 라스트 스쿼드','평가 <b>7개</b>(12/4) · 접속 <b>5명</b> · 위시리스트 90% 이상 해외(12/1 판)'),
 pick('2026-12-04','HUNGER','루리웹 신설 <b>4위</b>(12/3) · 첫날 접속 <b>13,398명</b> · 평가 708개 중 <b>76%</b>'),
 pick('2026-12-04','Cronos: Lazarus','평가 <b>63개</b>·79%(12/4) · IGDB와 <b>1일</b> 차이'),
 pick('2026-12-04','신더시티','알파 2차 12/5~7(KST) · 루리웹 신설 상위 14개 밖(12/7 확인)'),
 pick('2026-12-04','Guns of Eschaton','루리웹 신설 <b>2위</b>를 주 내내 유지 · 12/9 출시'),
 pick('2026-12-04','DERELIKT','평가 <b>411개</b>·85%(12/4) · 접속 50명 안팎')]
launch=('<div class="sec" id="newgames"><span class="idx">03</span><h2>이번 주 신작 출시·발표</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">일간 05 표를 주 단위로 합쳤습니다. 날짜와 링크는 일간 판에서 확인된 값만 옮겼고, 12/5·12/6 사후판 수치는 증감에 쓰지 않았습니다.</p>\n'
 '<div class="tablewrap launch"><table>\n<colgroup><col class="c-g"><col class="c-s"><col class="c-d"><col class="c-m"><col class="c-sig"><col class="c-l"></colgroup>\n'
 '<thead><tr><th>게임</th><th>상태</th><th>날짜</th><th>개발 · 배급</th><th>관심 신호</th><th>링크</th></tr></thead>\n<tbody>\n'+'\n'.join(rows)+'\n</tbody>\n</table></div>\n')
rep=('<div class="sec" id="repeat"><span class="idx">04</span><h2>반복 관찰</h2><span class="rule"></span></div>\n'
 +''.join(f'<article class="risk plain">\n<div class="lvl">{B[f"R{i}-lvl"]}</div>\n<h3>{B[f"R{i}-h3"]}</h3>\n<div class="row"><span class="k">관찰</span><span>{B[f"R{i}-관찰"]}</span></div>\n</article>\n' for i in (1,2,3)))
def li(s,txt,win):
    cls={'on':'진행','start':'시작','end':'종료'}[s]
    return f'<li><span class="s {s}">{cls}</span><span class="t">{txt}<span class="win">{win}</span></span></li>'
groups=[('12.07 월',True,[('end','<b>신더시티 클로즈 알파</b> 마지막 세션이 끝납니다','07~11시 KST')]),
 ('12.08 화',True,[('start','<b>오버워치 시즌 6</b> 허드슨과 열립니다','PT 기준'),('start','<b>배틀필드 6 Frozen Aces</b> 예고됐습니다','플래툰은 연기'),('end','<b>오버워치 군림 이벤트</b> 끝납니다','패치노트')]),
 ('12.09 수',False,[('start','<b>Guns of Eschaton</b> 스팀에 나옵니다','상점 12/9'),('end','<b>오버워치 달빛 품은 꽃 신령</b> 끝납니다','09시')]),
 ('12.10 목',False,[('start','<b>CS2 메이저 플레이오프</b> 시작됩니다','~12/13'),('start','<b>워프레임: 타우</b> 업데이트가 열립니다','전 플랫폼'),('start','<b>배그 업데이트 44.2</b> 콘솔에 적용됩니다','10:00~18:00')]),
 ('12.11 금',False,[('start','<b>The Game Awards 2026</b> 열립니다','현지 12/10 LA'),('end','<b>마블 라이벌즈 2주년</b> 끝납니다','11시')]),
 ('12.13 일',False,[('end','<b>CS2 메이저 결승</b> 열립니다','5판 3선승')])]
tot=sum(len(g[2]) for g in groups)
nxt=('<div class="sec" id="next"><span class="idx">05</span><h2>다음 주 일정</h2><span class="rule"></span></div>\n<div class="timeline">\n'
 f'<h3>다음 주 일정 {tot}건</h3>\n<p class="hint">12월 7일부터 12월 13일까지입니다. 12/7 판 일정표에서 옮겼고 IGDB 소규모 항목은 뺐습니다.</p>\n'
 +''.join(f'<details class="dgroup"{" open" if op else ""}>\n<summary><span class="dg-d">{d}</span><span class="dg-n">{len(it)}건</span></summary>\n<ol class="tl">'+''.join(li(*x) for x in it)+'</ol>\n</details>\n' for d,op,it in groups)
 +'</div>\n')
act=('<div class="sec" id="action"><span class="idx">06</span><h2>CM 액션 제안</h2><span class="rule"></span></div>\n'
 +''.join(f'<article class="act">\n<div class="num">{i}</div>\n<div><h3>{B[f"A{i}-h3"]}</h3>\n<p>{B[f"A{i}-p"]}</p>\n</div>\n</article>\n' for i in (1,2)))
import json
R={x['date']:x for x in json.load(open(ROOT+'/reports.json',encoding='utf-8'))}
WD=['월','화','수','목','금','토','일']
DAYS=['2026-11-30','2026-12-01','2026-12-02','2026-12-03','2026-12-04','2026-12-05','2026-12-06']
items=''.join(f'<li><span class="no">{R[d]["no"]}</span><span class="dt">{d[5:7]}.{d[8:]} ({WD[i]})</span><span class="hl"><a href="../{d[:7]}/FPS레이더_{d}.html">{R[d]["title"]}</a></span></li>\n' for i,d in enumerate(DAYS))
dig=('<div class="sec" id="digest"><span class="idx">07</span><h2>날짜별 다이제스트</h2><span class="rule"></span></div>\n<div class="digest">\n<ol class="dg">\n'+items+'</ol>\n</div>\n')
cv=[('재료','수치는 일간 7편에서 가져왔고 새 검색은 하지 않았습니다.'),('사후','12/5·12/6 판은 자동 작업이 빠져 12/7에 사후 작성했습니다. 그 두 날 수치는 증감에 쓰지 않았습니다.'),
    ('측정','접속자는 매일 07시대 스팀 Web API 한 번 값이라 요일 효과가 섞였습니다.'),('표본','토론 수치는 날마다 연 목록 첫 페이지 상위 글에서 셌습니다.'),
    ('공백','아카라이브는 이번 주도 열지 못했고 CFS 그랜드 파이널 결과도 확인하지 못했습니다.')]
caveat='<div class="caveat">\n<span class="k">유의사항</span>\n'+''.join(f'<span class="crow"><b class="ck">{k}</b><span>{x}</span></span>' for k,x in cv)+'\n</div>\n'
lab={'2026-11-30':'반발 나흘째와 배그 정책 적용','2026-12-01':'워독스 휴무 시작','2026-12-02':'폭파모드와 허드슨 발표','2026-12-03':'워독스 3만 7천 명대','2026-12-04':'HUNGER 첫날 1만 3천 명','2026-12-05':'FUT·FURIA 3-0 (사후)','2026-12-06':'Falcons 탈락 (사후)'}
src=('<details class="sources" id="sources" open>\n<summary>출처 링크 7건</summary>\n<div class="body">\n<ul>\n'
 +''.join(f'<li><b>{R[d]["no"]} · {d[5:7]}.{d[8:]}</b><a href="../{d[:7]}/FPS레이더_{d}.html">{lab[d]}</a></li>\n' for d in DAYS)
 +'</ul>\n<div class="colophon">\n<b>FPS 이벤트 동향 레이더 · 주간판</b> · 라이온하트 · 자동 생성 리포트 · 2026-W49<br>\n모니터링: 루리웹 · 인벤 · 아카라이브 · 스팀 커뮤니티 · 해외 전문지 (국내+글로벌 병행)\n</div>\n</div>\n</details>\n</div>\n')
html=head+mast+lead+kpis+flow+temp+launch+rep+nxt+act+dig+caveat+src+tail
open(OUT,'w',encoding='utf-8').write(html); print('ok',len(html),tot)
