# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, '/home/claude/w')
from lib import *
W = '/home/claude/w/p/'
B = blocks(W + 'out_b12a.txt', W + 'out_b12b.txt', W + 'out_b12c.txt')
D = '2026-12-12'
on = 'on'
p = masthead('2026년 12월 12일 (토)', '12/11(금) 07시대 – 12/12(토) 07시대', '사후 작성 · 12/14 15시대 확인')
p += f'<p class="lead">{B["LEAD"]}</p>\n'
p += ('<div class="notice"><span class="k">사후</span><span><b>12/12 자동 작업이 실행되지 않아 12/14 15:10에 이 판을 사후 작성했습니다.</b>'
      '<span class="lb"></span>스팀·서든어택 홈페이지는 12/14 15:11~15:30에 열었습니다. 조회수와 접속자는 그때 읽은 값입니다.</span></div>\n')
p += kpis([
 ('', '진행 중 시즌·이벤트', '8건', A(U['MR_GG'], '라이벌즈 11.5') + '<span class="sep">·</span>' + A(U['MRT_IG'], '마라톤 무료 주간') + '<span class="sep">·</span>' + A(U['SA_L'], '서든 파이널시즌')),
 ('risk', '논란·리스크 신호', 'High Roller가 완전 수정 전까지 꺼집니다', '중단 <b>사흘째</b>입니다. <a href="#risk">상세 보기</a>'),
 ('', '신작 발표', 'TGA에서 2027년 슈터 출시일 4개가 나왔습니다', 'Metro 2039는 <b>2/4</b>입니다. ' + A(U['TGA_R'], '정리 기사')),
 ('', '국내 포커스', '크로스파이어가 2027년 출시를 알렸습니다', 'TGA 무대에서 <b>새 영상</b>을 냈습니다. ' + A(U['CF_FA'], '파미통')),
])
p += timeline('12/12', [
 ('12.12 토', True, [
  ('start', '시작', 'CS2 메이저 4강', 'NAVI–G2, FURIA–The One이 맞붙습니다', '18시 첫 경기'),
  ('start', '시작', '서든어택 챔피언십 7회차', '열립니다', '17시'),
  ('start', '시작', 'Halo Fest', '이틀 일정으로 열립니다', '12/12~13'),
  ('end', '중단', '배틀필드 6 High Roller', '사흘째 멈춰 있습니다', '완전 수정 전까지'),
  (on, '진행', '오버워치 시즌 6 그림자 추적', '나흘째입니다', '6대6 역할 고정'),
  (on, '진행', '마블 라이벌즈 시즌 11.5', '이틀째입니다', '드라큘라 합류'),
  (on, '진행', '아크 레이더스 휴전 조건', '5일째입니다', 'PvE 맵 순환'),
  (on, '진행', '마라톤 무료 주간', '5일째입니다', '12/15까지'),
 ]),
 ('12.13 일', False, [
  ('end', '종료', 'CS2 메이저 결승', '열립니다', '19시'),
  ('end', '종료', '서든어택 파이널 특별 채팅 이벤트', '끝납니다', '23:59까지'),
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
 hero(U['TGA_R'], 'GTA6', '01', 'TGA', 'TGA 2026 · 시상식 결과', '2027년 슈터 출시일이 줄줄이 공개됐습니다', ('gl', 'na'), B['UNDER1']),
 hero(U['BF_HR'], 'BF6', '02', '사흘째', '배틀필드 6 · EA', 'High Roller가 완전 수정 전까지 꺼집니다', ('of', 'cm'), B['UNDER2']),
 hero(U['CS2'], 'CS2', '03', '8강', 'CS2 · 싱가포르 메이저', 'Vitality가 8강에서 탈락했습니다', ('gl', 'na'), B['UNDER3']),
])
p += kr([
 row('CF', '크로스파이어', 'TGA 공개 · 스마일게이트 IP', B, 'KR1', '12/11 09:30', '2027년 출시', '발표', ('gl', 'na'),
     [(U['CF_FA'], '파미통 크로스파이어'), (U['TGA_R'], 'Gameriv TGA 정리')]),
 row('SA', '서든어택', '넥슨 플랫폼 점검 · 넥슨', B, 'KR2', '12/11 11:30~', '공지 108,296회', '점검 · 공지', ('of', 'mt', 'na'),
     [(U['SA_PM'], '넥슨 플랫폼 점검 공지'), (U['SA_RD'], '서든라디오 임시점검 공지'), (U['SA_L'], '서든어택 공지 목록')]),
])
p += gl([
 eki('cm', '사후 확인', U['BF_D'], '배틀필드 6', '12/14 15시 열람 · 공지 2건 본문'),
 eki('mt', '사후 확인', '', '', 'Web API 접속자는 12/14 15:11 값'),
 eki('gl', '매체만', '', '', 'TGA·라이벌즈·CS2 기사'),
 eki('na', '당일 미확인', '', '', '12/12 당일 스팀 토론은 열지 못했습니다'),
 eki('na', '축 없음', '', '', '발로란트와 서든어택은 스팀 미등록'),
], [
 row('BF6', '배틀필드 6', 'High Roller 사흘째 · EA', B, 'GL1', '12/10~', '공지 12/12 05:31', '운영 · 장애', ('cm', 'of'),
     [(U['BF_HR'], 'High Roller 공지'), (U['BF_KI'], '알려진 문제 고정글'), (U['BF_EA'], 'EA 커뮤니티 업데이트')]),
 row('MR', '마블 라이벌즈', '시즌 11.5 · 닥터 둠 공개', B, 'GL2', '12/11~', '시즌 12 1/8', '시즌 · 발표', ('gl', 'mt'),
     [(U['MR_GG'], 'GosuGamers 시즌 11.5'), (U['MR_GM'], 'Gematsu 시즌 12')]),
 row('CS2', 'Counter-Strike 2', '싱가포르 메이저 8강 · PGL', B, 'GL3', '12/11', '4강 대진 확정', '대회', ('gl', 'mt'),
     [(U['CS2'], 'esports.gg 결선 결과')]),
])
p += launch('최근 나온 슈터와 곧 나올 일정을 한 표에 모읍니다. 이 판은 사후 작성이라 평가 수와 접속자는 12/14 15시에 읽은 값입니다.', [
 launch_row('HG', 'HUNGER', '1인칭 약탈 슈팅', '출시', 't-new', '12.03', '앞서 해보기', 'GOOD FUN CORP', '평가 <b>4,274개</b> 중 <b>71%</b> · 접속 <b>5,555명</b>(12/14 값)', [(U['HG_ST'], 'pc', '스팀')]),
 launch_row('GE', 'Guns of Eschaton', '웨스턴 소울라이크 FPS', '출시', 't-new', '12.08', '루리웹 PC 12.09', 'Eschatology · 4Divinity', '평가 <b>551개</b> 중 <b>74%</b>(12/14 값) · 12/11 판 <b>385개</b>', [(U['GE_ST'], 'pc', '스팀')]),
 launch_row('MRT', 'Marathon · Symbiosis', '무료 주간 · 상시 PvE', '진행', 't-warn', '12.08~15', '무료 주간', 'Bungie', '12/8~9 최고 <b>50,538명</b>(SteamDB 인용 기사) · 12/7 <b>4,385명</b>', [(U['MRT_ST'], 'pc', '스팀'), (U['MRT_A'], 'mail', '정리 기사')]),
 launch_row('HALO', 'Halo: Campaign Evolved', 'Firefight 무료 업데이트', '예정', 't-live', '12.15', 'IGDB 12.15 · 일치', '—', '4인 PvE · PlayStation 첫 공식 PvE 멀티 · 최근 30일 평가 <b>721개</b> 중 <b>80%</b>', [(U['HALO_ST'], 'pc', '스팀'), (U['HALO_TT'], 'mail', '정리 기사')]),
 launch_row('MR', '마블 라이벌즈 시즌 12', '닥터 둠 플레이어블', '발표', 't-live', '01.08', 'TGA 공개', 'NetEase', '시즌 11.5 시작 <b>다음 날</b> 공개 · 12/11 07:35 접속 <b>53,196명</b>', [(U['MR_GM'], 'mail', '정리 기사')]),
 launch_row('CF', '크로스파이어', '3인칭 싱글플레이 액션', '발표', 't-live', '2027', '날짜 미정', "That's No Moon · 스마일게이트", 'TGA 새 영상 · 한국 IP 확정작 <b>3종</b> 중 하나', [(U['CF_FA'], 'mail', '정리 기사')]),
 launch_row('TGA', 'The Game Awards 2026 결과', '2027 슈터 일정 공개', '발표', 't-live', '12.11', '09:30 KST', '—', '날짜가 나온 슈터 <b>4종</b>(2/4·2/16·4/7·5/27) · 시기만 나온 작품 <b>3종</b>', [(U['TGA_R'], 'mail', '정리 기사'), (U['TGA_O'], 'home', '공식')], grp=True),
])
p += trend([
 tcard('TGA', [('t-live', '2027 일정'), ('t-warn', '2월 2종')], 'TGA 2026 · 12/11 발표', 'TGA에서 2027년 슈터 출시일 4개가 나왔습니다.',
       'Metro 2039는 <b>2/4</b>, Witchfire 1.0은 <b>2/16</b>에 나옵니다.<span class="lb"></span>Exodus는 <b>4/7</b>, Back 4 Blood 2는 <b>5/27</b>로 잡혔습니다.<span class="lb"></span>올해의 게임은 GTA VI가 받았습니다.',
       B['OBS1'], [(U['TGA_R'], 'Gameriv TGA 정리'), (U['TGA_O'], 'TGA 공식')]),
 tcard('MRT', [('t-warn', '무료 주간'), ('t-live', '12/15 종료')], '무료 5일째 · Bungie', '마라톤 무료 주간이 5일째 이어집니다.',
       'Symbiosis 업데이트로 상시 PvE 모드가 들어왔습니다.<span class="lb"></span>기사가 인용한 SteamDB 최고는 <b>50,538명</b>입니다.<span class="lb"></span>업데이트 전날인 12/7은 <b>4,385명</b>이었습니다.',
       B['OBS2'], [(U['MRT_A'], 'Rosenberry Rooms 기사'), (U['MRT_IG'], 'Instant Gaming 일정')]),
 tcard('HALO', [('t-live', '12/15 예정'), ('t-new', '무료')], 'Halo Fest 12/12~13', '헤일로 Firefight가 사흘 뒤 무료로 나옵니다.',
       '4인 PvE 모드가 <b>12/15</b> 모든 판본에 들어갑니다.<span class="lb"></span>PlayStation에서는 첫 공식 PvE 멀티플레이입니다.<span class="lb"></span>Halo Fest 현장에서는 미리 해 볼 수 있습니다.',
       B['OBS3'], [(U['HALO_P'], 'Halopedia'), (U['HALO_TT'], 'TweakTown')]),
])
p += risks([
 risk(True, 'HIGH · 콘텐츠 중단', 'High Roller가 완전 수정 전까지 오프라인으로 남습니다.', B['R1-무엇이'], B['R1-맥락'], B['R1-교훈']),
 risk(False, 'MID · 공지 지연', '넥슨 플랫폼 점검 공지가 시작 3분 뒤에 올라왔습니다.', B['R2-무엇이'], B['R2-맥락'], B['R2-교훈']),
])
p += acts([('점검 공지는 반드시 시작 전에 올려야 합니다.', B['ACT1']), ('경쟁작 출시 달력을 1~2월 기준으로 다시 그려야 합니다.', B['ACT2'])])
p += caveat([
 ('사후', '이 판은 12/12 자동 작업 결손분을 12/14 15시대에 사후 작성했습니다.<span class="lb"></span>조회수와 접속자는 그때 읽은 값이라 증감 계산에 쓰지 않았습니다.'),
 ('미확인', '12/12 당일 인벤·루리웹·아카라이브 목록은 열지 못했습니다.<span class="lb"></span>국내 반응은 미확인으로 표시했습니다.'),
 ('시각', '스팀 공지 시각은 한국 시각으로 표시된 화면 값을 옮겼습니다.<span class="lb"></span>TGA 결과는 Gameriv 정리를 따랐습니다.'),
])
p += sources([
 ('스팀 토론', [(U['BF_HR'], '배틀필드 6 High Roller 공지'), (U['BF_KI'], '배틀필드 6 알려진 문제 고정글')]),
 ('스팀 상점·지표', [(U['HG_ST'], 'HUNGER 상점'), (U['GE_ST'], 'Guns of Eschaton 상점'), (U['MRT_ST'], '마라톤 상점'), (U['HALO_ST'], '헤일로 캠페인 에볼브드 상점'), (U['API'], '스팀 Web API 현재 접속자')]),
 ('공식', [(U['SA_PM'], '넥슨 플랫폼 점검 공지'), (U['SA_RD'], '서든라디오 임시점검 공지'), (U['SA_L'], '서든어택 공지사항 목록'), (U['BF_EA'], '배틀필드 6 커뮤니티 업데이트'), (U['TGA_O'], 'TGA 2026 일정')]),
 ('기사', [(U['TGA_R'], 'Gameriv TGA 2026 정리'), (U['CF_FA'], '파미통 크로스파이어'), (U['MR_GG'], 'GosuGamers 라이벌즈 11.5'), (U['MR_GM'], 'Gematsu 라이벌즈 시즌 12'),
           (U['CS2'], 'esports.gg CS2 메이저 결선'), (U['MRT_A'], 'Rosenberry Rooms 마라톤'), (U['MRT_IG'], 'Instant Gaming 마라톤 일정'), (U['HALO_P'], 'Halopedia Firefight'), (U['HALO_TT'], 'TweakTown 헤일로 Firefight')]),
], 'No.156')
open('/home/claude/w/fps-radar/reports/2026-12/FPS레이더_2026-12-12.html', 'w', encoding='utf-8').write(build(D, B, p))
print('ok')
