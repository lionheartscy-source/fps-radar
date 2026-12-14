# -*- coding: utf-8 -*-
import re, os
ROOT='/home/claude/w/fps-radar'
W=open(ROOT+'/reports/weekly/FPS레이더_주간_2026-W49.html',encoding='utf-8').read()
OUT=ROOT+'/reports/weekly/FPS레이더_주간_2026-W50.html'
head=W[:W.find('<body')]; tail=W[W.find('</main>'):]
head=re.sub(r'<title>.*?</title>','<title>주간 FPS·슈터 레이더 · 2026-W50 (12.07–12.13)</title>',head)
mast=W[W.find('<body'):W.find('<div class="wrap">')+len('<div class="wrap">')]+'\n'
mast=mast.replace('2026-W49','2026-W50').replace('11/30(월) – 12/6(일)','12/7(월) – 12/13(일)').replace('No.144 – No.150','No.151 – No.157')
def blocks(p):
    t=open(os.path.expanduser(p),encoding='utf-8').read()
    return {m.group(1):m.group(2).strip() for m in re.finditer(r'===(.+?)===\n(.*?)(?=\n===|\Z)',t,re.S)}
B={}
for i in range(1,5): B.update(blocks(f'/home/claude/w/p/out_w{i}.txt'))
LB='<span class="lb"></span>'
DAY=lambda d: open(ROOT+f'/reports/{d[:7]}/FPS레이더_{d}.html',encoding='utf-8').read()
lead=f'<p class="lead">{B["lead"]}</p>\n'
kpis=('<div class="kpis" id="summary">\n'
 '<div class="kpi warn"><div class="lbl">다룬 날</div><div class="big">7일 · 사후 2일</div><div class="sub">일간 <b>No.151</b>–<b>No.157</b> 중 12/12·12/13은 12/14에 사후 작성했습니다</div></div>\n'
 '<div class="kpi risk"><div class="lbl">High Roller 중단</div><div class="big">12/10부터 무기한</div><div class="sub">12/12 공지는 <b>완전 수정 전까지</b> 오프라인이라고 밝혔습니다</div></div>\n'
 '<div class="kpi"><div class="lbl">오버워치 시즌 6 개막 접속</div><div class="big">65,290명</div><div class="sub">12/9 값이며 12/11 07:35는 <b>53,476명</b>입니다</div></div>\n'
 '<div class="kpi"><div class="lbl">아크 휴전 첫날 접속</div><div class="big">45,651명</div><div class="sub">12/9 값으로 전날보다 <b>38%</b> 늘었습니다</div></div>\n</div>\n')
flow=('<div class="sec" id="flow"><span class="idx">01</span><h2>이번 주 지배적 흐름</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">일간 리포트 <b>No.151–No.157</b>을 다시 읽어 여러 날에 걸친 변화만 골랐습니다. 새로 검색하지 않았습니다.</p>\n'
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
 +trow('T1','오버워치2','시즌 6 개막 · 오류·제재 불만','↑')+trow('T2','배틀필드 6','High Roller 무기한 중단','↓')+trow('T3','아크 레이더스','휴전 PvE · 접속 38% 증가','↑')
 +trow('T4','워독스 WARDOGS','휴무 2주째 · 치트 글','↓')+trow('T5','서든어택','파이널시즌 · 공지 문제','→')+trow('T6','HUNGER','긍정률 74% → 73%','↓')
 +'</tbody>\n</table></div>\n')
# launch rows reused from daily tables
def lrows(d):
    s=DAY(d); L=s[s.find('id="launch"'):s.find('id="trend"')]
    return {re.sub(r'<[^>]+>','',re.search(r'<span class="g-name">(.*?)<em>',r,re.S).group(1)).strip():r for r in re.findall(r'<tr[^>]*>\n<td class="g">.*?</tr>',L,re.S)}
def pick(d,name,sig):
    r=lrows(d)[name]
    return re.sub(r'<td class="sig">.*?</td>',f'<td class="sig">{sig}</td>',r,flags=re.S)
rows=[pick('2026-12-14','HUNGER','평가 <b>2,562개</b>·74%(12/7) → <b>3,656개</b>·<b>73%</b>(12/11) · 루리웹 신설 <b>4위</b>'),
 pick('2026-12-14','Guns of Eschaton','루리웹 신설 <b>1위</b>(12/9) → 2위 · 평가 287개·77%(12/10) → <b>385개</b>·<b>79%</b>(12/11)'),
 pick('2026-12-11','Gunfire Reborn - Lunar Melody','DLC 평가 <b>70개</b> 중 <b>78%</b>(12/11) · IGDB와 날짜 일치'),
 pick('2026-12-14','Marathon · Symbiosis','12/8~9 최고 <b>50,538명</b>(SteamDB 인용 기사) · 12/7 <b>4,385명</b>'),
 pick('2026-12-14','Halo: Campaign Evolved','Halo Fest(12/12~13)에서 영상 공개 · <b>12/15</b> 무료 업데이트'),
 pick('2026-12-14','마블 라이벌즈 시즌 12','시즌 11.5 <b>12/11</b> 개막 다음 시즌 예고 · 닥터 둠'),
 pick('2026-12-14','The Game Awards 2026 결과','날짜가 나온 슈터 <b>4종</b>(2/4·2/16·4/7·5/27) · 시기만 나온 작품 <b>3종</b>')]
launch=('<div class="sec" id="newgames"><span class="idx">03</span><h2>이번 주 신작 출시·발표</h2><span class="rule"></span></div>\n'
 '<p class="sub-lead">일간 05 표를 주 단위로 합쳤습니다. 날짜와 링크는 일간 판에서 확인된 값만 옮겼고, 12/12·12/13 사후판 수치는 증감에 쓰지 않았습니다.</p>\n'
 '<div class="tablewrap launch"><table>\n<colgroup><col class="c-g"><col class="c-s"><col class="c-d"><col class="c-m"><col class="c-sig"><col class="c-l"></colgroup>\n'
 '<thead><tr><th>게임</th><th>상태</th><th>날짜</th><th>개발 · 배급</th><th>관심 신호</th><th>링크</th></tr></thead>\n<tbody>\n'+'\n'.join(rows)+'\n</tbody>\n</table></div>\n')
rep=('<div class="sec" id="repeat"><span class="idx">04</span><h2>반복 관찰</h2><span class="rule"></span></div>\n'
 +''.join(f'<article class="risk plain">\n<div class="lvl">{B[f"R{i}-lvl"]}</div>\n<h3>{B[f"R{i}-h3"]}</h3>\n<div class="row"><span class="k">관찰</span><span>{B[f"R{i}-관찰"]}</span></div>\n</article>\n' for i in (1,2,3)))
def li(s,txt,win):
    cls={'on':'진행','start':'시작','end':'종료'}[s]
    return f'<li><span class="s {s}">{cls}</span><span class="t">{txt}<span class="win">{win}</span></span></li>'
groups=[('12.14 월',True,[('start','<b>넥슨&삼성 PlayConnect</b> 사전 안내가 올라왔습니다','CBT 12/21~1/20'),('on','<b>배틀필드 6 High Roller</b> 추가 변경이 예고됐습니다','다음 주 초')]),
 ('12.15 화',True,[('start','<b>헤일로 캠페인 에볼브드 Firefight</b> 무료로 열립니다','4인 PvE'),('end','<b>마라톤 무료 주간</b> 끝납니다','Symbiosis')]),
 ('12.17 목',False,[('start','<b>마블 라이벌즈 Doomsday 모드</b> 열립니다','UTC 기준'),('end','<b>서든어택 NMIXX 스페셜·겨울 빙고</b> 끝납니다','점검 전')]),
 ('12.19 토',False,[('start','<b>서든어택 챔피언십 결승</b> 쇼케이스와 함께 열립니다','잠실 DN 콜로세움')])]
tot=sum(len(g[2]) for g in groups)
nxt=('<div class="sec" id="next"><span class="idx">05</span><h2>다음 주 일정</h2><span class="rule"></span></div>\n<div class="timeline">\n'
 f'<h3>다음 주 일정 {tot}건</h3>\n<p class="hint">12월 14일부터 12월 20일까지입니다. 12/14 판 일정표에서 옮겼고 IGDB 소규모 항목은 뺐습니다.</p>\n'
 +''.join(f'<details class="dgroup"{" open" if op else ""}>\n<summary><span class="dg-d">{d}</span><span class="dg-n">{len(it)}건</span></summary>\n<ol class="tl">'+''.join(li(*x) for x in it)+'</ol>\n</details>\n' for d,op,it in groups)
 +'</div>\n')
act=('<div class="sec" id="action"><span class="idx">06</span><h2>CM 액션 제안</h2><span class="rule"></span></div>\n'
 +''.join(f'<article class="act">\n<div class="num">{i}</div>\n<div><h3>{B[f"A{i}-h3"]}</h3>\n<p>{B[f"A{i}-p"]}</p>\n</div>\n</article>\n' for i in (1,2)))
import json
R={x['date']:x for x in json.load(open(ROOT+'/reports.json',encoding='utf-8'))}
WD=['월','화','수','목','금','토','일']
DAYS=['2026-12-07','2026-12-08','2026-12-09','2026-12-10','2026-12-11','2026-12-12','2026-12-13']
items=''.join(f'<li><span class="no">{R[d]["no"]}</span><span class="dt">{d[5:7]}.{d[8:]} ({WD[i]})</span><span class="hl"><a href="../{d[:7]}/FPS레이더_{d}.html">{R[d]["title"]}</a></span></li>\n' for i,d in enumerate(DAYS))
dig=('<div class="sec" id="digest"><span class="idx">07</span><h2>날짜별 다이제스트</h2><span class="rule"></span></div>\n<div class="digest">\n<ol class="dg">\n'+items+'</ol>\n</div>\n')
cv=[('재료','수치는 일간 7편에서 가져왔고 새 검색은 하지 않았습니다.'),('사후','12/12·12/13 판은 자동 작업이 빠져 12/14에 사후 작성했습니다. 그 두 날 수치는 증감에 쓰지 않았습니다.'),
    ('측정','접속자는 하루 한 번 잰 값입니다. 12/7과 12/10은 잰 시각이 달랐습니다.'),('표본','토론 수치는 날마다 연 목록 첫 페이지 상위 글에서 셌습니다.'),
    ('공백','아카라이브는 이번 주도 열지 못했습니다. 오버워치 설치 오류 공식 안내도 보이지 않았습니다.')]
caveat='<div class="caveat">\n<span class="k">유의사항</span>\n'+''.join(f'<span class="crow"><b class="ck">{k}</b><span>{x}</span></span>' for k,x in cv)+'\n</div>\n'
lab={'2026-12-07':'T1 월드 파이널 우승','2026-12-08':'시즌 6·Frozen Aces 하루 전','2026-12-09':'시즌 6 개막 접속 65,290명','2026-12-10':'High Roller 매칭 제외','2026-12-11':'시즌 6 설치 오류 핫벤 5위','2026-12-12':'TGA 2027 슈터 일정 (사후)','2026-12-13':'봇 아이콘 반발 (사후)'}
src=('<details class="sources" id="sources" open>\n<summary>출처 링크 7건</summary>\n<div class="body">\n<ul>\n'
 +''.join(f'<li><b>{R[d]["no"]} · {d[5:7]}.{d[8:]}</b><a href="../{d[:7]}/FPS레이더_{d}.html">{lab[d]}</a></li>\n' for d in DAYS)
 +'</ul>\n<div class="colophon">\n<b>FPS 이벤트 동향 레이더 · 주간판</b> · 라이온하트 · 자동 생성 리포트 · 2026-W50<br>\n모니터링: 루리웹 · 인벤 · 아카라이브 · 스팀 커뮤니티 · 해외 전문지 (국내+글로벌 병행)\n</div>\n</div>\n</details>\n</div>\n')
html=head+mast+lead+kpis+flow+temp+launch+rep+nxt+act+dig+caveat+src+tail
open(OUT,'w',encoding='utf-8').write(html); print('ok',len(html),tot)
