# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, '/home/claude/w')
from lib import *
W = '/home/claude/w/p/'
B = blocks(W + 'out_b13a.txt', W + 'out_b13b.txt', W + 'out_b13c.txt')
D = '2026-12-13'
on = 'on'
p = masthead('2026년 12월 13일 (일)', '12/12(토) 07시대 – 12/13(일) 07시대', '사후 작성 · 12/14 15시대 확인')
p += f'<p class="lead">{B["LEAD"]}</p>\n'
p += ('<div class="notice"><span class="k">사후</span><span><b>12/13 자동 작업이 실행되지 않아 12/14 15:10에 이 판을 사후 작성했습니다.</b>'
      '<span class="lb"></span>스팀·인벤·서든어택은 12/14 15:11~15:30에 열었고 수치는 그때 값입니다.</span></div>\n')
p += kpis([
 ('', '진행 중 시즌·이벤트', '8건', A(U['MR_GG'], '라이벌즈 11.5') + '<span class="sep">·</span>' + A(U['MRT_IG'], '마라톤 무료 주간') + '<span class="sep">·</span>' + A(U['SA_L'], '서든 파이널시즌')),
 ('risk', '논란·리스크 신호', '배틀필드 6 봇 표시 삭제에 반발 글이 나왔습니다', 'High Roller 중단 <b>나흘째</b>입니다. <a href="#risk">상세 보기</a>'),
 ('', '대회', 'CS2 메이저 결승은 NAVI와 FURIA입니다', '4강 두 경기가 모두 <b>2:0</b>이었습니다. ' + A(U['CS2'], 'esports.gg')),
 ('', '국내 포커스', '오버워치 넥슨 운영 비판 글이 822회 읽혔습니다', '12/14 15시에 읽은 <b>조회수</b>입니다. ' + A(U['IV_NX'], '인벤')),
])
p += timeline('12/13', [
 ('12.13 일', True, [
  ('end', '종료', 'CS2 메이저 결승', 'NAVI와 FURIA가 맞붙습니다', '19시'),
  ('start', '시작', 'CS2 메이저 3·4위전', 'G2와 The One이 겨룹니다', '결승 전'),
  ('end', '종료', '서든어택 파이널 특별 채팅 이벤트', '끝납니다', '23:59까지'),
  (on, '진행', 'Halo Fest', '이틀째입니다', 'Firefight 시연'),
  ('end', '중단', '배틀필드 6 High Roller', '나흘째 멈춰 있습니다', '완전 수정 전까지'),
  (on, '진행', '오버워치 시즌 6 그림자 추적', '5일째입니다', '6대6 역할 고정'),
  (on, '진행', '아크 레이더스 휴전 조건', '6일째입니다', 'PvE 맵 순환'),
  (on, '진행', '워독스 개발진 휴무', '13일째입니다', '12월 한 달'),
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
])
p += heroes([
 hero(U['BF_BOT'], 'BF6', '01', '나흘째', '배틀필드 6 · EA', '봇 표시 아이콘을 돌려 달라는 글이 올라왔습니다', ('cm', 'mt'), B['UNDER1']),
 hero(U['IV_55'], 'OW', '02', '5일째', '오버워치2 · 블리자드', '넥슨 이관 뒤 제재가 느리다는 글이 이어졌습니다', ('cm', 'mt'), B['UNDER2']),
 hero(U['CS2'], 'CS2', '03', '결승', 'CS2 · 싱가포르 메이저', 'NAVI와 FURIA가 결승에서 만납니다', ('gl', 'na'), B['UNDER3']),
])
p += kr([
 row('OW', '오버워치2', '시즌 6 5일째 · 블리자드', B, 'KR1', '12/12 21:21~', '조회 822회', '여론 · 제재', ('cm', 'mt'),
     [(U['IV_NX'], '인벤 넥슨 운영 글'), (U['IV_55'], '인벤 55·66 글'), (U['IV_MP'], '인벤 메이플 콜라보 글')]),
 row('SA', '서든어택', '챔피언십 7회차 · 넥슨', B, 'KR2', '12/12 17:00', '제재 2명', '대회 · 이벤트', ('of', 'mt', 'na'),
     [(U['SA_CH'], '챔피언십 7회차 공지'), (U['SA_L'], '서든어택 공지 목록')]),
])
p += gl([
 eki('cm', '사후 확인', U['BF_D'], '배틀필드 6', '12/14 15시 열람 · 글 1건 본문'),
 eki('mt', '사후 확인', '', '', 'Web API 접속자·상점 평가는 12/14 값'),
 eki('gl', '매체만', '', '', 'CS2·헤일로 기사'),
 eki('na', '당일 미확인', '', '', '12/13 당일 스팀 토론은 열지 못했습니다'),
 eki('na', '축 없음', '', '', '발로란트와 서든어택은 스팀 미등록'),
], [
 row('BF6', '배틀필드 6', '봇 표시 반발 · EA', B, 'GL1', '12/13 00:42', '답글 19개', '운영 · 여론', ('cm', 'mt'),
     [(U['BF_BOT'], 'BOT ICONS 글'), (U['BF_MB'], 'Matchmaking + Bots 글'), (U['BF_HR'], 'High Roller 공지')]),
 row('CS2', 'Counter-Strike 2', '싱가포르 메이저 4강 · PGL', B, 'GL2', '12/12', '결승 12/13', '대회', ('gl',),
     [(U['CS2'], 'esports.gg 결선 결과')]),
 row('HALO', '헤일로 캠페인 에볼브드', 'Halo Fest · Firefight 예고', B, 'GL3', '12/12~13', '출시 12/15', '모드 · 발표', ('gl', 'mt'),
     [(U['HALO_P'], 'Halopedia Firefight'), (U['HALO_TT'], 'TweakTown 헤일로'), (U['HALO_ST'], '스팀 상점')]),
])
p += launch('최근 나온 슈터와 곧 나올 일정을 한 표에 모읍니다. 이 판은 사후 작성이라 평가 수와 접속자는 12/14 15시에 읽은 값입니다.', [
 launch_row('HG', 'HUNGER', '1인칭 약탈 슈팅', '출시', 't-new', '12.03', '앞서 해보기', 'GOOD FUN CORP', '평가 <b>4,274개</b> 중 <b>71%</b> · 접속 <b>5,555명</b>(12/14 값)', [(U['HG_ST'], 'pc', '스팀')]),
 launch_row('GE', 'Guns of Eschaton', '웨스턴 소울라이크 FPS', '출시', 't-new', '12.08', '루리웹 PC 12.09', 'Eschatology · 4Divinity', '평가 <b>551개</b> 중 <b>74%</b>(12/14 값) · 루리웹 신설 <b>2위</b>', [(U['GE_ST'], 'pc', '스팀')]),
 launch_row('MRT', 'Marathon · Symbiosis', '무료 주간 · 상시 PvE', '진행', 't-warn', '12.08~15', '무료 주간', 'Bungie', '12/8~9 최고 <b>50,538명</b>(SteamDB 인용 기사) · 12/14 15시 <b>17,238명</b>', [(U['MRT_ST'], 'pc', '스팀'), (U['MRT_A'], 'mail', '정리 기사')]),
 launch_row('HALO', 'Halo: Campaign Evolved', 'Firefight 무료 업데이트', '예정', 't-live', '12.15', 'IGDB 12.15 · 일치', '—', 'Halo Fest 12/12 영상 · 최근 30일 평가 <b>721개</b> 중 <b>80%</b>', [(U['HALO_ST'], 'pc', '스팀'), (U['HALO_P'], 'mail', '정리 기사')]),
 launch_row('MR', '마블 라이벌즈 시즌 12', '닥터 둠 플레이어블', '발표', 't-live', '01.08', 'TGA 공개', 'NetEase', '시즌 11.5 <b>사흘째</b> · 12/14 15시 접속 <b>53,259명</b>', [(U['MR_GM'], 'mail', '정리 기사')]),
 launch_row('TGA', 'The Game Awards 2026 결과', '2027 슈터 일정 공개', '발표', 't-live', '12.11', '09:30 KST', '—', '날짜가 나온 슈터 <b>4종</b>(2/4·2/16·4/7·5/27) · 시기만 나온 작품 <b>3종</b>', [(U['TGA_R'], 'mail', '정리 기사'), (U['TGA_O'], 'home', '공식')], grp=True),
])
p += trend([
 tcard('HG', [('t-warn', '긍정 71%'), ('t-live', '루리웹 4위')], '출시 11일째 · 한국어 미지원', 'HUNGER 긍정률은 71%로 집계됩니다.',
       '<b>12/3</b> 앞서 해보기로 나온 1인칭 약탈 슈팅입니다.<span class="lb"></span>12/14 15시에 읽은 평가는 <b>4,274개</b>입니다.<span class="lb"></span>"RIP Hunger" 글에는 답글 <b>41개</b>가 붙었습니다.',
       B['OBS1'], [(U['HG_ST'], 'HUNGER 상점'), (U['HG_RIP'], 'RIP Hunger 글')]),
 tcard('GE', [('t-warn', '긍정 74%'), ('t-live', '루리웹 2위')], '출시 6일째 · 한국어 자막', 'Guns of Eschaton 긍정률은 74%입니다.',
       '<b>12/8</b>에 나온 웨스턴 소울라이크 FPS로 한국어를 지원합니다.<span class="lb"></span>12/14 15시에 읽은 평가는 <b>551개</b>입니다.<span class="lb"></span>루리웹 신설 게시판 순위는 <b>2위</b>를 지켰습니다.',
       B['OBS2'], [(U['GE_ST'], 'Guns of Eschaton 상점'), ('https://bbs.ruliweb.com/game/87437', '루리웹 게시판')]),
 tcard('HALO', [('t-live', '12/15 예정'), ('t-new', '무료')], 'Halo Fest 12/12~13', '헤일로 Firefight 영상이 Halo Fest에서 나왔습니다.',
       '4인 PvE 모드가 <b>12/15</b> 모든 판본에 들어갑니다.<span class="lb"></span>PlayStation에서는 첫 공식 PvE 멀티플레이입니다.<span class="lb"></span>짧은 트레일러가 <b>12/12</b>에 공개됐습니다.',
       B['OBS3'], [(U['HALO_P'], 'Halopedia'), (U['HALO_TT'], 'TweakTown')]),
])
p += risks([
 risk(True, 'HIGH · 표시 삭제', '봇 표시가 사라진 것이 의도된 변경으로 받아들여졌습니다.', B['R1-무엇이'], B['R1-맥락'], B['R1-교훈']),
 risk(False, 'MID · 제재 불신', '오버워치 신고 피드백이 끊겼다는 불만이 쌓였습니다.', B['R2-무엇이'], B['R2-맥락'], B['R2-교훈']),
])
p += acts([('화면에서 정보를 빼는 변경은 먼저 알려야 합니다.', B['ACT1']), ('신고 처리 결과는 신고자에게 돌려줘야 합니다.', B['ACT2'])])
p += caveat([
 ('사후', '이 판은 12/13 자동 작업 결손분을 12/14 15시대에 사후 작성했습니다.<span class="lb"></span>조회수와 접속자는 그때 읽은 값이라 증감 계산에 쓰지 않았습니다.'),
 ('결과', 'CS2 결승은 이 판의 커버 이후에 열렸습니다.<span class="lb"></span>FURIA 3:1 승리는 사후 확인으로만 표에 적었습니다.'),
 ('미확인', '아카라이브와 루리웹 게임별 게시판은 열지 못했습니다.<span class="lb"></span>오버워치 제재에 관한 공식 답변도 보이지 않았습니다.'),
])
p += sources([
 ('스팀 토론', [(U['BF_BOT'], '배틀필드 6 BOT ICONS 글'), (U['BF_BOT2'], '배틀필드 6 Where are the bot icons 글'), (U['BF_MB'], '배틀필드 6 Matchmaking + Bots 글'), (U['BF_HR'], '배틀필드 6 High Roller 공지'), (U['HG_RIP'], 'HUNGER RIP 글')]),
 ('스팀 상점·지표', [(U['HG_ST'], 'HUNGER 상점'), (U['GE_ST'], 'Guns of Eschaton 상점'), (U['MRT_ST'], '마라톤 상점'), (U['HALO_ST'], '헤일로 캠페인 에볼브드 상점'), (U['API'], '스팀 Web API 현재 접속자')]),
 ('공식', [(U['SA_CH'], '서든어택 챔피언십 7회차 공지'), (U['SA_L'], '서든어택 공지사항 목록'), (U['TGA_O'], 'TGA 2026 일정')]),
 ('기사', [(U['CS2'], 'esports.gg CS2 메이저 결선'), (U['HALO_P'], 'Halopedia Firefight'), (U['HALO_TT'], 'TweakTown 헤일로 Firefight'), (U['MRT_A'], 'Rosenberry Rooms 마라톤'), (U['MR_GM'], 'Gematsu 라이벌즈 시즌 12'), (U['TGA_R'], 'Gameriv TGA 2026 정리')]),
 ('국내 커뮤니티', [(U['IV_NX'], '인벤 넥슨 운영 글'), (U['IV_55'], '인벤 55·66 글'), (U['IV_MP'], '인벤 메이플 콜라보 글'), (U['IV_B'], '인벤 오버워치 자유게시판'), (U['RW'], '루리웹 메인 신설 게시판')]),
], 'No.157')
open('/home/claude/w/fps-radar/reports/2026-12/FPS레이더_2026-12-13.html', 'w', encoding='utf-8').write(build(D, B, p))
print('ok')
