# -*- coding: utf-8 -*-
import re, json
ROOT = '/home/claude/w/fps-radar'
P = open(ROOT + '/reports/2026-12/FPS레이더_2026-12-11.html', encoding='utf-8').read()
HEAD0 = P[:P.find('<body')]
TAIL = P[P.find('</main>'):]

FS = 'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/'
AK = 'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/'
IMG = {
 'OW': FS + '2357570/26446ff05a359d4942e277f82fd347e89b275be3/header.jpg?t=1786471282',
 'BF6': FS + '2807960/c12d12ce3c7d217398d3fcad77427bfc9d57c570/header.jpg?t=1789484400',
 'WD': FS + '1867240/24c0b6c0621560e922fbed18545921e7eaa9036e/capsule_616x353.jpg?t=1794488577',
 'ARC': AK + '1808500/0e7ed146ffe377075b3ff5dd8bd930fb6e86a97a/capsule_616x353_alt_assets_10.jpg?t=1795511323',
 'MR': FS + '2767030/25b6ac0d0d85740ee9bf38462a19243e50c70648/capsule_616x353.jpg?t=1789119923',
 'HG': FS + '1752080/capsule_616x353.jpg?t=1796336786',
 'GE': FS + '3734220/d7bbf1a79027e0d819187cf7e17f785375887d1d/capsule_616x353.jpg?t=1796852535',
 'TBF': FS + '4653750/01164ac838c4305df20612eb3eddf57dd85cb893/capsule_616x353.jpg?t=1796052452',
 'SA': '../../assets/thumbs/sudden-attack.jpg',
 'CF': 'https://newsroom.smilegate.com/s3/board/20260608_01.jpg',
 'CS2': FS + '730/162664aa5da85f418105350c5d67ca565f6c3713/header.jpg?t=1784564069',
 'GTA6': 'https://images.igdb.com/igdb/image/upload/t_720p/cocv1v.jpg',
 'MRT': AK + '3065800/428cf02ab41c1fb89ff3cb1d4fd20df5f7bb8fda/capsule_616x353.jpg?t=1796939866',
 'HALO': AK + '2806050/70b74783e3c5b70276bd015c7662af1b6dd819f4/capsule_616x353.jpg?t=1786379031',
}
NAME = {'OW': 'OVERWATCH 2', 'BF6': 'BATTLEFIELD 6', 'WD': 'WARDOGS', 'ARC': 'ARC RAIDERS', 'MR': 'MARVEL RIVALS',
        'HG': 'HUNGER', 'GE': 'GUNS OF ESCHATON', 'TBF': 'THE BRAVE FEW', 'SA': '서든어택', 'CF': 'CROSSFIRE',
        'CS2': 'COUNTER-STRIKE 2', 'GTA6': 'THE GAME AWARDS 2026', 'MRT': 'MARATHON', 'HALO': 'HALO: CAMPAIGN EVOLVED',
        'TGA': 'THE GAME AWARDS 2026'}
SVG = {
 'pc': '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><rect x="1.5" y="2.5" width="13" height="9" rx="1.5"/><path d="M5.5 14h5M8 11.5V14"/></svg>',
 'home': '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M2 7.1 8 2.3l6 4.8v6.2a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1z"/><path d="M6.3 14.3V9.7h3.4v4.6"/></svg>',
 'mail': '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><rect x="1.5" y="3.3" width="13" height="9.4" rx="1.4"/><path d="m2.3 4.7 5.7 3.9 5.7-3.9"/></svg>',
}
BADGE = {'kr': 'KR·기사', 'gl': '글로벌·기사', 'cm': '커뮤니티', 'of': '공식', 'mt': '지표', 'na': '국내 반응 미확인'}


def A(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'


def ev(*ks):
    return '<span class="evrow">' + ''.join(f'<span class="ev {k}">{BADGE[k]}</span>' for k in ks) + '</span>'


def thumb(k, cls='thumb'):
    if k in IMG and IMG[k]:
        return f'<span class="{cls}" data-mono="{k}" data-name="{NAME.get(k,k)}"><img src="{IMG[k]}" alt=""></span>'
    return f'<span class="{cls} noimg" data-mono="{k}" data-name="{NAME.get(k,k)}"></span>'


def blocks(*files):
    out = {}
    for f in files:
        t = open(f, encoding='utf-8').read()
        for m in re.finditer(r'===(.+?)===\n(.*?)(?=\n===|\Z)', t, re.S):
            out[m.group(1).strip()] = m.group(2).strip()
    return out


def srcs(lst):
    return '<span class="src-inline">' + ' · '.join(A(u, t) for u, t in lst) + '</span>'


def row(k, name, em, B, pre, date, dsub, typ, badges, links):
    return (f'<tr>\n<td><div class="g-cell">{thumb(k)}<span class="g-name">{name}<em>{em}</em></span></div></td>\n'
            f'<td class="ev2"><button class="e2" type="button" aria-expanded="false"><span class="d1">{B[pre+"-d1"]}</span></button><span class="d2">{B[pre+"-d2"]}</span></td>\n'
            f'<td>{date}<span class="dsub">{dsub}</span></td>\n<td><span class="typ">{typ}</span></td>\n'
            f'<td>{ev(*badges)} {B[pre+"-반응"]}{srcs(links)}</td>\n</tr>')


def table(rows):
    return ('<div class="tablewrap"><table>\n<thead><tr><th>게임</th><th>이벤트 / 업데이트</th><th>날짜</th><th>유형</th><th>커뮤니티 반응 · 관전 포인트</th></tr></thead>\n<tbody>\n'
            + '\n'.join(rows) + '\n</tbody>\n</table></div>')


def lk(u, icon, label):
    return f'<a href="{u}" target="_blank" rel="noopener">{SVG[icon]}<span>{label}</span></a>'


def launch_row(k, name, em, tag, tagcls, dt, dtem, mk, sig, links, grp=False):
    L = '<br>'.join(lk(*x) for x in links) if links else '—'
    return (f'<tr{" class=\"grp\"" if grp else ""}>\n<td class="g"><div class="g-cell">{thumb(k)}<span class="g-name">{name}<em>{em}</em></span></div></td>\n'
            f'<td><span class="tag {tagcls}">{tag}</span></td>\n<td class="dt">{dt}<em>{dtem}</em></td>\n<td class="mk">{mk}</td>\n<td class="sig">{sig}</td>\n<td class="lk">{L}</td>\n</tr>')


def launch(sublead, rows):
    return ('<div class="sec" id="launch"><span class="idx">05</span><h2>신작 출시·발표</h2><span class="rule"></span></div>\n'
            f'<p class="sub-lead">{sublead}</p>\n<div class="tablewrap launch"><table>\n'
            '<colgroup><col class="c-g"><col class="c-s"><col class="c-d"><col class="c-m"><col class="c-sig"><col class="c-l"></colgroup>\n'
            '<thead><tr><th>게임</th><th>상태</th><th>날짜</th><th>개발 · 배급</th><th>관심 신호</th><th>링크</th></tr></thead>\n<tbody>\n'
            + '\n'.join(rows) + '\n</tbody>\n</table></div>')


def timeline(today_md, groups):
    """groups: [(dd 'MM.DD 요일', is_today, [(s_cls, s_txt, name, rest, win)])]"""
    total = sum(len(g[2]) for g in groups)
    h = [f'<div class="timeline">\n<h3>움직이는 일정 {total}건</h3>\n<p class="hint">날짜 머리를 누르면 그 날 일정을 접거나 펼칠 수 있습니다. 붉은 묶음이 오늘({today_md})입니다.</p>']
    for i, (dd, istoday, items) in enumerate(groups):
        op = ' open' if i < 2 else ''
        cls = 'dgroup today' if istoday else 'dgroup'
        tt = '<span class="dg-t">오늘</span>' if istoday else ''
        lis = ''.join(f'<li class="{"today" if istoday else ""}"><span class="s {c}">{s}</span><span class="t"><b>{n}</b> {r}<span class="win">{w}</span></span></li>' for c, s, n, r, w in items)
        h.append(f'<details class="{cls}"{op}>\n<summary><span class="dg-d">{dd}</span>{tt}<span class="dg-n">{len(items)}건</span></summary>\n<ol class="tl">{lis}</ol>\n</details>')
    return '<div class="sec" id="today"><span class="idx">01</span><h2>오늘의 일정</h2><span class="rule"></span></div>\n' + '\n'.join(h) + '\n</div>\n'


def hero(url, k, rank, flag, gm, h3, badges, under):
    return (f'<a class="hero" href="{url}" target="_blank" rel="noopener">\n<div class="shot" data-mono="{k}" data-name="{NAME.get(k,k)}">'
            + (f'<img src="{IMG[k]}" alt="">' if IMG.get(k) else '')
            + f'<span class="rank">{rank}</span><span class="flag n">{flag}</span><div class="over"><div class="gm">{gm}</div><h3>{h3}</h3></div></div>\n'
            f'<div class="under">{ev(*badges)} {under}</div>\n</a>')


def heroes(hs):
    return '<div class="sec" id="headline"><span class="idx">02</span><h2>오늘의 헤드라인</h2><span class="rule"></span></div>\n<section class="heroes">\n' + '\n'.join(hs) + '\n</section>\n'


EVKEY03 = '<div class="evkey"><b>근거 표기</b><span><span class="ev kr">KR·기사</span><span class="d">국내 매체</span></span><span><span class="ev gl">글로벌·기사</span><span class="d">해외 매체</span></span><span><span class="ev cm">커뮤니티</span><span class="d">원문 직접 확인</span></span><span><span class="ev of">공식</span><span class="d">공식 공지</span></span><span><span class="ev mt">지표</span><span class="d">수치</span></span><span><span class="ev na">국내 반응 미확인</span><span class="d">국내 소스 미확인</span></span></div>'


def kr(rows):
    return ('<div class="sec" id="kr"><span class="idx">03</span><h2>국내 포커스</h2><span class="rule"></span></div>\n'
            '<p class="sub-lead">국내 서비스·국내 배경 IP·국내 커뮤니티(<b>인벤·루리웹·아카라이브</b>) 반응 중심.</p>\n' + EVKEY03 + '\n' + table(rows) + '\n')


def gl(evkey_items, rows):
    k = '<div class="evkey">\n<b>오늘 연 해외 커뮤니티</b>\n' + '\n'.join(evkey_items) + '\n</div>'
    return ('<div class="sec" id="gl"><span class="idx">04</span><h2>글로벌 포커스</h2><span class="rule"></span></div>\n'
            '<p class="sub-lead">근거는 <b>스팀 커뮤니티 토론·리뷰 원문</b>과 <b>SiegeGG·Dot Esports·Liquipedia</b> 등 전문지, 그리고 공식 패치노트입니다.</p>\n' + k + '\n' + table(rows) + '\n')


def eki(cls, lab, url, name, d):
    a = A(url, name) if url else ''
    return f'<span><span class="ev {cls}">{lab}</span>{a}<span class="d">{d}</span></span>'


def tcard(k, chips, gm, h3, p, obs, links):
    ch = ''.join(f'<span class="tag {c}">{t}</span>' for c, t in chips)
    return (f'<div class="tcard">\n{thumb(k, "tbanner")}\n<div class="tin">\n<div class="chips">{ch}</div>\n<div class="gm">{gm}</div>\n'
            f'<h3>{h3}</h3><p>{p}</p>\n<div class="obs"><button class="e2" type="button" aria-expanded="false"><span class="k">관전 포인트</span></button><span class="d2">{obs}</span></div>\n'
            f'<div class="src">{" · ".join(A(u,t) for u,t in links)}</div>\n</div>\n</div>')


def trend(cards):
    return '<div class="sec" id="trend"><span class="idx">06</span><h2>신작 동향</h2><span class="rule"></span></div>\n<div class="trend-grid">\n' + '\n'.join(cards) + '\n</div>\n'


def risk(high, lvl, h3, r1, r2, lesson):
    return (f'<article class="risk{" high" if high else ""}"><div class="lvl">{lvl}</div><h3>{h3}</h3>'
            f'<div class="row"><span class="k">무엇이</span><span>{r1}</span></div><div class="row"><span class="k">맥락</span><span>{r2}</span></div>'
            f'<div class="lesson"><span class="k">우리 운영 교훈</span>{lesson}</div></article>')


def risks(items):
    return '<div class="sec" id="risk"><span class="idx">07</span><h2>리스크 신호와 운영 교훈</h2><span class="rule"></span></div>\n' + ''.join(items) + '\n'


def acts(items):
    s = ''.join(f'<article class="act"><div class="num">{i}</div><div><h3>{h}</h3><p>{p}</p></div></article>' for i, (h, p) in enumerate(items, 1))
    return '<div class="sec" id="action"><span class="idx">08</span><h2>CM 액션 제안</h2><span class="rule"></span></div>\n' + s + '\n'


def caveat(rows):
    return '<div class="caveat">\n<span class="k">유의사항</span>\n' + ''.join(f'<span class="crow"><b class="ck">{k}</b><span>{v}</span></span>' for k, v in rows) + '\n</div>\n'


def sources(groups, no):
    n = sum(len(v) for _, v in groups)
    lis = '\n'.join(f'<li><b>{k}</b>' + ' · '.join(A(u, t) for u, t in v) + '</li>' for k, v in groups)
    return (f'<!-- 09 출처 -->\n<details class="sources" id="sources" open>\n<summary>출처 링크 {n}건</summary>\n<div class="body">\n<ul>\n{lis}\n</ul>\n'
            f'<div class="colophon">\n<b>FPS 이벤트 동향 레이더</b> · 라이온하트 · 자동 생성 리포트 · {no}<br>\n'
            '모니터링: 루리웹 · 인벤 · 아카라이브 · 스팀 커뮤니티 · 해외 전문지 (국내+글로벌 병행)\n</div>\n</div>\n</details>\n</div>\n')


def masthead(datestr, cover, collect):
    return ('<body>\n<a class="skip" href="#main">본문 바로가기</a>\n<div id="prog" aria-hidden="true"></div>\n<header class="masthead">\n'
            '<button class="themebtn" id="themebtn" type="button" aria-pressed="false" title="화면 테마">\n<span class="lbltext">테마</span><span class="val" id="themelbl">LIGHT</span>\n</button>\n'
            '<div class="mh-inner">\n<p class="eyebrow"><span class="live"></span>FPS · 슈터 데일리 커뮤니티/이벤트 레이더</p>\n<h1>오늘의 FPS·슈터 동향 레이더</h1>\n<div class="meta">\n'
            f'<span>기준일 <b>{datestr}</b></span>\n<span class="cover-pill">커버기간: {cover}</span>\n<span>{collect}</span>\n</div>\n</div>\n</header>\n<main id="main">\n<div class="wrap">\n')


def kpis(items):
    out = []
    for cls, lbl, big, sub in items:
        out.append(f'<div class="kpi{" "+cls if cls else ""}"><div class="lbl">{lbl}</div><div class="big">{big}</div><div class="sub">{sub}</div></div>')
    return '<div class="kpis" id="summary">' + ''.join(out) + '</div>\n'


def build(date, B, parts):
    head = HEAD0.replace('2026-12-11', date)
    return head + parts + TAIL


# 공통 링크
U = dict(
 BF_HR='https://steamcommunity.com/app/2807960/discussions/0/652621963510068077/',
 BF_KI='https://steamcommunity.com/app/2807960/discussions/0/564794055139009742/',
 BF_BOT='https://steamcommunity.com/app/2807960/discussions/0/652621963510148938/',
 BF_BOT2='https://steamcommunity.com/app/2807960/discussions/0/652621963510192272/',
 BF_MB='https://steamcommunity.com/app/2807960/discussions/0/652621963510054034/',
 BF_PL='https://steamcommunity.com/app/2807960/discussions/0/652621963510164973/',
 BF_D='https://steamcommunity.com/app/2807960/discussions/',
 BF_EA='https://www.ea.com/games/battlefield/news/battlefield-6-community-update-snow-hits-the-strip',
 ARC_D='https://steamcommunity.com/app/1808500/discussions/',
 ARC_PUN='https://steamcommunity.com/app/1808500/discussions/0/652622279516166882/',
 ARC_CH='https://steamcommunity.com/app/1808500/discussions/0/652622279516152092/',
 ARC_KID='https://steamcommunity.com/app/1808500/discussions/0/652621963510132260/',
 WD_D='https://steamcommunity.com/app/1867240/discussions/',
 WD_CH='https://steamcommunity.com/app/1867240/discussions/0/574935109713661531/',
 WD_BUY='https://steamcommunity.com/app/1867240/discussions/0/574934781721206879/',
 WD_UN='https://steamcommunity.com/app/1867240/discussions/0/574935109713676406/',
 WD_ST='https://store.steampowered.com/app/1867240/?l=koreana',
 OW_D='https://steamcommunity.com/app/2357570/discussions/',
 OW_222='https://steamcommunity.com/app/2357570/discussions/0/574934781721332320/',
 OW_TANK='https://steamcommunity.com/app/2357570/discussions/0/574935109713614450/',
 HG_D='https://steamcommunity.com/app/1752080/discussions/0/',
 HG_RIP='https://steamcommunity.com/app/1752080/discussions/0/571557082000784962/',
 HG_MM='https://steamcommunity.com/app/1752080/discussions/0/571557410806805800/',
 HG_ST='https://store.steampowered.com/app/1752080/?l=koreana',
 GE_ST='https://store.steampowered.com/app/3734220/?l=koreana',
 TBF_ST='https://store.steampowered.com/app/4653750/?l=koreana',
 MRT_ST='https://store.steampowered.com/app/3065800/',
 MRT_A='https://www.rosenberryrooms.com/marathon-free-week-symbiosis-update-bring-back-thousands/',
 MRT_IG='https://news.instant-gaming.com/en/articles/23393-marathon-the-free-trial-will-take-place-from-december-8-to-15-2026',
 HALO_ST='https://store.steampowered.com/app/2806050/',
 HALO_P='https://www.halopedia.org/Firefight_Update',
 HALO_TT='https://www.tweaktown.com/news/114659/halo-ce-remake-firefight-confirmed-coming-in-new-free-winter-update/index.html',
 MR_GM='https://www.gematsu.com/2026/12/marvel-rivals-season-12-update-launches-january-8-2027',
 MR_GG='https://www.gosugamers.net/entertainment/news/79579-marvel-rivals-season-11-5-adds-dracula-as-vanguard-avengers-doomsday-mode-and-christmas-events',
 TGA_R='https://gameriv.com/the-game-awards-2026-winners-announcements-snubs/',
 TGA_O='https://thegameawards.com/news/tga-returns-december-10-2026',
 CF_FA='https://www.famitsu.com/article/202612/97023',
 CS2='https://esports.gg/news/counter-strike-2/playoffs-cs2-singapore-major-2026-results/',
 SA_PC='https://sa.nexon.com/news/notice/view.aspx?ArticleSN=150615',
 SA_PM='https://sa.nexon.com/news/notice/view.aspx?ArticleSN=150603',
 SA_RD='https://sa.nexon.com/news/notice/view.aspx?ArticleSN=150609',
 SA_CH='https://sa.nexon.com/news/notice/view.aspx?ArticleSN=150597',
 SA_L='https://sa.nexon.com/news/notice/list.aspx',
 IV_NX='https://www.inven.co.kr/board/overwatch/4538/5942644',
 IV_55='https://www.inven.co.kr/board/overwatch/4538/5942651',
 IV_MP='https://www.inven.co.kr/board/overwatch/4538/5942649',
 IV_66='https://www.inven.co.kr/board/overwatch/4538/5942674',
 IV_KT='https://www.inven.co.kr/board/overwatch/4538/5942698',
 IV_B='https://www.inven.co.kr/board/overwatch/4538?p=1',
 HOT='https://hot.inven.co.kr/',
 RW='https://bbs.ruliweb.com/',
 API='https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid=2357570',
)
