# 공통 머리말/꼬리말을 붙여 3개 페이지를 만든다
from pathlib import Path

NAV = [("index.html", "홈"), ("menu.html", "메뉴"), ("about.html", "소개·오시는 길")]

def page(file, title, body):
    nav = "".join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == file else ""}>{t}</a>' for f, t in NAV)
    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><div class="wrap"><a class="logo" href="index.html">모퉁이 커피</a><nav>{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap">모퉁이 커피는 예시용 가상 카페입니다. 사진: <a href="https://unsplash.com">Unsplash</a></div></footer>
</body>
</html>
"""
    Path(file).write_text(html, encoding="utf-8", newline="\n")

def hero(img, alt, inner, cls=""):
    return f'<div class="hero {cls}"><img src="images/{img}.jpg" alt="{alt}"><div class="wrap">{inner}</div></div>'

def card(img, name, text):
    return f'<article class="card"><figure><img src="images/{img}.jpg" alt="{name}"></figure><div><h3>{name}</h3><p>{text}</p></div></article>'

def split(img, alt, inner, reverse=False):
    fig = f'<figure><img src="images/{img}.jpg" alt="{alt}"></figure>'
    text = f"<div>{inner}</div>"
    return f'<div class="wrap split">{text + fig if reverse else fig + text}</div>'

def items(rows):
    return '<ul class="menu">' + "".join(
        f"<li><span>{n}<small>{d}</small></span><b>{p}원</b></li>" for n, d, p in rows) + "</ul>"

page("index.html", "모퉁이 커피 | 골목 끝 작은 카페",
    hero("hero-window-table", "창가의 원목 테이블과 커피",
         '<h1>골목 모퉁이,<br>잠시 쉬어가는 자리</h1><p>직접 볶은 원두와 매일 아침 굽는 빵</p><a class="button" href="menu.html">메뉴 보기</a>')
    + '<section><div class="wrap"><h2>오늘의 추천</h2><p class="lead">가장 많이 찾으시는 세 가지입니다.</p><div class="grid">'
    + card("latte", "카페 라떼", "고소한 원두와 부드러운 우유")
    + card("iced-latte", "아이스 라떼", "진한 샷 위로 퍼지는 차가운 우유")
    + card("croissant", "버터 크루아상", "매일 아침 굽는 겹겹의 바삭함")
    + "</div></div></section>"
    + '<section class="dark">' + split("pour-over", "드립 커피를 내리는 모습",
         '<h2>천천히 내립니다</h2><p class="lead">주문을 받은 뒤 원두를 갈고 한 잔씩 내립니다. 조금 기다리시는 만큼 향이 살아납니다.</p><a class="button" href="about.html">카페 이야기</a>')
    + "</section>")

page("menu.html", "메뉴 | 모퉁이 커피",
    hero("together", "세 사람이 커피잔을 맞대는 모습", "<h1>메뉴</h1>", "short")
    + "<section>" + split("americano", "아메리카노 한 잔", "<h2>커피</h2>" + items([
        ("에스프레소", "진하고 묵직한 한 샷", "3,500"),
        ("아메리카노", "HOT / ICE", "4,500"),
        ("카페 라떼", "HOT / ICE", "5,000"),
        ("핸드 드립", "이달의 싱글 오리진", "6,500")])) + "</section>"
    + "<section>" + split("cheesecake", "블루베리 치즈케이크", "<h2>디저트</h2>" + items([
        ("버터 크루아상", "오전 8시에 처음 나옵니다", "4,200"),
        ("블루베리 치즈케이크", "한 조각", "6,500")]), reverse=True) + "</section>")

page("about.html", "소개·오시는 길 | 모퉁이 커피",
    hero("cafe-sign", "조명 간판이 걸린 카페 내부", "<h1>소개·오시는 길</h1>", "short")
    + "<section>" + split("beans", "로스팅한 커피 원두",
        '<h2>우리의 원두</h2><p class="lead">일주일에 두 번, 작은 양만 볶습니다. 갓 볶은 원두의 향을 가장 좋을 때 내어드리기 위해서입니다.</p>')
    + '</section><section class="dark"><div class="wrap"><h2>오시는 길</h2><dl class="info">'
    + "<dt>주소</dt><dd>서울시 예시구 모퉁이길 12 (가상 주소)</dd>"
    + "<dt>영업시간</dt><dd>평일 08:00 – 21:00<br>주말 10:00 – 22:00</dd>"
    + "<dt>휴무</dt><dd>매주 월요일</dd>"
    + "<dt>전화</dt><dd>02-000-0000 (가상 번호)</dd></dl></div></section>")
