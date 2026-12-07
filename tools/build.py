#!/usr/bin/env python3
"""Збирає HTML-сторінки сайту Мандрівник UA.

Запуск з кореня репозиторію:  python3 tools/build.py
Готові .html лежать у корені — GitHub Pages віддає їх як є.
"""
import os
import urllib.parse as up
import sys

sys.path.insert(0, os.path.dirname(__file__))
from art import icon, SCENES, avatar  # noqa: E402
from data import COMPANY, SLOGAN, PRICE_DATE, SALES, rows, money  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC_NAME = "прайс-лист.docx"
DOC_URL = "docs/" + up.quote(DOC_NAME)

NAV = [("index.html", "Головна"), ("about.html", "Про нас"),
       ("prices.html", "Наші ціни"), ("contacts.html", "Контакти")]

WAVE = ('<svg class="wave" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true">'
        '<path d="M0 60V30c120-20 240-30 360-20s240 30 360 30 240-20 360-30 240 0 360 20v30Z" fill="#0a3d40"/></svg>')


def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#14b8a6">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/logo.png">
<link rel="icon" type="image/png" sizes="64x64" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Unbounded:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
'''


def header(active):
    act = ' class="active" aria-current="page"'
    links = "\n".join(f'<a href="{h}"{act if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="header">
<div class="wrap header__in">
  <a class="brand" href="index.html" aria-label="{COMPANY} — на головну">
    <img src="assets/img/logo-sm.png" alt="Логотип {COMPANY}" width="300" height="220">
    <span><b>Мандрівник <span>UA</span></b><small>авторські тури та страхування</small></span>
  </a>
  <button class="burger" aria-label="Меню" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav class="nav">
    {links}
    <a class="btn btn--orange btn--sm" href="contacts.html#form">Підібрати тур</a>
  </nav>
</div>
</header>
'''


def footer():
    return f'''<footer class="footer">
{WAVE}
<div class="wrap">
  <div class="footer__grid">
    <div>
      <a class="brand" href="index.html"><img src="assets/img/logo-sm.png" alt="" width="300" height="220"><span><b>Мандрівник <span>UA</span></b><small>з 2016 року</small></span></a>
      <p class="footer__slogan">{SLOGAN}</p>
      <p style="font-size:.92rem;margin:0">Авторські тури, екзотичні подорожі, вікенди Європою та туристичне страхування.</p>
    </div>
    <div><h4>Сторінки</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
    <div><h4>Подорожі</h4><ul><li><a href="prices.html#price">Тури Україною</a></li><li><a href="prices.html#price">Вікенди Європою</a></li><li><a href="prices.html#price">Екзотика</a></li><li><a href="prices.html#price">Страхування</a></li></ul></div>
    <div><h4>Зв'язок</h4><ul>
      <li><a href="tel:+380443907215">{SALES['phone']}</a></li>
      <li><a href="mailto:hello@mandrivnyk.ua">hello@mandrivnyk.ua</a></li>
      <li>Пн–Пт 9:00–19:00, Сб 10:00–16:00</li>
    </ul></div>
  </div>
  <div class="footer__bottom"><span>© <span data-year>2026</span> {COMPANY}. Усі права захищено.</span><span>Навчальний проєкт · Практична робота 7</span></div>
</div>
</footer>
<script src="assets/js/main.js"></script>
</body>
</html>
'''


def page_hero(eyebrow, title, text, crumb, deco="globe"):
    return f'''<section class="page-hero">
<div class="wrap">
  <div class="crumbs"><a href="index.html">Головна</a> / {crumb}</div>
  <span class="eyebrow">{eyebrow}</span>
  <h1>{title}</h1>
  <p>{text}</p>
</div>
<div class="page-hero__deco">{icon(deco)}</div>
</section>
'''


def write(name, html):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("→", name)


# ======================= ГОЛОВНА =======================
def build_index():
    dests = [
        ("mountains", "Карпати", "Авторський тур · 5 днів", "Хіт сезону"),
        ("city", "Відень і Прага", "Вікенд Європою · 4 дні", "Вікенд"),
        ("beach", "Шрі-Ланка і Балі", "Екзотика · 10–12 днів", "Екзотика"),
        ("aurora", "Ісландія", "Північне сяйво · 6 днів", "Новинка"),
    ]
    dest_html = "\n".join(
        f'''<a class="dest__item reveal d{i % 4}" href="prices.html#price">{SCENES[s]("d" + str(i))}
  <span class="tag">{tag}</span>
  <div class="dest__label"><b>{t}</b><span>{sub}</span></div></a>'''
        for i, (s, t, sub, tag) in enumerate(dests))

    body = f'''<main>
<section class="hero">
<div class="wrap hero__grid">
  <div class="reveal">
    <span class="eyebrow">Туристична агенція з 2016 року</span>
    <h1>Подорожі, <span class="line2">які пам'ятаєш</span></h1>
    <div class="slogan">{SLOGAN}</div>
    <p class="lead">Авторські тури Україною, екзотичні мандрівки, яскраві вікенди Європою та надійне туристичне страхування — усе в одних дбайливих руках.</p>
    <div class="hero__actions">
      <a class="btn btn--orange" href="prices.html">Переглянути ціни {icon("arrow")}</a>
      <a class="btn btn--ghost" href="about.html">Знайомство з нами</a>
    </div>
    <div class="hero__badges">
      <div><b>12 000+</b> щасливих мандрівників</div>
      <div><b>46</b> країн у маршрутах</div>
    </div>
  </div>
  <div class="hero__art reveal d2">
    <div class="hero__sun"></div>
    <img class="hero__logo" src="assets/img/logo-600.webp" alt="Логотип Мандрівник UA — бірюзова валізка Валі" width="600" height="440">
    <div class="sticker sticker--1"><i>{icon("shield")}</i>Страховка в подарунок</div>
    <div class="sticker sticker--2"><i>{icon("plane")}</i>Вильоти щотижня</div>
  </div>
</div>
</section>

<section class="section">
<div class="wrap grid-2 welcome">
  <div class="welcome__media reveal">
    <div class="photo-frame">{SCENES["seacity"]("w")}</div>
    <div class="floating-note"><b>98%</b><span>клієнтів повертаються до нас за новою подорожжю</span></div>
  </div>
  <div class="reveal d1">
    <span class="eyebrow">Вітаємо!</span>
    <h2>Привіт, мандрівнику! Ми — <span class="accent">Мандрівник UA</span></h2>
    <p>Ми створюємо подорожі, які не схожі на шаблонні пакетні тури. Кожен маршрут наші гіди спершу проходять самі: перевіряють готелі, куштують місцеву кухню, шукають краєвиди, про які не пишуть у путівниках.</p>
    <p>У нашому портфелі — авторські тури Карпатами та Львовом, екзотичні подорожі до Шрі-Ланки, Балі й Танзанії, а також короткі вікенди Європою для тих, хто хоче перезавантажитися за кілька днів.</p>
    <p>А щоб ви мандрували спокійно, ми самі підберемо туристичне страхування — від базового поліса до захисту активного відпочинку. Наш талісман, бірюзова валізка <b>Валі</b>, вже чекає на нову пригоду!</p>
  </div>
</div>
</section>

<section class="section section--sand">
<div class="wrap">
  <div class="section-head center reveal">
    <span class="eyebrow">Чому саме ми</span>
    <h2>Три причини мандрувати з нами</h2>
    <p class="lead">Ми відповідаємо за кожну деталь — від першої консультації до повернення додому.</p>
  </div>
  <div class="grid-3">
    <div class="card reveal"><div class="icon">{icon("compass")}</div><h3>Авторські маршрути</h3><p>Кожен тур розроблений і перевірений нашими гідами. Жодних «конвеєрних» екскурсій — лише живі історії та локальні місця.</p></div>
    <div class="card reveal d1"><div class="icon icon--orange">{icon("shield")}</div><h3>Страхування під ключ</h3><p>Підбираємо поліс під ваш маршрут і хобі. Підтримка 24/7 у будь-якій країні світу, навіть о 3-й ночі.</p></div>
    <div class="card reveal d2"><div class="icon icon--sun">{icon("heart")}</div><h3>Сервіс з турботою</h3><p>Особистий менеджер на зв'язку протягом усієї подорожі, гнучка розстрочка та гарантія найкращої ціни.</p></div>
  </div>
</div>
</section>

<section class="section">
<div class="wrap">
  <div class="section-head split reveal">
    <div><span class="eyebrow">Популярні напрямки</span><h2>Куди вирушимо цього разу?</h2></div>
    <a class="btn btn--ghost" href="prices.html">Усі тури та ціни {icon("arrow")}</a>
  </div>
  <div class="dest">{dest_html}</div>
</div>
</section>

<section class="section" style="padding-top:0">
<div class="wrap">
  <div class="stats reveal">
    <div><b data-count="10" data-suffix="">10</b><span>років на ринку</span></div>
    <div><b data-count="12000" data-suffix="+">12 000+</b><span>задоволених клієнтів</span></div>
    <div><b data-count="46">46</b><span>країн у маршрутах</span></div>
    <div><b data-count="320" data-suffix="+">320+</b><span>авторських турів</span></div>
  </div>
</div>
</section>

<section class="section" style="padding-top:20px">
<div class="wrap">
  <div class="cta reveal">
    <div>
      <h2>Готові до нової пригоди?</h2>
      <p>Подивіться актуальний прайс-лист: тури, страхування та додаткові послуги з цінами з ПДВ і без.</p>
      <div class="hero__actions">
        <a class="btn btn--orange" href="prices.html">Наші ціни {icon("arrow")}</a>
        <a class="btn btn--ghost" href="contacts.html">Зв'язатися</a>
      </div>
    </div>
    <img class="cta__img" src="assets/img/logo-600.webp" alt="Логотип Мандрівник UA" width="600" height="440">
  </div>
</div>
</section>
</main>
'''
    write("index.html", head(f"{COMPANY} — авторські тури та подорожі | {SLOGAN}",
                             "Мандрівник UA: авторські тури Україною, екзотичні подорожі, вікенди Європою та туристичне страхування.")
          + header("index.html") + body + footer())


# ======================= ПРО НАС =======================
def build_about():
    team = [
        ("Олена Коваль", "Засновниця та CEO", "Об'їхала 58 країн і перетворила хобі на справу життя.",
         avatar("#f4c7a1", "#6b3e1f", "#14b8a6", "#ffe3b0", 3)),
        ("Андрій Мельник", "Керівник авторських турів", "Гірський гід, автор маршрутів Карпатами та Ісландією.",
         avatar("#e9b48a", "#2b1d14", "#ff7a1a", "#c8f1ec", 0)),
        ("Ірина Шевчук", "Відділ страхування", "8 років у страхуванні, знає все про поліси для активного відпочинку.",
         avatar("#f6d0b0", "#b5651d", "#0b7f78", "#fff0e4", 1)),
        ("Максим Бондар", "Менеджер з продажу", "Підбере тур під будь-який бюджет і розкаже про кожен готель.",
         avatar("#d9a07a", "#3a2a20", "#ffc83d", "#e7f8f6", 2)),
    ]
    team_html = "\n".join(
        f'''<article class="person reveal d{i}"><div class="person__photo">{av}</div>
<div class="person__body"><h3>{n}</h3><div class="role">{r}</div><p>{d}</p></div></article>'''
        for i, (n, r, d, av) in enumerate(team))

    partners = [("plane", "AirWays UA"), ("shield", "Uniqa Travel"), ("globe", "UNWTO Member"),
                ("award", "ISO 9001:2015"), ("star", "Booking Partner")]
    partners_html = "".join(f'<div class="partner reveal">{icon(ic)}{n}</div>' for ic, n in partners)

    body = page_hero("Про компанію", "Ми робимо світ <span style=\"color:var(--sun)\">ближчим</span>",
                     "Знайомтеся з командою, яка вже 10 років створює подорожі з душею: як ми працюємо, які технології використовуємо і хто стоїть за кожним маршрутом.",
                     "Про нас", "compass") + f'''<main>
<section class="section">
<div class="wrap grid-2">
  <div class="reveal">
    <span class="eyebrow">Наша історія</span>
    <h2>Від однієї валізи до 46 країн</h2>
    <div class="timeline">
      <div class="timeline__item"><b>2016</b><h3>Перший авторський тур</h3><p>Олена Коваль веде 12 друзів Карпатськими полонинами — так народжується «Мандрівник UA».</p></div>
      <div class="timeline__item"><b>2018</b><h3>Вікенди Європою</h3><p>Запускаємо короткі тури до Відня, Праги та Будапешта для тих, хто цінує час.</p></div>
      <div class="timeline__item"><b>2021</b><h3>Власне страхування</h3><p>Відкриваємо відділ туристичного страхування разом із надійними партнерами.</p></div>
      <div class="timeline__item"><b>2024</b><h3>Екзотика</h3><p>Шрі-Ланка, Балі, Танзанія — маршрути, які ми тестували самі місяцями.</p></div>
      <div class="timeline__item"><b>2026</b><h3>12 000 мандрівників</h3><p>Офіси в Києві, Львові та Одесі й понад 320 авторських турів.</p></div>
    </div>
  </div>
  <div class="reveal d1">
    <span class="eyebrow">Як ми працюємо</span>
    <h2>Офіс, технології та контроль якості</h2>
    <p>Наш головний офіс у Києві — це креативний простір, де народжуються маршрути: велика карта світу на всю стіну, бібліотека путівників і кавовий куточок для клієнтів.</p>
    <div class="grid-3" style="grid-template-columns:1fr;gap:16px;margin-top:22px">
      <div class="card" style="padding:22px 24px;display:flex;gap:18px;align-items:flex-start"><div class="icon" style="margin:0;flex:none">{icon("globe")}</div><div><h3>Онлайн-платформа бронювання</h3><p>Миттєве підтвердження місць у готелях і на рейсах, електронні документи в смартфоні.</p></div></div>
      <div class="card" style="padding:22px 24px;display:flex;gap:18px;align-items:flex-start"><div class="icon icon--orange" style="margin:0;flex:none">{icon("headset")}</div><div><h3>Підтримка 24/7</h3><p>Чат-бот у Telegram і живий менеджер, який відповість у будь-якому часовому поясі.</p></div></div>
      <div class="card" style="padding:22px 24px;display:flex;gap:18px;align-items:flex-start"><div class="icon icon--sun" style="margin:0;flex:none">{icon("check")}</div><div><h3>Перевірка кожного маршруту</h3><p>Гід особисто тестує тур перед продажем, а після кожної поїздки ми збираємо відгуки.</p></div></div>
    </div>
  </div>
</div>
</section>

<section class="section section--sand">
<div class="wrap">
  <div class="section-head center reveal">
    <span class="eyebrow">Керівництво</span>
    <h2>Команда, що стоїть за успіхом</h2>
    <p class="lead">Люди, які знають, як зробити вашу подорож бездоганною.</p>
  </div>
  <div class="team">{team_html}</div>
</div>
</section>

<section class="section" id="presentation">
<div class="wrap">
  <div class="section-head split reveal">
    <div><span class="eyebrow">Презентація</span><h2>Мандрівник UA за 11 слайдів</h2>
    <p class="lead" style="margin:0">Хто ми, що пропонуємо та чому нам довіряють. Слайди перемикаються автоматично — або гортайте стрілками.</p></div>
  </div>
  <div class="embed reveal">
    <iframe src="presentation/index.html?autoplay=1&amp;embed=1" title="Презентація компанії Мандрівник UA" loading="lazy" allowfullscreen></iframe>
  </div>
  <div class="embed-bar">
    <span>Автоперемикання кожні 6 секунд · ← → для навігації</span>
    <a class="btn btn--teal btn--sm" href="presentation/index.html" target="_blank" rel="noopener">Відкрити на весь екран {icon("external")}</a>
  </div>
</div>
</section>

<section class="section section--sand" style="padding-top:70px;padding-bottom:70px">
<div class="wrap">
  <div class="section-head center reveal" style="margin-bottom:30px"><span class="eyebrow">Партнери та сертифікати</span><h2>Нам довіряють</h2></div>
  <div class="partners">{partners_html}</div>
</div>
</section>
</main>
'''
    write("about.html", head(f"Про нас — {COMPANY}", "Історія, команда та презентація туристичної компанії Мандрівник UA.")
          + header("about.html") + body + footer())


# ======================= НАШІ ЦІНИ =======================
def price_table_html():
    out = []
    for kind, val in rows():
        if kind == "group":
            out.append(f'<tr class="group"><td colspan="7">{val}</td></tr>')
        else:
            n, code, name, unit, price, avail, cls = val
            out.append(
                f'<tr><td>{n}</td><td class="code">{code}</td><td>{name}</td><td class="unit">{unit}</td>'
                f'<td class="num">{money(price)}</td><td class="num"><b>{money(price * 1.2)}</b></td>'
                f'<td><span class="status status--{cls}">{avail}</span></td></tr>')
    return "\n".join(out)


def build_prices():
    offers = [
        ("mountains", "Карпатські полонини", "5 днів пішки й верхи, ночівлі в колибах, бануш на вогні та світанок на Петросі.", 15000),
        ("city", "Вікенд у Відні", "Шенбрунн, Опера, штрудель у кав'ярні «Централь» і вечірня прогулянка Рінгштрасе.", 22680),
        ("beach", "Шрі-Ланка", "Чайні плантації, сафарі з леопардами, потяг до Елли та тиждень біля океану.", 76800),
    ]
    offers_html = "\n".join(
        f'''<article class="offer reveal d{i}"><div class="offer__top">{SCENES[s]("o" + str(i)).replace('viewBox="0 0 300 400"', 'viewBox="0 120 300 200"')}</div>
<div class="offer__body"><h3>{t}</h3><p>{d}</p><div class="offer__price"><small>від, з ПДВ</small><b>{money(p).replace(",00", "")} ₴</b></div></div></article>'''
        for i, (s, t, d, p) in enumerate(offers))

    body = page_hero("Прайс-лист", "Наші ціни",
                     f"Прозорі ціни без дрібного шрифту. Актуальний прайс-лист станом на {PRICE_DATE}: тури, страхування та додаткові послуги.",
                     "Наші ціни", "card") + f'''<main>
<section class="section">
<div class="wrap">
  <div class="section-head center reveal"><span class="eyebrow">Умови</span><h2>Оплата, документи та знижки</h2></div>
  <div class="grid-4 terms">
    <div class="card reveal"><div class="icon">{icon("card")}</div><h3>Оплата</h3><p>Картою онлайн, за рахунком для компаній або готівкою в офісі. Розстрочка 0% до 4 місяців.</p></div>
    <div class="card reveal d1"><div class="icon icon--orange">{icon("truck")}</div><h3>Документи</h3><p>Електронні ваучери за 24 години. Друковані документи — Новою поштою безкоштовно.</p></div>
    <div class="card reveal d2"><div class="icon icon--sun">{icon("percent")}</div><h3>Знижки</h3><p>−5% при ранньому бронюванні за 60 днів, −7% для груп від 6 осіб, −10% постійним клієнтам.</p></div>
    <div class="card reveal d3"><div class="icon">{icon("gift")}</div><h3>Бонус</h3><p>Базова туристична страховка — у подарунок до кожного туру Європою.</p></div>
  </div>
</div>
</section>

<section class="section section--sand">
<div class="wrap">
  <div class="section-head split reveal">
    <div><span class="eyebrow">Найпопулярніше</span><h2>Пропозиції сезону</h2></div>
  </div>
  <div class="offers">{offers_html}</div>
</div>
</section>

<section class="section" id="price">
<div class="wrap">
  <div class="section-head center reveal">
    <span class="eyebrow">Документ</span>
    <h2>Прайс-лист</h2>
    <p class="lead">Документ відкривається прямо на сторінці — без запиту доступу. Його також можна завантажити у форматі Word.</p>
  </div>
  <div class="doc-viewer reveal">
    <div class="doc-toolbar">
      <div class="file"><i>DOC</i><div>{DOC_NAME}<small>Документ Word · 20 позицій · станом на {PRICE_DATE}</small></div></div>
      <div class="tools">
        <a class="btn btn--ghost btn--sm" href="{DOC_URL}" download>{icon("download")} Завантажити</a>
        <button class="btn btn--teal btn--sm" onclick="window.print()">{icon("doc")} Друк</button>
      </div>
    </div>
    <div class="paper">
      <div class="paper__head">
        <img src="assets/img/logo-sm.png" alt="Логотип Мандрівник UA">
        <div>
          <h3>{COMPANY}</h3>
          <p><b>{SALES["dept"]}</b>: {SALES["phone"]}, {SALES["phone2"]}<br>
          E-mail: {SALES["email"]} · {SALES["address"]}</p>
        </div>
      </div>
      <h4>ПРАЙС-ЛИСТ</h4>
      <div class="date">на тури та послуги станом на {PRICE_DATE}</div>
      <div class="table-scroll">
      <table class="price-table">
        <thead><tr><th>№ з/п</th><th>Артикул</th><th>Найменування товару або послуги</th><th>Од. виміру</th><th>Ціна без ПДВ, грн</th><th>Ціна з ПДВ, грн</th><th>Наявність / Примітка</th></tr></thead>
        <tbody>
{price_table_html()}
        </tbody>
      </table>
      </div>
      <p class="paper__foot">Ціни вказано в гривнях. ПДВ — 20%. Вартість турів зазначено за одну особу при двомісному розміщенні; авіапереліт для закордонних турів розраховується окремо. Пропозиція не є публічною офертою.</p>
    </div>
  </div>
</div>
</section>
</main>
'''
    write("prices.html", head(f"Наші ціни — {COMPANY}", "Прайс-лист Мандрівник UA: авторські тури, вікенди Європою, екзотика та страхування.")
          + header("prices.html") + body + footer())


# ======================= КОНТАКТИ =======================
def map_src(q):
    return "https://maps.google.com/maps?q=" + up.quote(q) + "&z=16&hl=uk&output=embed"


def build_contacts():
    locs = [
        ("1", "#ff7a1a", "Головний офіс", "Київ", "вул. Велика Васильківська, 72, Київ",
         "Консультації, продаж турів, страхування. Пн–Пт 9:00–19:00, Сб 10:00–16:00"),
        ("2", "#14b8a6", "Фірмовий магазин подорожей", "Львів", "площа Ринок, 10, Львів",
         "Подарункові сертифікати, туристичне спорядження, видача документів. Щодня 10:00–20:00"),
        ("3", "#e0a400", "Склад спорядження і логістика", "Одеса", "вул. Дерибасівська, 12, Одеса",
         "Оренда наметів, SUP-дошок та валіз для турів. Пн–Сб 9:00–18:00"),
    ]
    maps_html = "\n".join(
        f'''<div class="map-box reveal d{i}">
<iframe src="{map_src(addr)}" title="Карта: {title}, {city}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
<div class="map-box__body"><h3><span class="pin" style="background:{col}"><span>{n}</span></span>{title}</h3>
<p><b>{city}, {addr.rsplit(",", 1)[0]}</b><br>{note}</p></div></div>'''
        for i, (n, col, title, city, addr, note) in enumerate(locs))

    body = page_hero("Контакти", "Давайте спланувати подорож",
                     "Зателефонуйте, напишіть або завітайте в гості — каву та карту світу ми вже підготували.",
                     "Контакти", "pin") + f'''<main>
<section class="section">
<div class="wrap">
  <div class="contact-cards">
    <div class="contact-card reveal"><h3><span class="dot"></span>Відділ продажу</h3>
      <ul>
        <li>{icon("phone")}<span><a href="tel:+380443907215">{SALES["phone"]}</a><br><a href="tel:+380675124088">{SALES["phone2"]}</a></span></li>
        <li>{icon("mail")}<a href="mailto:{SALES["email"]}">{SALES["email"]}</a></li>
        <li>{icon("clock")}<span>Пн–Пт 9:00–19:00<br>Сб 10:00–16:00, Нд — вихідний</span></li>
      </ul></div>
    <div class="contact-card reveal d1"><h3><span class="dot dot--teal"></span>Відділ страхування</h3>
      <ul>
        <li>{icon("phone")}<a href="tel:+380443907216">+38 (044) 390-72-16</a></li>
        <li>{icon("mail")}<a href="mailto:insurance@mandrivnyk.ua">insurance@mandrivnyk.ua</a></li>
        <li>{icon("headset")}<span>Гаряча лінія для застрахованих — <b>цілодобово</b>: <a href="tel:0800300715">0 800 300 715</a></span></li>
      </ul></div>
    <div class="contact-card reveal d2"><h3><span class="dot dot--sun"></span>Ми в соцмережах</h3>
      <ul>
        <li>{icon("mail")}<a href="mailto:hello@mandrivnyk.ua">hello@mandrivnyk.ua</a></li>
        <li>{icon("telegram")}<a href="#" aria-label="Telegram">@mandrivnyk_ua</a></li>
      </ul>
      <div class="socials">
        <a href="#" aria-label="Instagram">{icon("instagram")}</a>
        <a href="#" aria-label="Facebook">{icon("facebook")}</a>
        <a href="#" aria-label="Telegram">{icon("telegram")}</a>
        <a href="#" aria-label="YouTube">{icon("youtube")}</a>
        <a href="#" aria-label="TikTok">{icon("tiktok")}</a>
      </div></div>
  </div>
</div>
</section>

<section class="section section--sand">
<div class="wrap">
  <div class="section-head center reveal"><span class="eyebrow">Де нас знайти</span><h2>Офіс, магазин і склад на карті</h2>
  <p class="lead">Три локації в трьох містах — оберіть найзручнішу.</p></div>
  <div class="maps-grid">{maps_html}</div>
</div>
</section>

<section class="section" id="form">
<div class="wrap grid-2">
  <div class="reveal">
    <span class="eyebrow">Заявка</span>
    <h2>Підберемо тур за 15 хвилин</h2>
    <p class="lead">Розкажіть, куди мрієте поїхати, — менеджер зв'яжеться з вами та запропонує 2–3 варіанти маршруту.</p>
    <table class="hours">
      <tr><td>Головний офіс (Київ)</td><td>Пн–Пт 9:00–19:00</td></tr>
      <tr><td>Фірмовий магазин (Львів)</td><td>Щодня 10:00–20:00</td></tr>
      <tr><td>Склад (Одеса)</td><td>Пн–Сб 9:00–18:00</td></tr>
      <tr><td>Гаряча лінія страхування</td><td>24/7</td></tr>
    </table>
  </div>
  <form class="form card reveal d1" id="lead-form" style="padding:34px">
    <div class="row"><input name="name" placeholder="Ваше ім'я" required><input name="phone" type="tel" placeholder="Телефон" required></div>
    <select name="topic"><option>Авторський тур Україною</option><option>Вікенд Європою</option><option>Екзотична подорож</option><option>Туристичне страхування</option></select>
    <textarea name="message" placeholder="Куди, коли і скільки вас буде?"></textarea>
    <button class="btn btn--orange" type="submit">Надіслати заявку {icon("arrow")}</button>
  </form>
</div>
</section>
</main>
'''
    write("contacts.html", head(f"Контакти — {COMPANY}", "Адреси офісу, магазину та складу Мандрівник UA, телефони і графік роботи.")
          + header("contacts.html") + body + footer())


if __name__ == "__main__":
    build_index()
    build_about()
    build_prices()
    build_contacts()
    from presentation import build_presentation
    build_presentation()
    from make_docx import build_docx
    build_docx()
