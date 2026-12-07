# -*- coding: utf-8 -*-
import re, os, sys, json
ROOT='/home/claude/w/fps-radar'; W=ROOT+'/w'; OUTDIR=ROOT+'/reports/2026-12'
PREV=ROOT+'/reports/2026-12/FPS레이더_2026-12-07.html'
P=open(PREV,encoding='utf-8').read()
HEAD0=P[:P.find('<body')]
TAIL=P[P.find('</main>'):]
MAST0=P[P.find('<body'):P.find('<div class="wrap">')+len('<div class="wrap">')]+'\n'
exec(open(W+'/core2.py',encoding='utf-8').read())
SRC=json.load(open(W+'/srcs.json',encoding='utf-8'))
SRCMAP={'03-1':'ow','03-2':'sa','03-3':'pubg','04-1':'wd','04-2':'hg','04-3':'arc','04-4':'bf'}
def blocks(d):
    out={}
    for x in 'ABCDE':
        t=open(f'{W}/o{x}.txt',encoding='utf-8').read()
        for m in re.finditer(r'===(.+?)===\n(.*?)(?=\n===|\Z)',t,re.S):
            out[m.group(1).strip()]=m.group(2).strip()
    for k,v in SRCMAP.items(): out[k+'-반응']=out[k+'-반응']+SRC[v]
    return out
FS='https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/'
IMG.update({'PUBG':FS+'578080/841ea38bc58cabb70aef65365cf50bc2d79329d9/header.jpg?t=1786493086',
 'ARC':ST+'1808500/0e7ed146ffe377075b3ff5dd8bd930fb6e86a97a/capsule_616x353_alt_assets_10.jpg?t=1795511323',
 'GR':ST+'5301730/3ad72f2b0cf58883fba7d2c9cb6b91c7f8febdb7/capsule_616x353.jpg?t=1796634451',
 'BFW':ST+'4653750/01164ac838c4305df20612eb3eddf57dd85cb893/capsule_616x353.jpg?t=1796052452'})
NAME.update({'PUBG':('PUBG','PUBG: BATTLEGROUNDS'),'ARC':('ARC','ARC RAIDERS'),'GR':('GR','GUNFIRE REBORN'),'TGA':('TGA','THE GAME AWARDS 2026')})
SC='https://steamcommunity.com/app/'
IV='https://www.inven.co.kr/board/overwatch/4538/'
OWG='https://www.gosugamers.net/entertainment/news/79555-overwatch-confirms-hero-55-hudson-reveal-roadmap-launches-with-season-6-next-week'
ARCM='https://massivelyop.com/2026/12/01/arc-raiders-permanently-brings-pve-back-december-8-as-a-lower-tension-option-between-pvpve-sessions'
BFG='https://en.gamegpu.com/news/igry/finalnaya-faza-pyatogo-sezona-battlefield-6-pod-nazvaniem-frozen-aces-vyjdet-8-dekabrya'
GEM='https://www.gematsu.com/2026/10/guns-of-eschaton-launches-december-8'
TGAU='https://thegameawards.com/news/tga-returns-december-10-2026'
MRT='https://news.instant-gaming.com/en/articles/23395-marvel-rivals-teases-its-appearance-at-the-game-awards-2026'
PUBGN='https://www.gamevu.co.kr/news/articleView.html?idxno=62749'
CS2R='https://www.gosugamers.net/counterstrike/news/79571-nip-navi-and-team-spirit-are-the-final-teams-to-qualify-for-the-cs2-singapore-major-playoffs'
SAGM='https://sa.nexon.com/InfoCenter/gmstory/view.aspx?n4ArticleSN=475'
SARW='https://sa.nexon.com/news/notice/view.aspx?ArticleSN=150566'
SAAI='https://sa.nexon.com/news/notice_ai/view.aspx?n4ArticleSN=1146'
SALIST='https://sa.nexon.com/news/notice/list.aspx'
C9='https://esports.gg/news/valorant/cloud9-exits-valorant-releases-roster/'
PCM=lambda u,l: lk(u,'pc',l)
SVG['pad']='<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><rect x="1.2" y="4.6" width="13.6" height="7.4" rx="3.7"/><path d="M4.4 7v2.6M3.1 8.3h2.6M10.7 7.7h.01M12.4 9.4h.01"/></svg>'
SVG['home']='<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M2 7.1 8 2.3l6 4.8v6.2a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1z"/><path d="M6.3 14.3V9.7h3.4v4.6"/></svg>'

C=dict(d='0508',date='2026-12-08',kdate='2026년 12월 8일 (화)',cover='커버기간: 12/7(월) 12시대 – 12/8(화) 07시대',collect='스팀·웹 07시대 수집',mmdd='12/8',no='No.152',
notice=('신선도','<b>이번 실행은 07:33에 시작해 스팀·인벤·루리웹·서든어택 홈페이지를 07:34~07:40에 열었습니다.</b>','인벤 오버워치 목록은 ?p=1로 불러 05:58 글까지 보였습니다.','접속 비교는 같은 시각대인 12/4(금) 07시대 값과 했습니다.'),
kpis=[('','진행 중 시즌·이벤트','9건',f'{a(OWG,"오버워치 시즌 6")}<span class="sep">·</span>{a(BFG,"Frozen Aces")}<span class="sep">·</span>{a(ARCM,"아크 휴전")}'),
 ('risk','논란·리스크 신호','워독스에 지역 차단 요구 글이 붙었습니다','휴무 <b>8일째</b>입니다. <a href="#risk">상세 보기</a>'),
 ('','신작 반응','HUNGER 평가가 2,801개로 늘었습니다',f'긍정은 <b>73%</b>입니다. {a(store(1752080),"상점")}'),
 ('','국내 포커스','"T1우승" 글이 713회 읽혔습니다',f'전날 낮 <b>381회</b>에서 늘었습니다. {a(IV+"5942308","인벤")}')],
groups=[
 ('12.08 화',True,True,[('start','<b>오버워치 시즌 6 그림자 추적</b> 허드슨과 열립니다','PT 기준'),('start','<b>배틀필드 6 Frozen Aces</b> 나옵니다','High Roller 작전'),('start','<b>아크 레이더스 휴전 모드</b> 상시로 돌아옵니다','PvE 맵 조건'),('start','<b>Gunfire Reborn DLC</b> Lunar Melody가 나옵니다','스팀 12/8'),('end','<b>오버워치 군림 이벤트</b> 끝납니다','시즌 교체'),('on','<b>HUNGER</b> 출시 6일째입니다','앞서 해보기'),('on','<b>워독스 개발진 휴무</b> 8일째입니다','12월 한 달'),('on','<b>마블 라이벌즈 2주년</b> 이어집니다','~12/11 11시'),('on','<b>서든어택 NMIXX 스페셜·겨울 빙고</b> 이어집니다','~12/17')]),
 ('12.09 수',False,True,[('end','<b>오버워치 달빛 품은 꽃 신령</b> 09시에 끝납니다','수령 동일'),('start','<b>Guns of Eschaton</b> 국내 스팀에 나옵니다','해외 12/8')]),
 ('12.10 목',False,False,[('start','<b>CS2 메이저 플레이오프</b> 8강이 시작됩니다','~12/13'),('start','<b>워프레임: 타우</b> 업데이트가 열립니다','전 플랫폼'),('start','<b>배그 업데이트 44.2</b> 콘솔에 적용됩니다','점검 뒤')]),
 ('12.11 금',False,False,[('start','<b>The Game Awards 2026</b> 열립니다','마블 라이벌즈 출연 예고'),('end','<b>마블 라이벌즈 2주년</b> 11시에 끝납니다','UTC 02시')]),
 ('12.17 목',False,False,[('end','<b>서든어택 NMIXX 스페셜·겨울 빙고</b> 끝납니다','점검 전')]),
],
heroes=[(OWG,'OW','01','D-day','오버워치2 · 블리자드','시즌 6 그림자 추적, 허드슨과 열립니다'),
 (ARCM,'ARC','02','휴전 복귀','아크 레이더스 · Embark','상시 PvE 복귀 앞두고 토론이 갈렸습니다'),
 (SC+'1867240/discussions/0/573808570136770111/','WD','03','지역 차단','워독스 · Bulkhead','휴무 8일째, 지역 차단 요구 글')],
kr=[('OW','오버워치2','시즌 6 D-day · 블리자드','03-1','12/8(PT)','접속 49,150명','시즌 · 영웅'),
 ('SA','서든어택','반발 12일째 · 넥슨','03-2','11/26~','새 공지 0건','패치 · 여론'),
 ('PUBG','배틀그라운드','업데이트 44.2 · 크래프톤','03-3','PC 12/2','콘솔 12/10','업데이트')],
evkey=[('cm','확인',a(SC+'1867240/discussions/','워독스'),'첫 화면 48건 · 방금 전부터 · 활성 주제 1,908건 · 글 6건 본문'),
 ('cm','확인',a(SC+'1752080/discussions/0/','HUNGER'),'상위 20건 · 방금 전부터 · 활성 주제 631건 · 글 6건 본문'),
 ('cm','확인',a(SC+'1808500/discussions/','아크 레이더스'),'상위 16건 · 방금 전부터 · 활성 주제 1,356건 · 글 5건 본문'),
 ('cm','확인',a(SC+'2807960/discussions/','배틀필드 6'),'상위 22건 · 14분 전부터 · 활성 주제 1,059건 · 글 3건 본문'),
 ('mt','확인','','스팀 Web API 현재 접속자 20종 · 07:35 한 번 · 스팀 상점 13종'),
 ('gl','매체만','','Frozen Aces: GameGPU · 휴전 모드: MassivelyOP'),
 ('na','제외','','CS2·오버워치·The Brave Few 토론은 이번 판에 열지 않았습니다'),
 ('na','축 없음','','발로란트와 서든어택은 스팀 미등록')],
gl=[('WD','워독스 (WARDOGS)','휴무 8일째 · 지역 차단 요구','04-1','12/1~','접속 37,170명','운영 · 여론'),
 ('HG','HUNGER','출시 6일째 · 평가 2,801개','04-2','12/3~','접속 13,186명','출시 · 여론'),
 ('ARC','아크 레이더스','휴전 모드 복귀 · Embark','04-3','12/8','접속 33,134명','모드 · 여론'),
 ('BF6','배틀필드 6','Frozen Aces · 티켓 조정','04-4','12/8','접속 19,124명','시즌 · 여론')],
launch_lead='최근 나온 슈터와 곧 나올 슈터를 한 표에 모읍니다. 괄호 안 월 값은 12/7 12시대, 오늘 값은 07:34~07:40입니다.',
trend=[('GR',[('한국어 94%','t-new'),('오늘 DLC','t-live')],'국내 강세 · 장수 슈터 DLC',' · '.join([a(store(5301730),'Lunar Melody 상점'),a(store(1217060),'Gunfire Reborn 상점')])),
 ('GE',[('루리웹 2위','t-live'),('KR 12/9','t-warn')],'출시 전날 · 해외 12/8',' · '.join([a(GEM,'Gematsu 출시일'),a(store(3734220),'Guns of Eschaton 상점'),a('https://bbs.ruliweb.com/','루리웹 메인 신설 게시판')])),
 ('TGA',[('나흘 7건','t-warn'),('TGA 12/11','t-live')],'이번 주 · 일정',' · '.join([a(MRT,'Instant Gaming 마블 라이벌즈 TGA'),a(TGAU,'TGA 2026 일정'),a(CS2R,'GosuGamers 8강 대진')]))],
risks=('HIGH · 지역 차단 요구','MID · 폰트 반발'),
caveat=[('측정','동시 접속은 스팀 Web API로 07:35에 한 번 잰 값입니다.','같은 시각대인 12/4(금) 07:34 값과 견줬습니다.'),
 ('일정','IGDB 캐시(12/7 09:20)와 상점 날짜를 2건 대조했습니다.','Guns of Eschaton 1건이 하루 어긋나고 Lunar Melody는 같습니다.'),
 ('시각','오버워치 시즌 6은 PT 기준 12/8이라고만 확인했습니다.','한국에서 언제 열리는지는 공지로 보지 못했습니다.'),
 ('전달','워독스 12월 조정 예고는 이용자가 옮긴 글로만 봤습니다.','대표 영상 원본은 직접 열지 않았습니다.'),
 ('주장','워독스 "매판 5~10명" 치터 수는 글쓴이 주장입니다.','개발진 제재 수치는 이번에도 확인하지 못했습니다.'),
 ('미확인','아카라이브와 서든어택 공식 자유게시판은 열지 않았습니다.','배그 반응은 인벤 전체 게시판 한 곳만 봤습니다.')],
sources=[
 ('스팀 토론',[a(SC+'1867240/discussions/0/573808570136770111/','워독스 lock all asians 글'),a(SC+'1867240/discussions/0/573808570136769494/','워독스 Europe·Chinese 글'),a(SC+'1867240/discussions/0/573808570136708535/','워독스 12월 조정 예고 전달 글'),a(SC+'1867240/discussions/0/573808248245905430/','워독스 Ban Wave 글'),a(SC+'1867240/discussions/0/573807613531287915/','워독스 Cheaters won 글'),a(SC+'1867240/discussions/','워독스 토론'),
   a(SC+'1752080/discussions/0/568179071588137673/','HUNGER Eva 글'),a(SC+'1752080/discussions/0/568179071588155601/','HUNGER Extraction Camping 글'),a(SC+'1752080/discussions/0/568179071588113913/','HUNGER 재접속 실패 글'),a(SC+'1752080/discussions/0/','HUNGER 토론'),
   a(SC+'1808500/discussions/0/567053171230417290/','아크 레이더스 19k players 글'),a(SC+'1808500/discussions/0/567053171230444416/','아크 레이더스 ceasefire denial 글'),a(SC+'1808500/discussions/0/567053171230431920/','아크 레이더스 ceasefire breakdown 글'),a(SC+'1808500/discussions/','아크 레이더스 토론'),
   a(SC+'2807960/discussions/0/567052848806918009/','배틀필드 6 BFComms 티켓 조정 글'),a(SC+'2807960/discussions/0/567053171230435605/','배틀필드 6 Seems it\'s over 글'),a(SC+'2807960/discussions/','배틀필드 6 토론')]),
 ('스팀 상점·지표',[a(store(1867240),'워독스 상점'),a(store(1752080),'HUNGER 상점'),a(store(1808500),'아크 레이더스 상점'),a(store(2807960),'배틀필드 6 상점'),a(store(4653750),'The Brave Few 상점'),a(store(3600590),'더 라스트 스쿼드 상점'),a(store(3810510),'DERELIKT 상점'),a(store(4768180),'Cronos: Lazarus 상점'),a(store(5301730),'Lunar Melody 상점'),a(store(1217060),'Gunfire Reborn 상점'),a(store(3734220),'Guns of Eschaton 상점'),a(API,'스팀 Web API 현재 접속자')]),
 ('공식',[a(SAGM,'GM이야기 개선패치 7'),a(SARW,'서든어택 시즌 계급 최종 보상 공지'),a(SAAI,'서든어택 12/7 이용제한 안내'),a(SALIST,'서든어택 공지사항 목록'),a(TGAU,'TGA 2026 일정')]),
 ('기사',[a(OWG,'GosuGamers 시즌 6·허드슨 일정'),a(BFG,'GameGPU Frozen Aces'),a(ARCM,'MassivelyOP 휴전 모드'),a(GEM,'Gematsu Guns of Eschaton'),a(MRT,'Instant Gaming 마블 라이벌즈 TGA'),a(PUBGN,'게임뷰 배그 44.2'),a(CS2R,'GosuGamers CS2 8강 대진')]),
 ('국내 커뮤니티',[a(IV+'5942308','인벤 T1우승 글'),a(IV+'5942307','인벤 드라이브 중간 보고 글'),a(IV+'5942319','인벤 드라이브 완료 글'),a(IV+'5942341','인벤 드라이브 종료 시각 질문 글'),a(IV+'5942323','인벤 사전 다운로드 글'),a(IV+'5942313','인벤 허드슨 글'),a(IV+'5942350','인벤 신캐 비교 글'),a('https://www.inven.co.kr/board/overwatch/4538?p=1','인벤 오버워치 자유게시판'),a('https://www.inven.co.kr/board/battlegrounds/5046?p=1','인벤 배그 전체 게시판'),a('https://hot.inven.co.kr/','핫벤'),a('https://bbs.ruliweb.com/','루리웹 메인 신설 게시판')]),
])
C['launch']=[
 ('DK','DERELIKT','레트로 SF 호러 FPS','출시','t-new','11.14','해외 11.13','Visuwyg · Hyperstrange','평가 <b>435개</b> 중 <b>86%</b>(월 432개) · 접속 <b>34명</b>',PCM(store(3810510),'스팀')),
 ('BFW','The Brave Few','2차대전 폭격기 협동 슈팅','출시','t-new','12.01','IGDB 11.30','Indub','평가 <b>361개</b> 중 <b>58%</b>(월 354개) · 접속 <b>91명</b>',PCM(store(4653750),'스팀')),
 ('TLS','더 라스트 스쿼드','협동 좀비 탑다운 슈팅','출시','t-new','12.01','앞서 해보기','STOIC Ent.','평가 <b>23개</b> 중 <b>82%</b>(월 21개·76%) · 접속 <b>10명</b>',PCM(store(3600590),'스팀')),
 ('HG','HUNGER','1인칭 약탈 슈팅','출시','t-new','12.03','19시 KST · 앞서 해보기','GOOD FUN CORP','평가 <b>2,801개</b> 중 <b>73%</b>(월 2,562개) · 접속 <b>13,186명</b> · 토론 <b>631건</b>',PCM(store(1752080),'스팀')),
 ('CL','Cronos: Lazarus','생존 공포 확장 DLC','출시','t-new','12.04','IGDB 12.03','Bloober Team · PixelAnt','평가 <b>314개</b> 중 <b>82%</b>(월 282개·83%) · 한국어 지원',PCM(store(4768180),'스팀')),
 ('GR','Gunfire Reborn - Lunar Melody','로그라이트 FPS 확장 DLC','출시','t-new','12.08','IGDB 12.08 · 일치','Gunfire Reborn Studio · Duoyi','본편 한국어 평가 <b>4,277개</b> 중 <b>94%</b> · 본편 접속 <b>665명</b>',PCM(store(5301730),'스팀')),
 ('GE','Guns of Eschaton','웨스턴 소울라이크 FPS','예정','t-warn','12.09','해외 12.08 · IGDB 12.08','Eschatology · 4Divinity','루리웹 신설 <b>2위</b>(월 2위) · IGDB와 <b>1일</b> 차이 · PS5·Xbox 동시',PCM(store(3734220),'스팀')+'<br>'+lk(GEM,'mail','정리 기사')),
 ('TGA','The Game Awards 2026','시상식 · 슈터 공개 예고','발표','t-live','12.11','현지 12.10','—','마블 라이벌즈 출연 예고 <b>1건</b> · 공개 내용 <b>미정</b>',lk(TGAU,'home','공식')+'<br>'+lk(MRT,'mail','정리 기사'),True),
]
build(C)
