"""Презентація компанії Мандрівник UA (11 слайдів) → presentation/index.html"""
import os
from art import icon, SCENES, avatar
from data import COMPANY, SLOGAN

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = r"""
*{box-sizing:border-box}html,body{margin:0;height:100%;background:#0a3d40;font-family:Manrope,system-ui,sans-serif;color:#12303a;overflow:hidden}
h1,h2,h3{font-family:Unbounded,Manrope,sans-serif;margin:0;letter-spacing:-.01em;line-height:1.12}
.viewport{position:fixed;inset:0;overflow:hidden}
.stage{width:1280px;height:720px;position:absolute;left:50%;top:50%;transform-origin:center center}
.slide{position:absolute;inset:0;border-radius:6px;overflow:hidden;opacity:0;visibility:hidden;transition:opacity .7s ease,visibility .7s;background:#fffdf8;padding:60px 84px 90px;display:flex;flex-direction:column;justify-content:center}
.slide>*{flex:none}
.slide.on{opacity:1;visibility:visible}
.slide.on .a{animation:up .8s both}.slide.on .a2{animation:up .8s .15s both}.slide.on .a3{animation:up .8s .3s both}.slide.on .a4{animation:up .8s .45s both}
@keyframes up{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}
.num{position:absolute;right:40px;bottom:30px;font-weight:800;color:#9bb3b6;font-size:15px}
.brandmark{position:absolute;left:84px;bottom:26px;height:44px}
.kicker{display:inline-flex;gap:10px;align-items:center;font-weight:800;font-size:15px;letter-spacing:.16em;text-transform:uppercase;color:#e8590c;margin-bottom:16px}
.kicker:before{content:"";width:30px;height:3px;background:currentColor;border-radius:3px}
h2{font-size:50px;margin-bottom:34px}
.accent{color:#ff7a1a}.teal{color:#14b8a6}
.sand{background:radial-gradient(700px 400px at 100% 0,rgba(255,200,61,.35),transparent 60%),#fff7ec}
.dark{background:radial-gradient(700px 400px at 100% 0,rgba(255,200,61,.35),transparent 60%),linear-gradient(120deg,#0a3d40,#0b7f78);color:#fff}
.dark .kicker{color:#ffc83d}.dark .num{color:#7fb0ad}
/* 1 */
.slide.title{display:grid;padding:70px 84px;grid-template-columns:1fr 1fr;align-items:center;gap:30px;height:100%;
background:radial-gradient(600px 500px at 80% 40%,rgba(255,200,61,.6),transparent 65%),radial-gradient(600px 500px at 0 100%,rgba(20,184,166,.3),transparent 60%),#fff8ea}
.title h1{font-size:76px;line-height:1.02}
.title .sl{display:inline-block;margin-top:26px;font-family:Unbounded;font-weight:700;font-size:28px;background:#ffc83d;color:#0a3d40;padding:10px 22px;border-radius:16px;transform:rotate(-2deg);box-shadow:5px 5px 0 #ff7a1a}
.title p{font-size:22px;color:#5b7279;margin-top:28px}
.title img{width:100%;filter:drop-shadow(0 30px 30px rgba(10,61,64,.35));animation:fl 5s ease-in-out infinite}
@keyframes fl{50%{transform:translateY(-14px)}}
/* generic */
.cols{display:grid;gap:24px}.c2{grid-template-columns:1fr 1fr}.c3{grid-template-columns:repeat(3,1fr)}.c4{grid-template-columns:repeat(4,1fr)}
.box{background:#fff;border-radius:22px;padding:26px;box-shadow:0 14px 30px -18px rgba(10,61,64,.4);border:1px solid #f0e3cf}
.dark .box{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.15);box-shadow:none}
.box h3{font-size:21px;margin:14px 0 8px}.box p{margin:0;color:#5b7279;font-size:17px;line-height:1.5}.dark .box p{color:#cfe5e4}
.ic{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;background:#e3f7f4;color:#0b7f78}.ic svg{width:28px;height:28px}
.ic.o{background:#fff0e4;color:#e8590c}.ic.s{background:#fff6d6;color:#a86b00}
.mission{font-size:30px;line-height:1.35;font-weight:700;max-width:1000px;margin-bottom:40px}
.mission b{color:#ff7a1a}
/* timeline */
.tl{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;position:relative;margin-top:40px}
.tl:before{content:"";position:absolute;left:0;right:0;top:22px;height:4px;background:linear-gradient(90deg,#ff7a1a,#14b8a6);border-radius:4px}
.tl div{position:relative;padding-top:60px}
.tl div:before{content:"";position:absolute;top:10px;left:0;width:28px;height:28px;border-radius:50%;background:#fff;border:6px solid #ff7a1a}
.tl b{font-family:Unbounded;font-size:30px;color:#e8590c}.tl h3{font-size:20px;margin:8px 0}.tl p{margin:0;color:#5b7279;font-size:16px;line-height:1.45}
/* offer cards */
.oc{border-radius:22px;overflow:hidden;background:#fff;box-shadow:0 14px 30px -18px rgba(10,61,64,.4)}
.oc .pic{height:190px}.oc .pic svg{width:100%;height:100%}
.oc div.t{padding:18px 20px}.oc h3{font-size:20px;margin-bottom:6px}.oc p{margin:0;color:#5b7279;font-size:15.5px;line-height:1.45}
/* steps */
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.step{position:relative}.step .n{font-family:Unbounded;font-size:64px;color:#14b8a6;opacity:.25;line-height:1}
/* team */
.tm{text-align:center}.tm .ph{border-radius:24px;overflow:hidden;aspect-ratio:1;margin-bottom:14px}.tm .ph svg{width:100%;height:100%;display:block}
.tm h3{font-size:20px}.tm span{color:#e8590c;font-weight:800;font-size:15px}
/* stats */
.st{text-align:center;padding:36px 20px}.st b{display:block;font-family:Unbounded;font-size:62px;color:#ffc83d;line-height:1}.st span{display:block;margin-top:12px;font-size:19px;font-weight:700}
/* quotes */
.q{position:relative}.q:before{content:"“";position:absolute;top:-10px;right:20px;font-family:Georgia;font-size:110px;color:#ffc83d;line-height:1}
.q .who{display:flex;gap:12px;align-items:center;margin-top:18px}.q .who svg{width:48px;height:48px;border-radius:50%}.q .who b{display:block;font-size:16px}.q .who small{color:#5b7279}
.stars{color:#ff7a1a;letter-spacing:3px;font-size:20px}
/* partners */
.pt{display:grid;place-items:center;gap:10px;text-align:center;font-weight:800;font-size:18px;padding:34px 16px}
.pt svg{width:46px;height:46px;color:#14b8a6}
/* contacts */
.ct{display:grid;grid-template-columns:1.1fr .9fr;gap:50px;align-items:center}
.ct ul{list-style:none;padding:0;margin:0;display:grid;gap:18px;font-size:22px}
.ct li{display:flex;gap:16px;align-items:center}.ct li svg{width:30px;height:30px;color:#ffc83d;flex:none}
.ct img{width:100%;filter:drop-shadow(0 30px 30px rgba(0,0,0,.4))}
/* controls */
.ui{position:fixed;left:0;right:0;bottom:0;display:flex;align-items:center;justify-content:center;gap:10px;padding:12px;z-index:5;opacity:0;transition:opacity .3s}
body:hover .ui,.ui:focus-within{opacity:1}
.ui button{border:0;background:rgba(255,255,255,.92);color:#0a3d40;width:42px;height:42px;border-radius:50%;cursor:pointer;display:grid;place-items:center;box-shadow:0 6px 16px rgba(0,0,0,.2)}
.ui button:hover{background:#ff7a1a;color:#fff}.ui svg{width:20px;height:20px}
.dots{display:flex;gap:7px;background:rgba(255,255,255,.92);padding:10px 14px;border-radius:999px}
.dots i{width:9px;height:9px;border-radius:50%;background:#c6d6d7;cursor:pointer;transition:.3s}.dots i.on{background:#ff7a1a;width:26px;border-radius:9px}
.bar{position:fixed;left:0;top:0;height:4px;background:linear-gradient(90deg,#ff7a1a,#ffc83d);z-index:6;width:0}
.bar.run{transition:width linear}
"""

JS = r"""
(function(){
var slides=[].slice.call(document.querySelectorAll('.slide')),i=0,timer=null,DUR=6000;
var q=new URLSearchParams(location.search),auto=q.get('autoplay')==='1';
var dots=document.querySelector('.dots'),bar=document.querySelector('.bar'),playBtn=document.getElementById('play');
slides.forEach(function(_,k){var d=document.createElement('i');d.title='Слайд '+(k+1);d.onclick=function(){go(k,true)};dots.appendChild(d)});
function fit(){var s=Math.min(innerWidth/1280,innerHeight/720);document.querySelector('.stage').style.transform='translate(-50%,-50%) scale('+s+')'}
addEventListener('resize',fit);fit();
function show(){slides.forEach(function(s,k){s.classList.toggle('on',k===i)});[].forEach.call(dots.children,function(d,k){d.classList.toggle('on',k===i)})}
function go(k,user){i=(k+slides.length)%slides.length;show();if(user&&auto){restart()}else if(auto){restart()}}
function restart(){clearTimeout(timer);bar.classList.remove('run');bar.style.width='0';if(!auto)return;
void bar.offsetWidth;bar.classList.add('run');bar.style.transitionDuration=DUR+'ms';bar.style.width='100%';timer=setTimeout(function(){go(i+1)},DUR)}
function setAuto(v){auto=v;playBtn.innerHTML=v?PAUSE:PLAY;restart()}
document.getElementById('prev').onclick=function(){go(i-1,true)};
document.getElementById('next').onclick=function(){go(i+1,true)};
playBtn.onclick=function(){setAuto(!auto)};
document.getElementById('fs').onclick=function(){var e=document.documentElement;if(!document.fullscreenElement){(e.requestFullscreen||e.webkitRequestFullscreen||function(){}).call(e)}else{document.exitFullscreen()}};
addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key===' '||e.key==='PageDown'){go(i+1,true);e.preventDefault()}if(e.key==='ArrowLeft'||e.key==='PageUp')go(i-1,true);if(e.key==='Home')go(0,true);if(e.key==='End')go(slides.length-1,true)});
var x0=null;addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)go(i+(dx<0?1:-1),true);x0=null});
show();setAuto(auto);
})();
"""


def build_presentation():
    L = "../assets/img/"
    mark = f'<img class="brandmark" src="{L}logo-sm.png" alt="">'
    s = []

    s.append(f'''<section class="slide title"><div class="a">
<h1>Мандрівник <span class="accent">UA</span></h1><div class="sl">{SLOGAN}</div>
<p>Авторські тури · Екзотичні подорожі · Вікенди Європою · Туристичне страхування</p></div>
<img class="a2" src="{L}logo-600.webp" alt="Логотип {COMPANY}"></section>''')

    s.append(f'''<section class="slide sand"><div class="kicker a">Хто ми і яка наша мета</div>
<h2 class="a">Робимо світ ближчим</h2>
<p class="mission a2">Наша місія — <b>відкривати людям світ</b> через продумані авторські подорожі, у яких безпека, комфорт і яскраві враження йдуть поруч.</p>
<div class="cols c4 a3">
<div class="box"><div class="ic">{icon("compass")}</div><h3>Відкритість</h3><p>Чесні ціни без прихованих доплат.</p></div>
<div class="box"><div class="ic o">{icon("shield")}</div><h3>Безпека</h3><p>Страхування й підтримка 24/7.</p></div>
<div class="box"><div class="ic s">{icon("heart")}</div><h3>Турбота</h3><p>Особистий менеджер для кожного.</p></div>
<div class="box"><div class="ic">{icon("leaf")}</div><h3>Відповідальність</h3><p>Еко-тури та підтримка місцевих громад.</p></div>
</div>{mark}</section>''')

    s.append(f'''<section class="slide"><div class="kicker a">Наша історія</div>
<h2 class="a">З чого все починалося</h2>
<div class="tl a2">
<div><b>2016</b><h3>Перший тур</h3><p>12 друзів і Карпатські полонини — так народився «Мандрівник UA».</p></div>
<div><b>2018</b><h3>Європа</h3><p>Вікенди у Відні, Празі та Будапешті.</p></div>
<div><b>2021</b><h3>Страхування</h3><p>Власний відділ туристичного страхування.</p></div>
<div><b>2024</b><h3>Екзотика</h3><p>Шрі-Ланка, Балі, Танзанія.</p></div>
<div><b>2026</b><h3>12 000+</h3><p>Офіси у Києві, Львові та Одесі.</p></div>
</div>{mark}</section>''')

    offers = [("mountains", "Авторські тури", "Карпати, Львів, Шацькі озера — маршрути, які ми пройшли самі."),
              ("city", "Вікенди Європою", "3–4 дні у Відні, Празі, Будапешті чи Лісабоні."),
              ("beach", "Екзотичні подорожі", "Шрі-Ланка, Балі, сафарі в Танзанії, Ісландія."),
              ("seacity", "Страхування", "Поліси для відпочинку, активного спорту й скасування поїздки.")]
    oc = "".join(f'<div class="oc"><div class="pic">{SCENES[k]("p"+str(n)).replace("0 0 300 400", "0 110 300 220")}</div><div class="t"><h3>{t}</h3><p>{d}</p></div></div>'
                 for n, (k, t, d) in enumerate(offers))
    s.append(f'''<section class="slide sand"><div class="kicker a">Що ми пропонуємо</div>
<h2 class="a">Чотири напрямки подорожей</h2><div class="cols c4 a2">{oc}</div>{mark}</section>''')

    s.append(f'''<section class="slide"><div class="kicker a">Як ми це робимо</div>
<h2 class="a">Технології та контроль якості</h2>
<div class="steps a2">
<div class="box step"><div class="n">01</div><h3>Тестуємо маршрут</h3><p>Гід проходить тур сам: готелі, транспорт, кухня.</p></div>
<div class="box step"><div class="n">02</div><h3>Онлайн-платформа</h3><p>Бронювання в реальному часі та е-документи у смартфоні.</p></div>
<div class="box step"><div class="n">03</div><h3>Супровід 24/7</h3><p>Telegram-бот і менеджер на зв'язку в будь-якому часовому поясі.</p></div>
<div class="box step"><div class="n">04</div><h3>Зворотний зв'язок</h3><p>Опитування після кожної поїздки та стандарт ISO 9001.</p></div>
</div>{mark}</section>''')

    s.append(f'''<section class="slide dark"><div class="kicker a">Чому обирають нас</div>
<h2 class="a">Наші переваги</h2>
<div class="cols c3 a2">
<div class="box"><div class="ic">{icon("star")}</div><h3>Унікальні маршрути</h3><p>Місця, про які не пишуть у путівниках.</p></div>
<div class="box"><div class="ic o">{icon("percent")}</div><h3>Найкраща ціна</h3><p>Розстрочка 0% та знижки до 10%.</p></div>
<div class="box"><div class="ic s">{icon("shield")}</div><h3>Гарантія</h3><p>Повернення коштів, якщо тур скасовано з нашої вини.</p></div>
<div class="box"><div class="ic">{icon("plane")}</div><h3>Швидкість</h3><p>Підбір туру за 15 хвилин, документи — за 24 години.</p></div>
<div class="box"><div class="ic o">{icon("leaf")}</div><h3>Екологічність</h3><p>Еко-готелі та компенсація вуглецевого сліду.</p></div>
<div class="box"><div class="ic s">{icon("headset")}</div><h3>Сервіс</h3><p>Підтримка 24/7, де б ви не були.</p></div>
</div></section>''')

    team = [("Олена Коваль", "Засновниця, CEO", avatar("#f4c7a1", "#6b3e1f", "#14b8a6", "#ffe3b0", 3)),
            ("Андрій Мельник", "Авторські тури", avatar("#e9b48a", "#2b1d14", "#ff7a1a", "#c8f1ec", 0)),
            ("Ірина Шевчук", "Страхування", avatar("#f6d0b0", "#b5651d", "#0b7f78", "#fff0e4", 1)),
            ("Максим Бондар", "Продажі", avatar("#d9a07a", "#3a2a20", "#ffc83d", "#e7f8f6", 2))]
    tm = "".join(f'<div class="tm"><div class="ph">{a}</div><h3>{n}</h3><span>{r}</span></div>' for n, r, a in team)
    s.append(f'''<section class="slide sand"><div class="kicker a">Команда та керівництво</div>
<h2 class="a">Люди, які стоять за успіхом</h2><div class="cols c4 a2">{tm}</div>{mark}</section>''')

    s.append(f'''<section class="slide dark"><div class="kicker a">Наші досягнення в цифрах</div>
<h2 class="a">10 років подорожей</h2>
<div class="cols c4 a2">
<div class="box st"><b>12 000+</b><span>задоволених клієнтів</span></div>
<div class="box st"><b>320+</b><span>авторських турів</span></div>
<div class="box st"><b>46</b><span>країн у маршрутах</span></div>
<div class="box st"><b>98%</b><span>повертаються знову</span></div>
</div>
<p class="a3" style="font-size:22px;margin-top:40px;color:#cfe5e4">⭐ Рейтинг <b style="color:#fff">4,9 / 5</b> за 2 300+ відгуками · «Туроператор року» за версією навчального конкурсу UA Travel Awards 2025</p></section>''')

    quotes = [("Тур Карпатами — найкращий відпочинок за 5 років. Гід знав кожну стежку!", "Марія, Київ", avatar("#f4c7a1", "#2b1d14", "#ff7a1a", "#fff6d6", 1)),
              ("Шрі-Ланка перевершила очікування, а страховка знадобилась — усе вирішили за годину.", "Олег, Дніпро", avatar("#e0a986", "#4a3020", "#14b8a6", "#e3f7f4", 0)),
              ("Відень на вихідні — ідеально спланований вікенд. Вже бронюємо Прагу!", "Наталія та Ігор", avatar("#f6d0b0", "#8a4b1d", "#0b7f78", "#fff0e4", 3))]
    qs = "".join(f'<div class="box q"><div class="stars">★★★★★</div><p style="font-size:19px;color:#12303a;margin-top:12px">{t}</p><div class="who">{a}<div><b>{n}</b><small>клієнт «Мандрівник UA»</small></div></div></div>'
                 for t, n, a in quotes)
    s.append(f'''<section class="slide"><div class="kicker a">Відгуки</div>
<h2 class="a">Що кажуть мандрівники</h2><div class="cols c3 a2">{qs}</div>{mark}</section>''')

    pts = [("plane", "AirWays UA", "авіаперевізник"), ("shield", "Uniqa Travel", "страховий партнер"),
           ("globe", "UNWTO", "член асоціації"), ("award", "ISO 9001:2015", "сертифікат якості"),
           ("star", "Booking Partner", "преміум-партнер"), ("leaf", "Green Travel", "еко-сертифікат")]
    pt = "".join(f'<div class="box pt">{icon(i)}{n}<small style="color:#5b7279;font-weight:600;font-size:14px">{d}</small></div>' for i, n, d in pts)
    s.append(f'''<section class="slide sand"><div class="kicker a">Партнери та сертифікати</div>
<h2 class="a">З ким ми працюємо</h2><div class="cols c3 a2">{pt}</div>{mark}</section>''')

    s.append(f'''<section class="slide dark"><div class="ct"><div>
<div class="kicker a">Контакти</div><h2 class="a" style="font-size:56px">Плануймо <span style="color:#ffc83d">пригоду</span> разом!</h2>
<ul class="a2">
<li>{icon("phone")}+38 (044) 390-72-15</li>
<li>{icon("mail")}hello@mandrivnyk.ua</li>
<li>{icon("pin")}Київ, вул. Велика Васильківська, 72</li>
<li>{icon("clock")}Пн–Пт 9:00–19:00, Сб 10:00–16:00</li>
<li>{icon("instagram")}@mandrivnyk_ua · Telegram · Facebook</li>
</ul></div><img class="a3" src="{L}logo-600.webp" alt=""></div></section>''')

    for k in range(len(s)):
        if k:
            s[k] = s[k].replace("</section>", f'<div class="num">{k+1:02d} / {len(s):02d}</div></section>')

    play = icon("arrow").replace(icon("arrow")[icon("arrow").index("<path"):icon("arrow").index("</svg>")], '<path d="M7 5v14l12-7Z"/>')
    pause = icon("arrow").replace(icon("arrow")[icon("arrow").index("<path"):icon("arrow").index("</svg>")], '<path d="M8 5v14M16 5v14"/>')
    prev = icon("arrow").replace('d="M5 12h14m-5-5 5 5-5 5"', 'd="M19 12H5m5-5-5 5 5 5"')
    fs = icon("arrow").replace('d="M5 12h14m-5-5 5 5-5 5"', 'd="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"')

    html = f'''<!DOCTYPE html>
<html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Презентація — {COMPANY}</title>
<link rel="icon" type="image/png" href="{L}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&family=Unbounded:wght@600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head>
<body><div class="bar"></div>
<div class="viewport"><div class="stage">
{chr(10).join(s)}
</div></div>
<div class="ui"><button id="prev" aria-label="Назад">{prev}</button><div class="dots"></div>
<button id="play" aria-label="Автоперемикання"></button><button id="next" aria-label="Далі">{icon("arrow")}</button>
<button id="fs" aria-label="На весь екран">{fs}</button></div>
<script>var PLAY='{play}',PAUSE='{pause}';{JS}</script>
</body></html>'''
    with open(os.path.join(ROOT, "presentation", "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("→ presentation/index.html")
