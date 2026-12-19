# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, '/home/claude/w')
from lib import *
W = '/home/claude/w/p/'
B = blocks(W + 'out_t1.txt', W + 'out_t2.txt')
D = '2026-12-20'
F = 'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/'
IMG.update({
 'ARC': F + '1808500/421c83d929b2fa228cbdca2ac18adb7d5b6c71e0/capsule_616x353_alt_assets_11.jpg?t=1796894673',
 'BF6': F + '2807960/d8214610a813ba032348e54f0fc59b91fadab0b9/capsule_616x353_alt_assets_28_koreana.jpg?t=1796745552',
 'APEX': F + '1172470/c8ea539414b719b955aa29f848b0fc4bba4dc867/capsule_616x353.jpg?t=1794958367',
 'SP': F + '3585490/815887f2931d3af1452abb9e7e4dab9c52284ebd/capsule_616x353.jpg?t=1797271228',
 'ME': F + '3137010/554a93fb8414575cad5ec0dbc2aebec87e444bd7/capsule_616x353.jpg?t=1797429625',
 'BIO': F + '4654980/af3089b428d6a4c15ee7aa3ef8f5d04465b81a79/capsule_616x353.jpg?t=1797609753',
 '1MZ': F + '5673600/bd0a542628acda5c4c465bec7672084e50e02219/capsule_616x353_koreana.jpg?t=1797597095',
 'SB': F + '1574290/352a4c376b9aec228c4703430b7c3561561c17ba/capsule_616x353.jpg?t=1797505054',
 'TDF': F + '5537700/a124be22bca891a15784529925c501f92338c3ec/capsule_616x353.jpg?t=1797347929',
 'WD': F + '1867240/24c0b6c0621560e922fbed18545921e7eaa9036e/capsule_616x353.jpg?t=1794488577',
})
NAME.update({'APEX': 'APEX LEGENDS', 'SP': 'STANDARD PROCEDURES', 'ME': 'MEAT ENGINE', 'BIO': 'BIO-BREAKER', '1MZ': '1,000,000 ZOMBIES', 'SB': 'STEEL BOUNTY', 'TDF': 'THE DEAD FRONT', 'MRT': 'MARATHON'})
SD = 'https://steamcommunity.com/app/'
V = dict(
 ARC_D=SD + '1808500/discussions/0/', ARC_AC=SD + '1808500/discussions/0/743820496266778582/', ARC_NS=SD + '1808500/discussions/0/561424617165593681/',
 ARC_UN=SD + '1808500/discussions/0/743820496266871272/', ARC_SL=SD + '1808500/discussions/0/743820756921614374/', ARC_PVE=SD + '1808500/discussions/0/743820496266765842/',
 ARC_ST='https://store.steampowered.com/app/1808500/?l=koreana',
 BF_D=SD + '2807960/discussions/0/', BF_HB=SD + '2807960/discussions/0/743820496266840467/', BF_TAG=SD + '2807960/discussions/0/652621963509938552/',
 BF_PC=SD + '2807960/discussions/0/743820496266593005/', BF_HOL='https://store.steampowered.com/news/app/2807960/view/448834719639929214', BF_ST='https://store.steampowered.com/app/2807960/?l=koreana',
 WD_D=SD + '1867240/discussions/0/', WD_MS=SD + '1867240/discussions/0/239417339072943212/', WD_KILL=SD + '1867240/discussions/0/239417339073034006/',
 WD_OFF=SD + '1867240/discussions/0/239417339072856081/', WD_ST='https://store.steampowered.com/app/1867240/?l=koreana',
 AP_D=SD + '1172470/discussions/0/', AP_CP=SD + '1172470/discussions/0/581690910205755008/', AP_UN=SD + '1172470/discussions/0/581690910205571335/',
 AP_OC=SD + '1172470/discussions/0/844005093415130242/', AP_4L=SD + '1172470/discussions/0/581690910205609482/',
 SP_D=SD + '3585490/discussions/0/', SP_ST='https://store.steampowered.com/app/3585490/?l=koreana', SP_105='https://store.steampowered.com/news/app/3585490/',
 SP_HK=SD + '3585490/discussions/0/694280898547480505/', SP_BN=SD + '3585490/discussions/0/694280898547495326/',
 HG_D=SD + '1752080/discussions/0/', HG_ST='https://store.steampowered.com/app/1752080/?l=koreana', HG_CAMP=SD + '1752080/discussions/0/571557410806845442/',
 HG_TEAM=SD + '1752080/discussions/0/591824008843001570/', HG_DEAD=SD + '1752080/discussions/0/571557082000847908/',
 MRT_D=SD + '3065800/discussions/0/', MRT_ST='https://store.steampowered.com/app/3065800/?l=koreana', MRT_FL=SD + '3065800/discussions/0/574934781721208433/',
 MRT_BUY=SD + '3065800/discussions/0/239417339072841607/', MRT_NEWS='https://store.steampowered.com/news/app/3065800/',
 MR_DY=SD + '2767030/discussions/0/573809207646741310/', MR_D=SD + '2767030/discussions/0/',
 ME_ST='https://store.steampowered.com/app/3137010/?l=koreana', BIO_ST='https://store.steampowered.com/app/4654980/?l=koreana',
 MZ_ST='https://store.steampowered.com/app/5673600/?l=koreana', SB_ST='https://store.steampowered.com/app/1574290/?l=koreana', TDF_ST='https://store.steampowered.com/app/5537700/?l=koreana',
 OW_PN='https://overwatch.blizzard.com/en-us/news/patch-notes/live/2026/12/', IV_PN='https://www.inven.co.kr/board/overwatch/4538/5942847',
 IV_66='https://www.inven.co.kr/board/overwatch/4538/5942855', IV_MAP='https://www.inven.co.kr/board/overwatch/4538/5942859', IV_HL='https://www.inven.co.kr/board/overwatch/4538/5942848',
 IV_B='https://www.inven.co.kr/board/overwatch/4538?p=1', HOT='https://hot.inven.co.kr/', RW='https://bbs.ruliweb.com/',
 SA_1158='https://sa.nexon.com/news/notice_ai/view.aspx?n4ArticleSN=1158', SA_1157='https://sa.nexon.com/news/notice_ai/view.aspx?n4ArticleSN=1157',
 SA_L='https://sa.nexon.com/news/notice/list.aspx', SA_ER='https://sa.nexon.com/news/notice/view.aspx?ArticleSN=150674',
 API='https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid=1808500',
)

p = masthead('2026년 12월 20일 (일)', '12/19(토) 07시대 – 12/20(일) 07시대', '스팀·웹 07시대 수집')
p += f'<p class="lead">{B["LEAD"]}</p>\n'
p += ('<div class="notice"><span class="k">신선도</span><span><b>스팀·인벤·서든어택 공식·루리웹은 07시대에 내장 브라우저로 열었습니다.</b>'
      '<span class="lb"></span>인벤 오버워치 목록은 ?p=1로 불러 06:14 글까지 보였습니다.</span></div>\n')
p += kpis([
 ('', '진행 중 시즌·이벤트', '8건', A(V['BF_HOL'], '배틀필드 연휴 공지') + '<span class="sep">·</span>' + A(V['OW_PN'], '오버워치 6대6') + '<span class="sep">·</span>' + A(V['ARC_D'], '아크 휴전 조건')),
 ('risk', '논란·리스크 신호', '치트 고발 12건 중 7건이 한 사람 글입니다', '아크 레이더스 토론 첫 화면입니다. <a href="#risk">상세 보기</a>'),
 ('', '신작 반응', 'Standard Procedures 평가가 2,989개입니다', '긍정 93%, 접속 6,659명입니다. ' + A(V['SP_ST'], '상점')),
 ('', '국내 포커스', '오버워치 12/18 노트에 6대6 조정이 실렸습니다', '인벤 옮긴 글 <b>606회</b>입니다. ' + A(V['IV_PN'], '인벤')),
])
on = 'on'
p += timeline('12/20', [
 ('12.20 일', True, [
  ('end', '결승', '델타포스 스트리머 럼블', '04시에 열렸습니다', '결과 미확인'),
  (on, '진행', '스팀 겨울 할인', '사흘째입니다', '~1/5'),
  (on, '진행', '델타포스 겨울 축제', '나흘째입니다', 'AZ3 ~1/26'),
  (on, '진행', '마블 라이벌즈 Doomsday 모드', '나흘째입니다', '~1/14'),
  (on, '진행', '마블 라이벌즈 트위치 드롭스', '사흘째입니다', '~1/8'),
  (on, '진행', '서든어택 아듀 2026 출첵', '나흘째입니다', '~1/1'),
  (on, '진행', '오버워치 역할 고정 6대6', '12일째입니다', '12/18 영웅 조정'),
  (on, '진행', '아크 레이더스 휴전 조건', '13일째입니다', 'PvE 맵 순환'),
  (on, '진행', '워독스 개발진 휴무', '20일째입니다', '12월 한 달'),
 ]),
 ('12.21 월', False, [
  ('start', '시작', 'PlayConnect CBT', '1/20까지 이어집니다', '09시 시작'),
  ('start', '출시', '1,000,000 Zombies', '스팀에 나옵니다', 'IGDB 12/20'),
 ]),
 ('12.22 화', False, [('start', '시작', '배틀필드 6 Tis the Battle Season', '12일 동안 열립니다', '~1/4')]),
 ('12.23 수', False, [
  ('start', '수정', '서든어택 Breaker Eon 사거리', '정기점검에서 고칩니다', '우클릭 공격'),
  ('end', '종료', '서든어택 다이너마트·얼음깨기', '끝납니다', '점검 전'),
  ('start', '시작', '오버워치 즐거운 연말', '열립니다', '~1/5'),
 ]),
 ('12.24 목', False, [('end', '종료', 'THE FINALS Jingle Blast', '끝납니다', '6대6 공중전')]),
 ('01.04 월', False, [('end', '종료', '배틀필드 6 Tis the Battle Season', '끝납니다', '매일 과제')]),
 ('01.05 화', False, [
  ('end', '종료', '스팀 겨울 할인', '끝납니다', '상점 표기'),
  ('start', '시작', '에이펙스 중간 업데이트', '적용됩니다', '미국 시각'),
  ('end', '종료', '오버워치 즐거운 연말', '끝납니다', '상자 보상'),
 ]),
 ('01.08 금', False, [('start', '시작', '마블 라이벌즈 시즌 12', '닥터 둠과 열립니다', 'TGA 공개')]),
 ('01.11 월', False, [('end', '종료', 'CS2 프리미어 시즌 5', '끝납니다', '25승 필요')]),
 ('01.12 화', False, [('start', '출시', 'Steel Bounty', '앞서 해보기로 나옵니다', '1인칭 메크')]),
 ('01.22 금', False, [('start', '출시', 'THE DEAD FRONT', '스팀에 나옵니다', 'IGDB 12/30')]),
])
p += heroes([
 hero(V['ARC_D'], 'ARC', '01', '치트 글', '아크 레이더스 · 스팀 토론', '치트 고발 12건 중 7건이 한 사람 글입니다', ('cm', 'mt'), B['UNDER1']),
 hero(V['OW_PN'], 'OW', '02', '정정', '오버워치 · 12/18 패치', '준비 안 됐다던 6대6 조정이 하루 뒤 실렸습니다', ('of', 'cm', 'mt'), B['UNDER2']),
 hero(V['BF_HB'], 'BF6', '03', '수치 의심', '배틀필드 6 · 봇 표시', '봇 표시가 사라지자 접속 수치를 의심합니다', ('cm', 'mt'), B['UNDER3']),
])
p += kr([
 row('OW', '오버워치2', '12/18 패치 · 정정', B, 'KR1', '12/18', '접속 48,927명', '패치 · 밸런스', ('of', 'cm', 'mt'),
     [(V['OW_PN'], '블리자드 12월 패치노트'), (V['IV_PN'], '인벤 패치노트 글'), (V['IV_66'], '인벤 탱커 글'), (V['IV_MAP'], '인벤 맵 글'), (V['HOT'], '핫벤')]),
 row('SA', '서든어택', '단속 공지 · 결승 결과 미확인', B, 'KR2', '12/19', '누적 1,000명', '제재 · 대회', ('of', 'mt', 'na'),
     [(V['SA_1158'], '12/19 이용제한 안내'), (V['SA_1157'], '12/18 이용제한 안내'), (V['SA_ER'], '12/18 오류 안내'), (V['SA_L'], '공지 목록')]),
])
p += gl([
 eki('cm', '확인', V['ARC_D'], '아크 레이더스', '방금 전 · 1,592건'),
 eki('cm', '확인', V['BF_D'], '배틀필드 6', '방금 전 · 924건'),
 eki('cm', '확인', V['WD_D'], '워독스', '11분 전 · 1,899건'),
 eki('cm', '확인', V['AP_D'], '에이펙스', '4분 전 · 489건'),
 eki('cm', '확인', V['HG_D'], 'HUNGER', '4분 전 · 1,075건'),
 eki('cm', '확인', V['SP_D'], 'Standard Procedures', '9분 전 · 385건'),
 eki('cm', '확인', V['MRT_D'], '마라톤', '10분 전 · 795건'),
 eki('cm', '확인', V['MR_D'], '마블 라이벌즈', '6분 전 · 525건'),
 eki('cm', '확인', SD + '2357570/discussions/0/', '오버워치', '59분 전 · 323건'),
 eki('cm', '확인', SD + '2507950/discussions/0/', '델타포스', '3시간 전 · 287건'),
 eki('mt', '확인', '', '', 'Web API 접속자 21종 · 상점 11종'),
 eki('na', '축 없음', '', '', '발로란트와 서든어택은 스팀 미등록'),
], [
 row('ARC', '아크 레이더스', '휴전 13일째 · Embark', B, 'GL1', '12/8~', '접속 43,718명', '치트 · 여론', ('cm', 'mt'),
     [(V['ARC_AC'], 'ANTI CHEAT 글'), (V['ARC_NS'], 'NON STOP 글'), (V['ARC_SL'], 'SELLERS 글'), (V['ARC_PVE'], 'PVE 질문 글')]),
 row('BF6', '배틀필드 6', '봇 표시 · 연휴', B, 'GL2', '12/19~', '접속 26,265명', '여론 · 지표', ('cm', 'mt'),
     [(V['BF_HB'], 'Why hide the bots 글'), (V['BF_TAG'], '봇 태그 글'), (V['BF_PC'], 'player count 글'), (V['BF_ST'], '상점')]),
 row('WD', '워독스 (WARDOGS)', '휴무 20일째 · 신고 불신', B, 'GL3', '12월~', '접속 41,466명', '휴무 · 치트', ('cm', 'mt'),
     [(V['WD_KILL'], 'Devs are killing 글'), (V['WD_MS'], 'New milestone 글'), (V['WD_OFF'], 'Return to the Office 글'), (V['WD_ST'], '상점')]),
 row('APEX', '에이펙스 레전드', '제재 공지 뒤 · Respawn', B, 'GL4', '12/16~', '접속 56,690명', '대기열 · 치트', ('cm', 'mt'),
     [(V['AP_CP'], 'Cheaters Paradise 글'), (V['AP_UN'], 'unplayable 글'), (V['AP_OC'], '시즌 버그 고정글'), (V['AP_4L'], '픽 쏠림 글')]),
])
p += launch('최근 나온 슈터와 곧 나올 일정을 한 표에 모읍니다. 평가 수와 접속자는 07시대에 읽었고, 괄호 안 값은 12/19 판입니다.', [
 launch_row('HG', 'HUNGER', '1인칭 약탈 슈팅', '출시', 't-new', '12.03', '앞서 해보기', 'GOOD FUN CORP', '평가 <b>5,018개</b> 중 <b>69%</b>(4,913개·70%) · 접속 <b>9,003명</b>(8,507명)', [(V['HG_ST'], 'pc', '스팀')]),
 launch_row('SP', 'Standard Procedures', '4인 팀 물리 PvP FPS', '출시', 't-new', '12.15', '미국 12.14', 'Hipton', '평가 <b>2,989개</b> 중 <b>93%</b>(2,550개·93%) · 접속 <b>6,659명</b>(5,950명) · 10% 할인', [(V['SP_ST'], 'pc', '스팀')]),
 launch_row('ME', 'Meat Engine', 'SF 레트로 FPS', '출시', 't-new', '12.16', 'IGDB 12.17', 'Involution Entertainment', '평가 <b>19개</b> 중 <b>89%</b>(17개·82%) · 접속 <b>6명</b>(6명)', [(V['ME_ST'], 'pc', '스팀')]),
 launch_row('BIO', 'Bio-Breaker', '탑다운 웨이브 슈터', '출시', 't-new', '12.19', '상점 기준', 'Claire the Game Dev', '평가 <b>1개</b>(0개) · 접속 <b>0명</b> · 2,250원', [(V['BIO_ST'], 'pc', '스팀')]),
 launch_row('1MZ', '1,000,000 Zombies', '4인 협동 좀비 슈터', '예정', 't-live', '12.21', 'IGDB 12.20', 'Nihat Temel', '캐시와 <b>하루</b> 차이 · 상점 날짜 내일 · 한국어 지원', [(V['MZ_ST'], 'pc', '스팀')]),
 launch_row('SB', 'Steel Bounty', '1인칭 메크 시뮬레이션', '예정', 't-live', '01.12', '2027년 · 앞서 해보기', 'Apoc · MicroProse', '출시까지 <b>23일</b> · 한국어 지원', [(V['SB_ST'], 'pc', '스팀')]),
 launch_row('TDF', 'THE DEAD FRONT', '4인 협동 좀비 방어 FPS', '예정', 't-live', '01.22', '2027년 · IGDB 12.30', 'Wildbyte', '캐시와 <b>23일</b> 차이 · 한국어 지원', [(V['TDF_ST'], 'pc', '스팀')]),
 launch_row('MRT', 'Marathon Free Starter Edition', '3월 Evolved와 함께', '발표', 't-live', '3월', '12.17 공지', 'Bungie', '접속 <b>14,904명</b> · 30일 평가 <b>2,722개</b> 중 <b>85%</b> · 한국어 372개 중 60%', [(V['MRT_ST'], 'pc', '스팀'), (V['MRT_NEWS'], 'home', '공식')]),
])
p += trend([
 tcard('SP', [('t-live', '긍정 93%'), ('t-new', 'v1.0.5')], 'Standard Procedures · Hipton', 'v1.0.5가 킥·밴 우회를 막았습니다.',
       '12/19 12:22 v1.0.5가 나왔습니다. 밴한 이용자가 만든 로비는 목록에서 숨겨집니다.<span class="lb"></span>맥주·카메라·확성기 장비는 <b>100P에서 200P</b>로 올랐습니다. 인계철선은 600P에서 400P로 내렸습니다.<span class="lb"></span>평가 <b>2,989개</b> 중 93%가 긍정이고 동시 접속은 <b>6,659명</b>입니다.',
       B['OBS1'], [(V['SP_ST'], '상점'), (V['SP_105'], '패치 v1.0.5'), (V['SP_HK'], 'hackers 글'), (V['SP_BN'], 'banned 글')]),
 tcard('HG', [('t-warn', '긍정 69%'), ('t-live', '루리웹 4위')], 'HUNGER · 앞서 해보기 18일째', '긍정 평가가 69%로 한 칸 더 내렸습니다.',
       '평가는 전날 4,913개에서 <b>5,018개</b>로 늘었습니다. 긍정 비율은 70%에서 <b>69%</b>가 됐습니다.<span class="lb"></span>동시 접속은 <b>9,003명</b>으로 전날 8,507명을 넘었습니다. 활성 토론은 1,075건입니다.<span class="lb"></span>루리웹 신설 게시판 목록에서는 4번째에 있습니다.',
       B['OBS2'], [(V['HG_ST'], '상점'), (V['HG_CAMP'], 'camp fiesta 글'), (V['HG_TEAM'], 'teamed on 글'), (V['HG_DEAD'], '한 달 전망 글')]),
 tcard('MRT', [('t-warn', '3월 무료판'), ('t-live', '접속 14,904명')], 'Marathon · Bungie', '3월 무료판 공지 뒤 구매 보류 글이 나옵니다.',
       '12/17 공지에서 Free Starter Edition을 3월 Evolved와 함께 낸다고 밝혔습니다.<span class="lb"></span>스팀가는 50% 내린 <b>22,400원</b>입니다. 최근 30일 평가 2,722개 중 <b>85%</b>가 긍정입니다.<span class="lb"></span>한국어 평가는 372개 중 60%로 더 낮습니다.',
       B['OBS3'], [(V['MRT_ST'], '상점'), (V['MRT_NEWS'], '공식 소식'), (V['MRT_FL'], 'Update flopped 글'), (V['MRT_BUY'], 'hold till March 글')]),
])
p += risks([
 risk(True, 'HIGH · 여론 집계', '한 사람의 연속 게시가 치트 여론을 키웁니다.', B['R1-무엇이'], B['R1-맥락'], B['R1-교훈']),
 risk(False, 'MID · 수치 불신', '봇 표시와 접속 수치를 의심하는 글이 이어집니다.', B['R2-무엇이'], B['R2-맥락'], B['R2-교훈']),
])
p += acts([('치트 신고는 작성자 단위로 묶고 처리 결과를 회신합니다.', B['ACT1']), ('봇 표시와 접속 집계 기준을 공지로 고정합니다.', B['ACT2'])])
p += caveat([
 ('측정', '접속자는 스팀 Web API로 07:34에 한 번 쟀습니다.<span class="lb"></span>오늘은 일요일이라 토요일 아침 값과 견주면 주말 효과가 섞입니다.'),
 ('일정', 'IGDB 캐시(12/19 09:20)와 상점 날짜가 다른 게임은 2건입니다.<span class="lb"></span>1,000,000 Zombies는 하루, THE DEAD FRONT는 23일 어긋났습니다.'),
 ('정정', '어제 판은 12/18에 6대6 밸런스 패치가 준비 안 됐다고 적었습니다.<span class="lb"></span>그 문구는 12/17 노트였고 12/18 노트에는 영웅 조정이 실렸습니다.'),
 ('미확인', '서든어택 결승·쇼케이스 결과와 델타포스 럼블 결과는 찾지 못했습니다.<span class="lb"></span>공식 자유게시판과 아카라이브는 오늘 열지 않았습니다.'),
])
p += sources([
 ('스팀 토론', [(V['ARC_AC'], '아크 ANTI CHEAT'), (V['ARC_NS'], '아크 NON STOP'), (V['ARC_UN'], '아크 UNPLAYABLE'), (V['ARC_SL'], '아크 SELLERS'), (V['ARC_PVE'], '아크 PVE 질문'),
               (V['BF_HB'], '배틀필드 6 Why hide the bots'), (V['BF_TAG'], '배틀필드 6 봇 태그'), (V['BF_PC'], '배틀필드 6 player count'),
               (V['WD_KILL'], '워독스 Devs are killing'), (V['WD_MS'], '워독스 New milestone'), (V['WD_OFF'], '워독스 Return to the Office'),
               (V['AP_CP'], '에이펙스 Cheaters Paradise'), (V['AP_UN'], '에이펙스 unplayable'), (V['AP_OC'], '에이펙스 시즌 버그 고정글'), (V['AP_4L'], '에이펙스 픽 쏠림'),
               (V['SP_HK'], 'SP hackers'), (V['SP_BN'], 'SP banned'), (V['HG_CAMP'], 'HUNGER camp fiesta'), (V['HG_TEAM'], 'HUNGER teamed on'), (V['HG_DEAD'], 'HUNGER 한 달 전망'),
               (V['MRT_FL'], '마라톤 Update flopped'), (V['MRT_BUY'], '마라톤 hold till March'), (V['MR_DY'], '마블 라이벌즈 dying')]),
 ('스팀 상점·지표', [(V['ARC_ST'], '아크 레이더스'), (V['BF_ST'], '배틀필드 6'), (V['WD_ST'], '워독스'), (V['SP_ST'], 'Standard Procedures'), (V['HG_ST'], 'HUNGER'), (V['ME_ST'], 'Meat Engine'),
                    (V['BIO_ST'], 'Bio-Breaker'), (V['MZ_ST'], '1,000,000 Zombies'), (V['SB_ST'], 'Steel Bounty'), (V['TDF_ST'], 'THE DEAD FRONT'), (V['MRT_ST'], '마라톤'), (V['API'], '스팀 Web API')]),
 ('공식', [(V['OW_PN'], '오버워치 12월 패치노트'), (V['BF_HOL'], '배틀필드 6 연휴 공지'), (V['SP_105'], 'SP 소식'), (V['MRT_NEWS'], '마라톤 소식'),
          (V['SA_1158'], '서든어택 12/19 이용제한'), (V['SA_1157'], '서든어택 12/18 이용제한'), (V['SA_ER'], '서든어택 오류 안내'), (V['SA_L'], '서든어택 공지 목록')]),
 ('국내 커뮤니티', [(V['IV_PN'], '인벤 패치노트 글'), (V['IV_66'], '인벤 탱커 글'), (V['IV_MAP'], '인벤 맵 글'), (V['IV_HL'], '인벤 힐러 글'), (V['IV_B'], '인벤 오버워치 자유게시판'), (V['HOT'], '핫벤'), (V['RW'], '루리웹 신설 게시판')]),
], 'No.164')
out = '/home/claude/w/fps-radar/reports/2026-12/FPS레이더_2026-12-20.html'
open(out, 'w', encoding='utf-8').write(build(D, B, p))
print('ok')
