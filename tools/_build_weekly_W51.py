# -*- coding: utf-8 -*-
import re, os
ROOT='/home/claude/w/fps-radar'
W=open(ROOT+'/reports/weekly/FPS레이더_주간_2026-W50.html',encoding='utf-8').read()
OUT=ROOT+'/reports/weekly/FPS레이더_주간_2026-W51.html'
head=W[:W.find('<body')]; tail=W[W.find('</main>'):]
head=re.sub(r'<title>.*?</title>','<title>주간 FPS·슈터 레이더 · 2026-W51 (12.14–12.20)</title>',head)
mast=W[W.find('<body'):W.find('<div class="wrap">')+len('<div class="wrap">')]+'\n'
mast=mast.replace('2026-W50','2026-W51').replace('12/7(월) – 12/13(일)','12/14(월) – 12/20(일)').replace('No.151 – No.157','No.158 – No.164')
def blocks(p):
    t=open(os.path.expanduser(p),encoding='utf-8').read()
    return {m.group(1):m.group(2).strip() for m in re.finditer(r'===(.+?)===\n(.*?)(?=\n===|\Z)',t,re.S)}
B={}
for i in range(1,5): B.update(blocks(f'/home/claude/w/p/out_w{i}.txt'))
LB='<span class="lb"></span>'
DAY=lambda d: open(ROOT+f'/reports/{d[:7]}/FPS레이더_{d}.html',encoding='utf-8').read()
lead=f'<p class="lead">{B["lead"]}</p>\n'
kpis=('<div class="kpis" id="summary">\n'
 '<div class="kpi"><div class="lbl">다룬 날</div><div class="big">7일</div><div class="sub">일간 <b>No.158</b>–<b>No.164</b>이며 12/14 판만 15시대에 늦게 돌았습니다</div></div>\n'
 '<div class="kpi risk"><div class="lbl">High Roller 중단</div><div class="big">8일 만에 복구</div><div class="sub">12/10에 빠졌다가 <b>12/18 05:43</b>에 다시 열렸습니다</div></div>\n'
 '<div class="kpi"><div class="lbl">Standard Procedures 평가</div><div class="big">250개 → 2,989개</div><div class="sub">12/15부터 12/20까지 긍정은 <b>93%</b>를 지켰습니다</div></div>\n'
 '<div class="kpi"><div class="lbl">아크 레이더스 07시대 접속</div><div class="big">43,718명</div><div class="sub">12/20 값이며 12/18은 <b>34,779명</b>입니다</div></div>\n</div>\n')
flow=('<div class="sec" id="flow"><span class="idx">01</span><h2>이번 주 지배적 흐름</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">일간 리포트 <b>No.158–No.164</b>를 다시 읽어 여러 날에 걸친 변화만 골랐습니다. 새로 검색하지 않았습니다.</p>\n'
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
 +trow('T1','오버워치2','6대6 30% · 12/18 조정','↑')+trow('T2','배틀필드 6','High Roller 복구 · 연휴 침묵','↓')+trow('T3','아크 레이더스','휴전 PvE · 주말 접속 증가','↑')
 +trow('T4','워독스 WARDOGS','휴무 3주째 · 치트 글','→')+trow('T5','서든어택','PlayConnect · 결승','→')+trow('T6','Standard Procedures','평가 250개 → 2,989개','↑')
 +'</tbody>\n</table></div>\n')
# launch rows reused from daily tables
def lrows(d):
    s=DAY(d); L=s[s.find('id="launch"'):s.find('id="trend"')]
    return {re.sub(r'<[^>]+>','',re.search(r'<span class="g-name">(.*?)<em>',r,re.S).group(1)).strip():r for r in re.findall(r'<tr[^>]*>\n<td class="g">.*?</tr>',L,re.S)}
def pick(d,name,sig):
    r=lrows(d)[name]
    return re.sub(r'<td class="sig">.*?</td>',f'<td class="sig">{sig}</td>',r,flags=re.S)
rows=[pick('2026-12-20','HUNGER','평가 <b>4,274개</b>·71%(12/14) → <b>5,018개</b>·<b>69%</b>(12/20) · 접속 9,003명(12/20)'),
 pick('2026-12-20','Standard Procedures','평가 <b>250개</b>(12/15) → <b>2,989개</b>(12/20) · 긍정 <b>93%</b> 유지 · 접속 3,262명 → 6,659명'),
 pick('2026-12-20','Meat Engine','평가 5개(12/17) → <b>19개</b>·<b>89%</b>(12/20) · 접속 13명 → 6명'),
 pick('2026-12-16','Halo: Campaign Evolved','12/15 Firefight 무료 업데이트 · 접속 203명 → <b>722명</b>(12/16) → 594명(12/17)'),
 pick('2026-12-17','할로우시티','12/17 출시일 확정 · 체험판 평가 <b>57개</b> 중 <b>98%</b> · 루리웹 조회 3,097회'),
 pick('2026-12-17','Marathon 무료 스타터 에디션','12/17 발표 · 무료 주간 최고 <b>47,370명</b> → 12/17 <b>14,823명</b>'),
 pick('2026-12-18','Squadron 42','출시일 공개 · 루리웹 조회 <b>2,094회</b> · 댓글 23개')]
launch=('<div class="sec" id="newgames"><span class="idx">03</span><h2>이번 주 신작 출시·발표</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">일간 05 표를 주 단위로 합쳤습니다. 날짜와 링크는 일간 판에서 확인된 값만 옮겼고, 12/14 판 수치는 15시대 값이라 07시대 값과 바로 견주지 않았습니다.</p>\n'
 '<div class="tablewrap launch"><table>\n<colgroup><col class="c-g"><col class="c-s"><col class="c-d"><col class="c-m"><col class="c-sig"><col class="c-l"></colgroup>\n'
 '<thead><tr><th>게임</th><th>상태</th><th>날짜</th><th>개발 · 배급</th><th>관심 신호</th><th>링크</th></tr></thead>\n<tbody>\n'+'\n'.join(rows)+'\n</tbody>\n</table></div>\n')
rep=('<div class="sec" id="repeat"><span class="idx">04</span><h2>반복 관찰</h2><span class="rule"></span></div>\n'
 +''.join(f'<article class="risk plain">\n<div class="lvl">{B[f"R{i}-lvl"]}</div>\n<h3>{B[f"R{i}-h3"]}</h3>\n<div class="row"><span class="k">관찰</span><span>{B[f"R{i}-관찰"]}</span></div>\n</article>\n' for i in (1,2,3)))
def li(s,txt,win):
    cls={'on':'진행','start':'시작','end':'종료'}[s]
    return f'<li><span class="s {s}">{cls}</span><span class="t">{txt}<span class="win">{win}</span></span></li>'
groups=[('12.21 월',True,[('start','<b>넥슨&삼성 PlayConnect CBT</b> 오늘 열립니다','~1/20'),('on','<b>워독스 개발진 휴무</b> 21일째입니다','12월 한 달')]),
 ('12.22 화',True,[('start','<b>배틀필드 6 Tis the Battle Season</b> 12일 동안 열립니다','~1/4')]),
 ('12.23 수',False,[('start','<b>서든어택 정기점검</b>에서 Breaker Eon 사거리를 고칩니다','다이너마트 종료'),('start','<b>오버워치 즐거운 연말</b> 이벤트가 열립니다','~1/5')]),
 ('12.24 목',False,[('end','<b>THE FINALS Jingle Blast</b> 끝납니다','6대6 공중전')])]
tot=sum(len(g[2]) for g in groups)
nxt=('<div class="sec" id="next"><span class="idx">05</span><h2>다음 주 일정</h2><span class="rule"></span></div>\n<div class="timeline">\n'
 f'<h3>다음 주 일정 {tot}건</h3>\n<p class="hint">12월 21일부터 12월 27일까지입니다. 12/21 판 일정표에서 옮겼고 IGDB 소규모 항목은 뺐습니다.</p>\n'
 +''.join(f'<details class="dgroup"{" open" if op else ""}>\n<summary><span class="dg-d">{d}</span><span class="dg-n">{len(it)}건</span></summary>\n<ol class="tl">'+''.join(li(*x) for x in it)+'</ol>\n</details>\n' for d,op,it in groups)
 +'</div>\n')
act=('<div class="sec" id="action"><span class="idx">06</span><h2>CM 액션 제안</h2><span class="rule"></span></div>\n'
 +''.join(f'<article class="act">\n<div class="num">{i}</div>\n<div><h3>{B[f"A{i}-h3"]}</h3>\n<p>{B[f"A{i}-p"]}</p>\n</div>\n</article>\n' for i in (1,2)))
import json
R={x['date']:x for x in json.load(open(ROOT+'/reports.json',encoding='utf-8'))}
WD=['월','화','수','목','금','토','일']
DAYS=['2026-12-14','2026-12-15','2026-12-16','2026-12-17','2026-12-18','2026-12-19','2026-12-20']
items=''.join(f'<li><span class="no">{R[d]["no"]}</span><span class="dt">{d[5:7]}.{d[8:]} ({WD[i]})</span><span class="hl"><a href="../{d[:7]}/FPS레이더_{d}.html">{R[d]["title"]}</a></span></li>\n' for i,d in enumerate(DAYS))
dig=('<div class="sec" id="digest"><span class="idx">07</span><h2>날짜별 다이제스트</h2><span class="rule"></span></div>\n<div class="digest">\n<ol class="dg">\n'+items+'</ol>\n</div>\n')
cv=[('재료','수치는 일간 7편에서 가져왔고 새 검색은 하지 않았습니다. 다음 주 일정만 12/21 판에서 옮겼습니다.'),('지연','12/14 판은 15:10에 늦게 실행돼 접속 수치를 다른 날과 견주지 않았습니다.'),
    ('측정','접속자는 하루 한 번 잰 값이라 주말 효과가 섞일 수 있습니다.'),('정정','12/19 판의 오버워치 6대6 패치 미준비 문구는 12/20 판에서 바로잡았습니다.'),
    ('공백','서든어택 결승 결과는 이번 주에도 확인하지 못했습니다. 아카라이브는 12/15에만 열었습니다.')]
caveat='<div class="caveat">\n<span class="k">유의사항</span>\n'+''.join(f'<span class="crow"><b class="ck">{k}</b><span>{x}</span></span>' for k,x in cv)+'\n</div>\n'
lab={'2026-12-14':'PlayConnect 채팅 연동','2026-12-15':'마라톤 무료 주간 종료','2026-12-16':'오버워치 DDoS','2026-12-17':'세 게임 제재 수치 공개','2026-12-18':'High Roller 복구','2026-12-19':'배틀필드 6 연휴 공지','2026-12-20':'아크 치트 글 쏠림'}
src=('<details class="sources" id="sources" open>\n<summary>출처 링크 7건</summary>\n<div class="body">\n<ul>\n'
 +''.join(f'<li><b>{R[d]["no"]} · {d[5:7]}.{d[8:]}</b><a href="../{d[:7]}/FPS레이더_{d}.html">{lab[d]}</a></li>\n' for d in DAYS)
 +'</ul>\n<div class="colophon">\n<b>FPS 이벤트 동향 레이더 · 주간판</b> · 라이온하트 · 자동 생성 리포트 · 2026-W51<br>\n모니터링: 루리웹 · 인벤 · 아카라이브 · 스팀 커뮤니티 · 해외 전문지 (국내+글로벌 병행)\n</div>\n</div>\n</details>\n</div>\n')
html=head+mast+lead+kpis+flow+temp+launch+rep+nxt+act+dig+caveat+src+tail
open(OUT,'w',encoding='utf-8').write(html); print('ok',len(html),tot)
