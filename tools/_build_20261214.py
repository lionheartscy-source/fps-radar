# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, '/home/claude/w')
from lib import *
W = '/home/claude/w/p/'
B = blocks(W + 'out_t1.txt', W + 'out_t2.txt', W + 'out_t3.txt')
D = '2026-12-14'

p = masthead('2026년 12월 14일 (월)', '12/13(일) 07시대 – 12/14(월) 15시대', '스팀·웹 15시대 수집')
p += f'<p class="lead">{B["LEAD"]}</p>\n'
p += ('<div class="notice"><span class="k">신선도</span><span><b>스팀·인벤·루리웹·서든어택은 15:11~15:30에 직접 열었습니다.</b>'
      '<span class="lb"></span>인벤 목록은 ?p=1로 불러 14:56 글까지 보였습니다. 주말 흐름은 12/12·12/13 판에 실었습니다.</span></div>\n')
p += kpis([
 ('', '진행 중 시즌·이벤트', '8건', A(U['MR_GG'], '라이벌즈 11.5') + '<span class="sep">·</span>' + A(U['MRT_IG'], '마라톤 무료 주간') + '<span class="sep">·</span>' + A(U['SA_L'], '서든 파이널시즌')),
 ('risk', '논란·리스크 신호', '서든어택 채팅이 귓속말까지 테스트에 연동됩니다', 'CBT는 <b>12/21</b> 시작입니다. <a href="#risk">상세 보기</a>'),
 ('', '신작 반응', 'Guns of Eschaton 평가 551개 중 74%가 긍정입니다', '12/11 판 <b>79%</b>에서 내렸습니다. ' + A(U['GE_ST'], '상점')),
 ('', '국내 포커스', '오버워치 6대6 비판 글이 616회 읽혔습니다', '핫벤 <b>51위</b>에 올랐습니다. ' + A(U['IV_66'], '인벤')),
])
on = 'on'
p += timeline('12/14', [
 ('12.14 월', True, [
  ('start', '발표', '넥슨·삼성 PlayConnect', '사전 안내가 11시에 올라왔습니다', '서든어택 채팅 연동'),
  ('end', '중단', '배틀필드 6 High Roller', '5일째 멈춰 있습니다', '다음 주 초 변경'),
  (on, '진행', '오버워치 시즌 6 그림자 추적', '6일째입니다', '6대6 역할 고정'),
  (on, '진행', '마블 라이벌즈 시즌 11.5', '나흘째입니다', '드라큘라 합류'),
  (on, '진행', '아크 레이더스 휴전 조건', '7일째입니다', 'PvE 맵 순환'),
  (on, '진행', '마라톤 무료 주간', '7일째입니다', '내일 종료'),
  (on, '진행', '서든어택 파이널시즌', '5일째입니다', '12/10 시작'),
  (on, '진행', '워독스 개발진 휴무', '14일째입니다', '12월 한 달'),
 ]),
 ('12.15 화', False, [
  ('start', '시작', '헤일로 캠페인 에볼브드 Firefight', '무료로 열립니다', '4인 PvE'),
  ('end', '종료', '마라톤 무료 주간', '끝납니다', 'Symbiosis'),
 ]),
 ('12.17 목', False, [
  ('start', '시작', '마블 라이벌즈 Doomsday 모드', '열립니다', 'UTC 기준'),
  ('end', '종료', '서든어택 NMIXX 스페셜·겨울 빙고', '끝납니다', '점검 전'),
 ]),
 ('12.19 토', False, [('start', '시작', '서든어택 챔피언십 결승', '쇼케이스와 함께 열립니다', '잠실 DN 콜로세움')]),
 ('12.21 월', False, [('start', '시작', 'PlayConnect CBT', '1/20까지 이어집니다', '09시 시작')]),
 ('12.23 수', False, [('end', '종료', '서든어택 다이너마트·얼음깨기', '끝납니다', '점검 전')]),
 ('01.08 금', False, [('start', '시작', '마블 라이벌즈 시즌 12', '닥터 둠과 열립니다', 'TGA 공개')]),
])
p += heroes([
 hero(U['SA_PC'], 'SA', '01', '공지', '서든어택 · 넥슨&삼성', 'PlayConnect 테스트에 귓속말까지 연동됩니다', ('of', 'mt', 'na'), B['UNDER1']),
 hero(U['BF_HR'], 'BF6', '02', '5일째', '배틀필드 6 · EA', 'High Roller가 완전 수정 전까지 오프라인입니다', ('of', 'cm', 'mt'), B['UNDER2']),
 hero(U['MRT_A'], 'MRT', '03', '내일 종료', '마라톤 · Bungie', '무료 주간이 내일 끝나고 동접은 17,238명입니다', ('gl', 'mt', 'na'), B['UNDER3']),
])
p += kr([
 row('SA', '서든어택', 'PlayConnect CBT · 넥슨&삼성', B, 'KR1', '12/14 11:00', '공지 347회', '연동 · 공지', ('of', 'mt', 'na'),
     [(U['SA_PC'], 'PlayConnect 사전 안내'), (U['SA_L'], '서든어택 공지 목록')]),
 row('OW', '오버워치2', '시즌 6 6일째 · 블리자드', B, 'KR2', '12/9~', '접속 40,265명', '여론 · 제재', ('cm', 'mt'),
     [(U['IV_66'], '인벤 6:6 글'), (U['IV_55'], '인벤 55·66 글'), (U['IV_NX'], '인벤 넥슨 운영 글'), (U['IV_KT'], '인벤 13:58 글'), (U['OW_222'], '스팀 2-2-2 글')]),
])
p += gl([
 eki('cm', '확인', U['BF_D'], '배틀필드 6', '22분 전부터 · 주제 1,020건'),
 eki('cm', '확인', U['ARC_D'], '아크 레이더스', '방금 전부터 · 주제 1,569건'),
 eki('cm', '확인', U['WD_D'], '워독스', '2분 전부터 · 주제 1,899건'),
 eki('cm', '확인', U['HG_D'], 'HUNGER', '방금 전부터 · 주제 914건'),
 eki('cm', '확인', U['OW_D'], '오버워치', '53분 전부터 · 주제 292건'),
 eki('cm', '확인', 'https://steamcommunity.com/app/2767030/discussions/', '마블 라이벌즈', '9분 전부터 · 주제 550건'),
 eki('mt', '확인', '', '', 'Web API 접속자 18종 · 상점 9종'),
 eki('gl', '매체만', '', '', '마라톤·헤일로·TGA 기사'),
 eki('na', '제외', '', '', 'Guns of Eschaton·마라톤 토론'),
 eki('na', '축 없음', '', '', '발로란트와 서든어택은 스팀 미등록'),
], [
 row('BF6', '배틀필드 6', 'High Roller 5일째 · EA', B, 'GL1', '12/10~', '접속 14,338명', '운영 · 장애', ('cm', 'of', 'mt'),
     [(U['BF_HR'], 'High Roller 공지'), (U['BF_KI'], '알려진 문제 고정글'), (U['BF_BOT'], 'BOT ICONS 글'), (U['BF_PL'], 'BRING BACK THE PLAYERS 글')]),
 row('ARC', '아크 레이더스', '휴전 7일째 · Embark', B, 'GL2', '12/8~', '접속 22,725명', '모드 · 여론', ('cm', 'mt'),
     [(U['ARC_PUN'], 'Stop punishing PvE 글'), (U['ARC_CH'], 'Cheers Embark 글'), (U['ARC_KID'], 'PvE toggle 논쟁 글')]),
 row('WD', '워독스 (WARDOGS)', '휴무 14일째 · 치트 글', B, 'GL3', '12/1~', '접속 21,131명', '운영 · 여론', ('cm', 'mt'),
     [(U['WD_CH'], 'cheating 글'), (U['WD_UN'], 'uninstalled 글'), (U['WD_BUY'], 'should I buy it 글'), (U['WD_ST'], '워독스 상점')]),
 row('MRT', '마라톤', '무료 주간 7일째 · Bungie', B, 'GL4', '12/8~12/15', '접속 17,238명', '체험 · 지표', ('gl', 'mt'),
     [(U['MRT_A'], 'Rosenberry Rooms 무료 주간'), (U['MRT_IG'], 'Instant Gaming 일정'), (U['MRT_ST'], '마라톤 상점')]),
])
p += launch('최근 나온 슈터와 곧 나올 일정을 한 표에 모읍니다. 평가 수와 접속자는 15:11~15:30에 읽었고, 괄호 안 값은 12/11 판입니다.', [
 launch_row('TBF', 'The Brave Few', '2차대전 폭격기 협동 슈팅', '출시', 't-new', '12.01', 'IGDB 11.30', 'Indub', '평가 <b>429개</b> 중 <b>64%</b>(390개·62%) · 접속 <b>27명</b>', [(U['TBF_ST'], 'pc', '스팀')]),
 launch_row('HG', 'HUNGER', '1인칭 약탈 슈팅', '출시', 't-new', '12.03', '앞서 해보기', 'GOOD FUN CORP', '평가 <b>4,274개</b> 중 <b>71%</b>(3,656개·73%) · 접속 <b>5,555명</b> · 루리웹 신설 <b>4위</b>', [(U['HG_ST'], 'pc', '스팀')]),
 launch_row('GE', 'Guns of Eschaton', '웨스턴 소울라이크 FPS', '출시', 't-new', '12.08', '루리웹 PC 12.09', 'Eschatology · 4Divinity', '평가 <b>551개</b> 중 <b>74%</b>(385개·79%) · 접속 <b>512명</b> · 루리웹 신설 <b>2위</b>', [(U['GE_ST'], 'pc', '스팀')]),
 launch_row('MRT', 'Marathon · Symbiosis', '무료 주간 · 상시 PvE', '진행', 't-warn', '12.08~15', '무료 주간', 'Bungie', '접속 <b>17,238명</b> · 최근 30일 평가 <b>2,288개</b> 중 <b>86%</b> · 50% 할인', [(U['MRT_ST'], 'pc', '스팀'), (U['MRT_IG'], 'mail', '정리 기사')]),
 launch_row('HALO', 'Halo: Campaign Evolved', 'Firefight 무료 업데이트', '예정', 't-live', '12.15', 'IGDB 12.15 · 일치', '—', '본편 최근 30일 평가 <b>721개</b> 중 <b>80%</b> · 전체 <b>13,741개</b> 중 <b>61%</b>', [(U['HALO_ST'], 'pc', '스팀'), (U['HALO_P'], 'mail', '정리 기사')]),
 launch_row('MR', '마블 라이벌즈 시즌 12', '닥터 둠 플레이어블', '발표', 't-live', '01.08', 'TGA 공개', 'NetEase', '오늘 15:11 접속 <b>53,259명</b> · 시즌 11.5 시작 <b>나흘째</b>', [(U['MR_GM'], 'mail', '정리 기사')]),
 launch_row('TGA', 'The Game Awards 2026 결과', '2027 슈터 일정 공개', '발표', 't-live', '12.11', '09:30 KST', '—', '2027 날짜가 나온 슈터 <b>4종</b>(2/4·2/16·4/7·5/27) · 시기만 나온 작품 <b>3종</b>', [(U['TGA_R'], 'mail', '정리 기사'), (U['TGA_O'], 'home', '공식')], grp=True),
])
p += trend([
 tcard('HG', [('t-warn', '긍정 71%'), ('t-live', '루리웹 4위')], '출시 12일째 · 한국어 미지원', '출시 12일째 HUNGER 긍정률이 71%로 내려왔습니다.',
       '<b>12/3</b> 앞서 해보기로 나온 1인칭 약탈 슈팅입니다.<span class="lb"></span>평가는 <b>4,274개</b>로 늘었고 긍정 비율은 73%에서 <b>71%</b>가 됐습니다.<span class="lb"></span>15:11 동접은 <b>5,555명</b>이고 활성 토론은 <b>914건</b>입니다.<span class="lb"></span>"RIP Hunger" 글에 답글 <b>41개</b>가 붙었습니다.',
       B['OBS1'], [(U['HG_ST'], 'HUNGER 상점'), (U['HG_RIP'], 'RIP Hunger 글'), (U['HG_MM'], '매칭 기능 글')]),
 tcard('GE', [('t-warn', '긍정 74%'), ('t-live', '루리웹 2위')], '출시 7일째 · 한국어 자막', 'Guns of Eschaton 긍정률이 74%로 내렸습니다.',
       '<b>12/8</b>에 나온 웨스턴 소울라이크 FPS로 한국어를 지원합니다.<span class="lb"></span>평가는 385개에서 <b>551개</b>로 늘었습니다.<span class="lb"></span>긍정 비율은 79%에서 <b>74%</b>로 떨어졌습니다.<span class="lb"></span>15:11 동접은 <b>512명</b>입니다.',
       B['OBS2'], [(U['GE_ST'], 'Guns of Eschaton 상점'), ('https://bbs.ruliweb.com/game/87437', '루리웹 게시판')]),
 tcard('TGA', [('t-live', '2027 일정'), ('t-warn', '2월 2종')], 'TGA 2026 · 12/11 발표', 'TGA에서 2027년 슈터 출시일이 줄줄이 나왔습니다.',
       'Metro 2039는 <b>2/4</b>, Witchfire 1.0은 <b>2/16</b>에 나옵니다.<span class="lb"></span>Exodus는 <b>4/7</b>, Back 4 Blood 2는 <b>5/27</b>로 잡혔습니다.<span class="lb"></span>Turok: Origins는 봄, 크로스파이어는 2027년이라고만 밝혔습니다.<span class="lb"></span>올해의 게임은 GTA VI가 받았습니다.',
       B['OBS3'], [(U['TGA_R'], 'Gameriv TGA 정리'), (U['CF_FA'], '파미통 크로스파이어')]),
])
p += risks([
 risk(True, 'HIGH · 데이터 연동', '서든어택 채팅이 귓속말까지 외부 테스트에 연동됩니다.', B['R1-무엇이'], B['R1-맥락'], B['R1-교훈']),
 risk(False, 'MID · 콘텐츠 중단', 'High Roller 작전이 5일째 복구 날짜 없이 멈춰 있습니다.', B['R2-무엇이'], B['R2-맥락'], B['R2-교훈']),
])
p += acts([('데이터 연동 공지는 대상과 제외 방법을 함께 적어야 합니다.', B['ACT1']), ('무기한 중단 공지에는 다음 갱신 날짜를 박아야 합니다.', B['ACT2'])])
p += caveat([
 ('측정', '동시 접속은 스팀 Web API로 15:11에 한 번 잰 값입니다.<span class="lb"></span>12/11 판은 07:35에 재서 시각이 달라 증감은 적지 않았습니다.'),
 ('일정', 'IGDB 캐시(12/14 09:20)의 향후 2주 슈터는 거의 소규모작이라 뺐습니다.<span class="lb"></span>헤일로 Firefight 12/15는 상점·위키 날짜와 맞아 오차는 0건입니다.'),
 ('결손', '12/12·12/13 판은 자동 작업 미실행으로 이번에 사후 작성했습니다.<span class="lb"></span>주말 수치는 그 두 판에 "12/14 15시 값"으로 표시했습니다.'),
 ('미확인', '아카라이브와 서든어택 자유게시판은 열지 않았습니다.<span class="lb"></span>PlayConnect에 대한 국내 이용자 반응은 아직 확인하지 못했습니다.'),
])
p += sources([
 ('스팀 토론', [(U['BF_HR'], '배틀필드 6 High Roller 공지'), (U['BF_KI'], '배틀필드 6 알려진 문제 고정글'), (U['BF_BOT'], '배틀필드 6 BOT ICONS 글'), (U['BF_PL'], '배틀필드 6 BRING BACK THE PLAYERS 글'),
               (U['ARC_PUN'], '아크 Stop punishing PvE 글'), (U['ARC_CH'], '아크 Cheers Embark 글'), (U['ARC_KID'], '아크 PvE toggle 논쟁 글'),
               (U['WD_CH'], '워독스 cheating 글'), (U['WD_UN'], '워독스 uninstalled 글'), (U['WD_BUY'], '워독스 should I buy it 글'),
               (U['HG_RIP'], 'HUNGER RIP 글'), (U['HG_MM'], 'HUNGER 매칭 기능 글'), (U['OW_222'], '오버워치 2-2-2 글'), (U['OW_TANK'], '오버워치 tank role 글')]),
 ('스팀 상점·지표', [(U['WD_ST'], '워독스 상점'), (U['HG_ST'], 'HUNGER 상점'), (U['GE_ST'], 'Guns of Eschaton 상점'), (U['TBF_ST'], 'The Brave Few 상점'), (U['MRT_ST'], '마라톤 상점'), (U['HALO_ST'], '헤일로 캠페인 에볼브드 상점'), (U['API'], '스팀 Web API 현재 접속자')]),
 ('공식', [(U['SA_PC'], '서든어택 PlayConnect 사전 안내'), (U['SA_L'], '서든어택 공지사항 목록'), (U['BF_EA'], '배틀필드 6 커뮤니티 업데이트'), (U['TGA_O'], 'TGA 2026 일정')]),
 ('기사', [(U['MRT_A'], 'Rosenberry Rooms 마라톤 무료 주간'), (U['MRT_IG'], 'Instant Gaming 마라톤 일정'), (U['HALO_P'], 'Halopedia Firefight Update'), (U['HALO_TT'], 'TweakTown 헤일로 Firefight'),
           (U['MR_GM'], 'Gematsu 라이벌즈 시즌 12'), (U['TGA_R'], 'Gameriv TGA 2026 정리'), (U['CF_FA'], '파미통 크로스파이어')]),
 ('국내 커뮤니티', [(U['HOT'], '핫벤'), (U['IV_66'], '인벤 6:6 글'), (U['IV_55'], '인벤 55·66 글'), (U['IV_NX'], '인벤 넥슨 운영 글'), (U['IV_KT'], '인벤 13:58 글'), (U['IV_B'], '인벤 오버워치 자유게시판'), (U['RW'], '루리웹 메인 신설 게시판')]),
], 'No.158')
open('/home/claude/w/fps-radar/reports/2026-12/FPS레이더_2026-12-14.html', 'w', encoding='utf-8').write(build(D, B, p))
print('ok')
