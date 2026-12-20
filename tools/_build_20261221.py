# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, '/home/claude/w')
from lib import *
W = '/home/claude/w/p/'
B = blocks(W + 'out_l.txt', W + 'out_g.txt', W + 'out_k.txt')
D = '2026-12-21'
F = 'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/'
AKM = 'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/'
IMG.update({
 'ARC': F + '1808500/421c83d929b2fa228cbdca2ac18adb7d5b6c71e0/capsule_616x353_alt_assets_11.jpg?t=1796894673',
 'BF6': F + '2807960/d8214610a813ba032348e54f0fc59b91fadab0b9/capsule_616x353_alt_assets_28_koreana.jpg?t=1796745552',
 'SP': F + '3585490/815887f2931d3af1452abb9e7e4dab9c52284ebd/capsule_616x353.jpg?t=1797271228',
 'ME': F + '3137010/554a93fb8414575cad5ec0dbc2aebec87e444bd7/capsule_616x353.jpg?t=1797429625',
 'BIO': F + '4654980/af3089b428d6a4c15ee7aa3ef8f5d04465b81a79/capsule_616x353.jpg?t=1797609753',
 '1MZ': AKM + '5673600/bd0a542628acda5c4c465bec7672084e50e02219/capsule_616x353_koreana.jpg?t=1797772916',
 'SB': F + '1574290/352a4c376b9aec228c4703430b7c3561561c17ba/capsule_616x353.jpg?t=1797505054',
 'TDF': F + '5537700/a124be22bca891a15784529925c501f92338c3ec/capsule_616x353.jpg?t=1797347929',
 'MRT': AKM + '3065800/29ee1937930f292d0adc8d60680c4fde8c572fe5/capsule_616x353_koreana.jpg?t=1797357696',
})
NAME.update({'SP': 'STANDARD PROCEDURES', 'ME': 'MEAT ENGINE', 'BIO': 'BIO-BREAKER', '1MZ': '1,000,000 ZOMBIES', 'SB': 'STEEL BOUNTY', 'TDF': 'THE DEAD FRONT', 'MRT': 'MARATHON'})
SD = 'https://steamcommunity.com/app/'
V = dict(
 ARC_D=SD + '1808500/discussions/0/', ARC_TG=SD + '1808500/discussions/0/562549882736363811/', ARC_RC=SD + '1808500/discussions/0/743820756921688176/',
 ARC_OB=SD + '1808500/discussions/0/743820496266765842/', ARC_MP=SD + '1808500/discussions/0/743820496266656807/',
 ARC_ST='https://store.steampowered.com/app/1808500/?l=koreana', ARC_MO='https://massivelyop.com/2026/12/09/arc-raiders-latest-update-adds-snowy-weather-and-brings-back-the-option-of-pve-extraction/',
 MRT_D=SD + '3065800/discussions/0/', MRT_PV=SD + '3065800/discussions/0/239417599395449687/', MRT_BUY=SD + '3065800/discussions/0/239417339072841607/',
 MRT_EX=SD + '3065800/discussions/0/239417339072846147/', MRT_ST='https://store.steampowered.com/app/3065800/?l=koreana', MRT_NEWS='https://store.steampowered.com/news/app/3065800/',
 MRT_GI='https://gameinformer.com/2026/11/10/marathons-symbiosis-update-adds-host-of-new-modes-including-permanent-pve-next-month',
 WD_D=SD + '1867240/discussions/0/', WD_BO=SD + '1867240/discussions/0/239417599395467911/', WD_WK=SD + '1867240/discussions/0/570431816429800028/', WD_ST='https://store.steampowered.com/app/1867240/?l=koreana',
 BF_D=SD + '2807960/discussions/0/', BF_PC=SD + '2807960/discussions/0/743820496266593005/', BF_WK=SD + '2807960/discussions/0/567049673541648536/',
 BF_BI=SD + '2807960/discussions/0/652621963510148938/', BF_ST='https://store.steampowered.com/app/2807960/?l=koreana', BF_HOL='https://store.steampowered.com/news/app/2807960/view/448834719639929214',
 HG_D=SD + '1752080/discussions/0/', HG_ST='https://store.steampowered.com/app/1752080/?l=koreana', HG_BEG=SD + '1752080/discussions/0/591824008843029725/', HG_TOX=SD + '1752080/discussions/0/571557410806886413/',
 SP_D=SD + '3585490/discussions/0/', SP_ST='https://store.steampowered.com/app/3585490/?l=koreana', SP_SM=SD + '3585490/discussions/0/572683525333994699/',
 AP_D=SD + '1172470/discussions/0/', MR_D=SD + '2767030/discussions/0/', OW_SD=SD + '2357570/discussions/0/', DF_D=SD + '2507950/discussions/0/',
 ME_ST='https://store.steampowered.com/app/3137010/?l=koreana', BIO_ST='https://store.steampowered.com/app/4654980/?l=koreana',
 MZ_ST='https://store.steampowered.com/app/5673600/?l=koreana', SB_ST='https://store.steampowered.com/app/1574290/?l=koreana', TDF_ST='https://store.steampowered.com/app/5537700/?l=koreana',
 OW_PN='https://overwatch.blizzard.com/en-us/news/patch-notes/live/2026/12/', IV_PN='https://www.inven.co.kr/board/overwatch/4538/5942847',
 IV_TK='https://www.inven.co.kr/board/overwatch/4538/5942864', IV_55='https://www.inven.co.kr/board/overwatch/4538/5942873', IV_65='https://www.inven.co.kr/board/overwatch/4538/5942869',
 IV_B='https://www.inven.co.kr/board/overwatch/4538?p=1', RW='https://bbs.ruliweb.com/',
 SA_1159='https://sa.nexon.com/news/notice_ai/view.aspx?n4ArticleSN=1159', SA_CX='https://sa.nexon.com/news/notice/view.aspx?ArticleSN=150679',
 SA_L='https://sa.nexon.com/news/notice/list.aspx', SA_KH='https://www.khgames.co.kr/news/articleView.html?idxno=311543',
 API='https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid=1808500',
)

p = masthead('2026년 12월 21일 (월)', '12/18(금) 저녁 – 12/21(월) 07시대', '스팀·웹 07시대 수집')
p += f'<p class="lead">{B["LEAD"]}</p>\n'
p += ('<div class="notice"><span class="k">신선도</span><span><b>스팀·인벤·서든어택 공식·루리웹은 07시대에 내장 브라우저로 열었습니다.</b>'
      '<span class="lb"></span>인벤 오버워치 목록은 ?p=1로 불렀지만 맨 위가 12/20 21:20 글이었습니다. 핫벤은 열리지 않았습니다.</span></div>\n')
p += kpis([
 ('', '진행 중 시즌·이벤트', '8건', A(V['BF_HOL'], '배틀필드 연휴') + '<span class="sep">·</span>' + A(V['OW_PN'], '오버워치 6대6') + '<span class="sep">·</span>' + A(V['ARC_D'], '아크 휴전 조건')),
 ('risk', '논란·리스크 신호', 'PvE 토글 글 답글이 334개입니다', '아크 레이더스 스팀 토론입니다. <a href="#risk">상세 보기</a>'),
 ('', '신작 반응', 'Standard Procedures 평가가 3,455개입니다', '긍정 92%, 접속 6,005명입니다. ' + A(V['SP_ST'], '상점')),
 ('', '국내 포커스', '인벤 6대6·5대5 제목이 13건입니다', '패치노트 옮긴 글 <b>1,111회</b>입니다. ' + A(V['IV_PN'], '인벤')),
])
on = 'on'
p += timeline('12/21', [
 ('12.21 월', True, [
  ('start', '시작', 'PlayConnect CBT', '오늘 열립니다', '09시 · ~1/20'),
  (on, '진행', '스팀 겨울 할인', '나흘째입니다', '~1/5'),
  (on, '진행', '델타포스 겨울 축제', '5일째입니다', 'AZ3 ~1/26'),
  (on, '진행', '마블 라이벌즈 Doomsday 모드', '5일째입니다', '~1/14'),
  (on, '진행', '마블 라이벌즈 트위치 드롭스', '나흘째입니다', '~1/8'),
  (on, '진행', '서든어택 아듀 2026 출첵', '5일째입니다', '~1/1'),
  (on, '진행', '오버워치 역할 고정 6대6', '13일째입니다', '12/18 영웅 조정'),
  (on, '진행', '아크 레이더스 휴전 조건', '14일째입니다', 'PvE 맵 순환'),
  (on, '진행', '워독스 개발진 휴무', '21일째입니다', '12월 한 달'),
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
 hero(V['ARC_TG'], 'ARC', '01', 'PvE 논쟁', '아크 레이더스 · 스팀 토론', 'PvE 토글 요구 글에 답글 334개가 붙었습니다', ('cm', 'mt'), B['UNDER1']),
 hero(V['IV_PN'], 'OW', '02', '국내 논쟁', '오버워치 · 인벤 자유게시판', '6대6 조정 뒤 5대5 전환 이유를 다시 따집니다', ('of', 'cm', 'mt'), B['UNDER2']),
 hero(V['WD_BO'], 'WD', '03', '보이콧', '워독스 · 휴무 21일째', '휴무 중 보이콧 글이 올라오고 접속이 줄었습니다', ('cm', 'mt'), B['UNDER3']),
])
p += kr([
 row('OW', '오버워치2', '12/18 패치 · 6대6 논쟁', B, 'KR1', '12/18~', '접속 46,011명', '밸런스 · 여론', ('of', 'cm', 'mt'),
     [(V['OW_PN'], '블리자드 12월 패치노트'), (V['IV_PN'], '인벤 패치노트 글'), (V['IV_TK'], '인벤 탱커 글'), (V['IV_55'], '인벤 5대5 전환 글'), (V['IV_B'], '자유게시판')]),
 row('SA', '서든어택', '단속 공지 · 결승 결과 미확인', B, 'KR2', '12/20', '누적 1,076명', '제재 · 오류', ('of', 'mt', 'na'),
     [(V['SA_1159'], '12/20 이용제한 안내'), (V['SA_CX'], '교환권 오류 안내'), (V['SA_KH'], '결승 예고 기사'), (V['SA_L'], '공지 목록')]),
])
p += gl([
 eki('cm', '확인', V['ARC_D'], '아크 레이더스', '방금 전 · 1,583건'),
 eki('cm', '확인', V['WD_D'], '워독스', '2분 전 · 1,894건'),
 eki('cm', '확인', V['BF_D'], '배틀필드 6', '30분 전 · 911건'),
 eki('cm', '확인', V['MRT_D'], '마라톤', '11분 전 · 807건'),
 eki('cm', '확인', V['HG_D'], 'HUNGER', '5분 전 · 1,099건'),
 eki('cm', '확인', V['SP_D'], 'Standard Procedures', '6분 전 · 433건'),
 eki('cm', '확인', V['AP_D'], '에이펙스', '17분 전 · 486건'),
 eki('cm', '확인', V['MR_D'], '마블 라이벌즈', '1시간 전 · 511건'),
 eki('cm', '확인', V['OW_SD'], '오버워치', '방금 전 · 328건'),
 eki('cm', '확인', V['DF_D'], '델타포스', '1시간 전 · 286건'),
 eki('mt', '확인', '', '', 'Web API 접속자 21종 · 상점 11종'),
 eki('na', '축 없음', '', '', '발로란트와 서든어택은 스팀 미등록'),
], [
 row('ARC', '아크 레이더스', '휴전 14일째 · Embark', B, 'GL1', '12/8~', '접속 43,726명', 'PvE · 여론', ('cm', 'mt'),
     [(V['ARC_TG'], 'PvE toggle 글'), (V['ARC_RC'], 'Reconsider 글'), (V['ARC_MP'], 'Marathon is proof 글'), (V['ARC_MO'], 'MassivelyOP 기사')]),
 row('MRT', '마라톤', '상시 PvE · Bungie', B, 'GL2', '12월~', '접속 14,628명', 'PvE · 구매', ('cm', 'mt'),
     [(V['MRT_PV'], 'PvE only 글'), (V['MRT_BUY'], 'hold till March 글'), (V['MRT_EX'], 'extraction 글'), (V['MRT_GI'], 'Game Informer 기사')]),
 row('WD', '워독스 (WARDOGS)', '휴무 21일째 · 보이콧', B, 'GL3', '12월~', '접속 39,364명', '휴무 · 치트', ('cm', 'mt'),
     [(V['WD_BO'], 'Boycott 글'), (V['WD_WK'], 'Who killed 글'), (V['WD_ST'], '상점')]),
 row('BF6', '배틀필드 6', '연휴 · 접속 감소 글', B, 'GL4', '12/19~', '접속 25,167명', '여론 · 지표', ('cm', 'mt'),
     [(V['BF_PC'], 'player count 글'), (V['BF_WK'], 'What KILLED 글'), (V['BF_BI'], 'BOT ICONS 글'), (V['BF_ST'], '상점')]),
])
p += launch('최근 나온 슈터와 곧 나올 일정을 한 표에 모읍니다. 평가 수와 접속자는 07시대에 읽었고, 괄호 안 값은 12/20 판입니다.', [
 launch_row('HG', 'HUNGER', '1인칭 약탈 슈팅', '출시', 't-new', '12.03', '앞서 해보기', 'GOOD FUN CORP', '평가 <b>5,140개</b> 중 <b>69%</b>(5,018개·69%) · 접속 <b>8,631명</b>(9,003명)', [(V['HG_ST'], 'pc', '스팀')]),
 launch_row('SP', 'Standard Procedures', '4인 팀 물리 PvP FPS', '출시', 't-new', '12.15', '미국 12.14', 'Hipton', '평가 <b>3,455개</b> 중 <b>92%</b>(2,989개·93%) · 접속 <b>6,005명</b>(6,659명) · 10% 할인', [(V['SP_ST'], 'pc', '스팀')]),
 launch_row('ME', 'Meat Engine', 'SF 레트로 FPS', '출시', 't-new', '12.16', 'IGDB 12.17', 'Involution Entertainment', '평가 <b>21개</b> 중 <b>90%</b>(19개·89%) · 8,680원', [(V['ME_ST'], 'pc', '스팀')]),
 launch_row('BIO', 'Bio-Breaker', '탑다운 웨이브 슈터', '출시', 't-new', '12.19', '상점 기준', 'Claire the Game Dev', '평가 <b>2개</b>(1개) · 2,250원', [(V['BIO_ST'], 'pc', '스팀')]),
 launch_row('1MZ', '1,000,000 Zombies', '4인 협동 좀비 슈터', '출시', 't-new', '12.20', 'IGDB 12.20', 'Nihat Temel', '평가 <b>3개</b> · 접속 <b>19명</b> · 6,630원 · 한국어 지원', [(V['MZ_ST'], 'pc', '스팀')]),
 launch_row('SB', 'Steel Bounty', '1인칭 메크 시뮬레이션', '예정', 't-live', '01.12', '2027년 · 앞서 해보기', 'Apoc · MicroProse', '출시까지 <b>22일</b> · 한국어 지원', [(V['SB_ST'], 'pc', '스팀')]),
 launch_row('TDF', 'THE DEAD FRONT', '4인 협동 좀비 방어 FPS', '예정', 't-live', '01.22', '2027년 · IGDB 12.30', 'Wildbyte', '캐시와 <b>23일</b> 차이 · 한국어 지원', [(V['TDF_ST'], 'pc', '스팀')]),
 launch_row('MRT', 'Marathon Free Starter Edition', '3월 Evolved와 함께', '발표', 't-live', '3월', '12.17 공지', 'Bungie', '접속 <b>14,628명</b>(14,904명) · 30일 평가 <b>2,796개</b> 중 <b>85%</b> · 한국어 373개 중 60%', [(V['MRT_ST'], 'pc', '스팀'), (V['MRT_NEWS'], 'home', '공식')]),
])
p += trend([
 tcard('SP', [('t-live', '긍정 92%'), ('t-warn', 'SMOG 불만')], 'Standard Procedures · Hipton', '평가는 3,455개로 늘고 긍정은 한 칸 내렸습니다.',
       '전날 2,989개이던 평가가 <b>3,455개</b>가 됐습니다. 긍정 비율은 93%에서 <b>92%</b>로 내렸습니다.<span class="lb"></span>활성 토론은 385건에서 <b>433건</b>으로 늘었습니다. 동시 접속은 6,005명입니다.',
       B['OBS1'], [(V['SP_ST'], '상점'), (V['SP_SM'], 'SMOG OP 글'), (V['SP_D'], '토론 목록')]),
 tcard('HG', [('t-warn', '긍정 69%'), ('t-live', 'PvE 논쟁')], 'HUNGER · 앞서 해보기 19일째', 'PvE 요구를 반박하는 글에 의견 45개가 붙었습니다.',
       '평가는 <b>5,140개</b>이고 긍정 비율은 69%로 전날과 같습니다.<span class="lb"></span>활성 토론은 1,099건입니다. 독한 PvP라는 글과 패드 지원 요구 글에는 반응이 73개씩 붙었습니다.',
       B['OBS2'], [(V['HG_ST'], '상점'), (V['HG_BEG'], 'PvE-beggars 글'), (V['HG_TOX'], 'toxic PVP 글')]),
 tcard('1MZ', [('t-new', '12/20 출시'), ('t-live', '접속 19명')], '1,000,000 Zombies · Nihat Temel', '상점 출시일이 12/20으로 올라 있습니다.',
       '4인 협동 좀비 슈터이고 가격은 <b>6,630원</b>입니다. 한국어를 지원합니다.<span class="lb"></span>평가는 <b>3개</b>라 점수가 아직 뜨지 않습니다.',
       B['OBS3'], [(V['MZ_ST'], '상점')]),
])
p += risks([
 risk(True, 'HIGH · 모드 분열', 'PvE를 넣을지 말지가 세 게임 토론을 갈랐습니다.', B['R1-무엇이'], B['R1-맥락'], B['R1-교훈']),
 risk(False, 'MID · 휴무 공백', '휴무 중인 워독스에 보이콧 글이 올라왔습니다.', B['R2-무엇이'], B['R2-맥락'], B['R2-교훈']),
])
p += acts([('모드별 이용 비중을 숫자로 공개합니다.', B['ACT1']), ('휴무 기간에도 신고 처리 현황을 고정 공지합니다.', B['ACT2'])])
p += caveat([
 ('측정', '접속자는 스팀 Web API로 07:35에 한 번 쟀습니다.<span class="lb"></span>월요일 아침 값을 일요일 아침과 견줬습니다.'),
 ('일정', 'IGDB 캐시(12/20 09:20)와 상점 날짜가 다른 게임은 1건입니다.<span class="lb"></span>THE DEAD FRONT가 23일 어긋났습니다.'),
 ('정정', '어제 판은 1,000,000 Zombies 상점 날짜를 12/21로 적었습니다.<span class="lb"></span>오늘 상점은 12/20 출시로 표기합니다.'),
 ('주장', '마라톤 접속이 4k에서 17k로 늘었다는 말은 스팀 이용자 글입니다.<span class="lb"></span>따로 검증하지 않았습니다.'),
 ('미확인', '서든어택 결승 결과 기사는 찾지 못했습니다.<span class="lb"></span>핫벤과 아카라이브는 오늘 열리지 않았습니다.'),
])
p += sources([
 ('스팀 토론', [(V['ARC_TG'], '아크 PvE toggle'), (V['ARC_RC'], '아크 Reconsider'), (V['ARC_OB'], '아크 PVE 질문'), (V['ARC_MP'], '아크 Marathon is proof'),
               (V['MRT_PV'], '마라톤 PvE only'), (V['MRT_BUY'], '마라톤 hold till March'), (V['MRT_EX'], '마라톤 extraction'),
               (V['WD_BO'], '워독스 Boycott'), (V['WD_WK'], '워독스 Who killed'),
               (V['BF_PC'], '배틀필드 6 player count'), (V['BF_WK'], '배틀필드 6 What KILLED'), (V['BF_BI'], '배틀필드 6 BOT ICONS'),
               (V['HG_BEG'], 'HUNGER PvE-beggars'), (V['HG_TOX'], 'HUNGER toxic PVP'), (V['SP_SM'], 'SP SMOG OP')]),
 ('스팀 상점·지표', [(V['ARC_ST'], '아크 레이더스'), (V['BF_ST'], '배틀필드 6'), (V['WD_ST'], '워독스'), (V['SP_ST'], 'Standard Procedures'), (V['HG_ST'], 'HUNGER'), (V['ME_ST'], 'Meat Engine'),
                    (V['BIO_ST'], 'Bio-Breaker'), (V['MZ_ST'], '1,000,000 Zombies'), (V['SB_ST'], 'Steel Bounty'), (V['TDF_ST'], 'THE DEAD FRONT'), (V['MRT_ST'], '마라톤'), (V['API'], '스팀 Web API')]),
 ('공식·기사', [(V['OW_PN'], '오버워치 12월 패치노트'), (V['BF_HOL'], '배틀필드 6 연휴 공지'), (V['MRT_NEWS'], '마라톤 소식'), (V['MRT_GI'], 'Game Informer 마라톤'), (V['ARC_MO'], 'MassivelyOP 아크'),
          (V['SA_1159'], '서든어택 12/20 이용제한'), (V['SA_CX'], '서든어택 교환권 오류'), (V['SA_KH'], '경향게임스 결승 예고'), (V['SA_L'], '서든어택 공지 목록')]),
 ('국내 커뮤니티', [(V['IV_PN'], '인벤 패치노트 글'), (V['IV_TK'], '인벤 탱커 글'), (V['IV_55'], '인벤 5대5 전환 글'), (V['IV_65'], '인벤 66→55 글'), (V['IV_B'], '인벤 오버워치 자유게시판'), (V['RW'], '루리웹 신설 게시판')]),
], 'No.165')
out = '/home/claude/w/fps-radar/reports/2026-12/FPS레이더_2026-12-21.html'
open(out, 'w', encoding='utf-8').write(build(D, B, p))
print('ok')
