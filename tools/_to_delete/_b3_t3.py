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
    ('신선','인벤 오버워치 목록에 12/3 새벽 글이 한 건도 없습니다.','?p=1로 불렀어도 전날 밤 스냅샷일 가능성이 있습니다.'),
    ('점검','서든어택 홈페이지가 09:30까지 닫혀 GM 글 수치는 전날 값입니다.','오늘 판의 서든어택 증감은 계산하지 않았습니다.'),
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
