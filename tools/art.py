"""Ілюстрації та іконки (inline SVG) для сайту Мандрівник UA."""

ICONS = {
    "map": '<path d="M9 3 3 5.5v15L9 18l6 2.5 6-2.5v-15L15 5.5 9 3Z"/><path d="M9 3v15M15 5.5v15"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6l-8-3Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10Z"/>',
    "plane": '<path d="M2.5 13.5 21 6.5l-3.5 13-5-4.5-3 3v-5l9-7.5-11 6-5-2Z"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2Z"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.5-3.5 3.2-5.5 6.5-5.5s6 2 6.5 5.5"/><circle cx="17" cy="9" r="2.6"/><path d="M16.5 14.6c2.6.2 4.5 2 5 5"/>',
    "phone": '<path d="M5 3h3.5l2 5-2.5 1.5a11 11 0 0 0 6.5 6.5L16 13.5l5 2V19a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2Z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 6.5 8.5 7 8.5-7"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "card": '<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 9.5h19M6.5 15h4"/>',
    "doc": '<path d="M14 3H6.5A1.5 1.5 0 0 0 5 4.5v15A1.5 1.5 0 0 0 6.5 21h11a1.5 1.5 0 0 0 1.5-1.5V8l-5-5Z"/><path d="M14 3v5h5M8.5 13h7M8.5 17h5"/>',
    "gift": '<rect x="3" y="8" width="18" height="5" rx="1"/><path d="M5 13v7h14v-7M12 8v12M12 8S10.5 3.5 8 4.5 9 8 12 8Zm0 0s1.5-4.5 4-3.5S15 8 12 8Z"/>',
    "percent": '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
    "download": '<path d="M12 4v11m0 0-4.5-4.5M12 15l4.5-4.5M4.5 19.5h15"/>',
    "external": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "arrow": '<path d="M5 12h14m-5-5 5 5-5 5"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9L12 3Z"/>',
    "award": '<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-2.5 5 2.5-1.5-7"/>',
    "leaf": '<path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19c3-5 6-7.5 9.5-9"/>',
    "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/><path d="M19 19c0 1.5-2 2.5-5 2.5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9S14.6 18.4 12 21c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3Z"/>',
    "camera": '<path d="M4 8h3l1.5-2.5h7L17 8h3a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1Z"/><circle cx="12" cy="13" r="3.5"/>',
    "instagram": '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor"/>',
    "facebook": '<path d="M14 21v-7.5h2.6l.4-3H14V8.8c0-.9.3-1.5 1.6-1.5H17V4.6c-.3 0-1.2-.1-2.3-.1-2.3 0-3.7 1.4-3.7 3.9v2.1H8.5v3H11V21"/>',
    "telegram": '<path d="m21 4-18 7 6 2 2 6 3.5-4 4.5 3.5L21 4Z"/><path d="m9 13 8.5-6"/>',
    "youtube": '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="m10 9 5 3-5 3V9Z"/>',
    "tiktok": '<path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.5 2.8 2.3 4.4 5 4.6"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "truck": '<path d="M3 6h11v10H3zM14 9.5h4l3 3.5V16h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
}


def icon(name, cls=""):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'{ICONS[name]}</svg>')


# ---------- Сцени-ілюстрації (замість фото) ----------

def scene_mountains(uid="m"):
    return f'''<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="sk{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb46b"/><stop offset=".55" stop-color="#ffd98f"/><stop offset="1" stop-color="#ffe9c2"/></linearGradient></defs>
<rect width="300" height="400" fill="url(#sk{uid})"/>
<circle cx="210" cy="120" r="42" fill="#fff3c4"/>
<path d="M0 250 70 150l50 60 60-95 120 135v150H0Z" fill="#2aa59a"/>
<path d="M150 145 180 115l20 28-18-6-14 14Z" fill="#fff" opacity=".85"/>
<path d="M0 300 90 210l70 60 60-45 80 70v105H0Z" fill="#0b7f78"/>
<path d="M0 350c60-30 120-35 300-10v60H0Z" fill="#0a3d40"/>
<g fill="#0a3d40"><path d="M40 330l12-34 12 34Z"/><path d="M60 335l10-28 10 28Z"/><path d="M230 330l12-30 12 30Z"/></g>
</svg>'''


def scene_city(uid="c", sky=("#7fd0e8", "#ffe1a8")):
    return f'''<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="sk{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>
<rect width="300" height="400" fill="url(#sk{uid})"/>
<circle cx="70" cy="95" r="30" fill="#ffc83d"/>
<g fill="#ff9a4d"><rect x="20" y="210" width="60" height="190"/><rect x="200" y="190" width="70" height="210"/></g>
<g fill="#ff7a1a"><path d="M95 400V170l30-60 30 60v230Z"/><rect x="155" y="230" width="55" height="170"/></g>
<path d="M120 110v-28l5-10 5 10v28" fill="#e8590c"/>
<g fill="#fff3dd" opacity=".9"><rect x="108" y="200" width="10" height="16" rx="5"/><rect x="132" y="200" width="10" height="16" rx="5"/><rect x="108" y="240" width="10" height="16" rx="5"/><rect x="132" y="240" width="10" height="16" rx="5"/><rect x="30" y="230" width="10" height="12"/><rect x="55" y="230" width="10" height="12"/><rect x="30" y="260" width="10" height="12"/><rect x="215" y="215" width="10" height="12"/><rect x="240" y="215" width="10" height="12"/><rect x="215" y="245" width="10" height="12"/><rect x="167" y="250" width="10" height="12"/><rect x="188" y="250" width="10" height="12"/></g>
<path d="M0 350h300v50H0Z" fill="#0b7f78"/>
<path d="M0 340c40-12 80-12 120 0s80 12 120 0 60-10 60-10v20H0Z" fill="#14b8a6"/>
</svg>'''


def scene_beach(uid="b"):
    return f'''<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="sk{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fd1e0"/><stop offset=".6" stop-color="#bdf2f5"/><stop offset="1" stop-color="#fff2cc"/></linearGradient></defs>
<rect width="300" height="400" fill="url(#sk{uid})"/>
<circle cx="225" cy="90" r="34" fill="#ffd25e"/>
<path d="M0 250c50-10 100 10 150 0s100-10 150 0v30H0Z" fill="#14b8a6"/>
<path d="M0 275h300v40H0Z" fill="#2cc9b5"/>
<path d="M0 300c80-15 200-15 300 10v90H0Z" fill="#ffe3a3"/>
<path d="M80 330c-4-60 6-120 30-170" stroke="#8a5a2b" stroke-width="9" fill="none" stroke-linecap="round"/>
<g fill="#0b7f78"><path d="M110 160c-30-20-60-15-75 5 25-5 50 0 75-5Z"/><path d="M110 160c25-25 55-25 75-10-25 0-50 5-75 10Z"/><path d="M110 160c-10-30-35-45-55-40 20 10 40 25 55 40Z"/><path d="M110 160c15-30 40-40 60-35-20 8-40 20-60 35Z"/><path d="M110 160c-20 5-40 25-40 45 10-18 25-32 40-45Z"/></g>
<path d="M190 345a35 35 0 0 1 70 0Z" fill="#ff7a1a"/><path d="M225 345v-40" stroke="#fff" stroke-width="3"/>
</svg>'''


def scene_aurora(uid="a"):
    return f'''<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="sk{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a2540"/><stop offset="1" stop-color="#0b4a5a"/></linearGradient>
<linearGradient id="au{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ff2d6" stop-opacity="0"/><stop offset=".5" stop-color="#5ff2d6" stop-opacity=".75"/><stop offset="1" stop-color="#ffc83d" stop-opacity="0"/></linearGradient></defs>
<rect width="300" height="400" fill="url(#sk{uid})"/>
<path d="M-20 200C40 80 90 180 150 90s120 40 170-20v120c-60 40-110-60-170 30S30 160-20 260Z" fill="url(#au{uid})"/>
<g fill="#fff"><circle cx="40" cy="50" r="1.6"/><circle cx="120" cy="30" r="1.2"/><circle cx="250" cy="60" r="1.8"/><circle cx="200" cy="140" r="1.2"/><circle cx="80" cy="120" r="1"/><circle cx="270" cy="200" r="1.3"/></g>
<path d="M0 300 80 220l50 50 50-70 120 110v90H0Z" fill="#e6f4f5"/>
<path d="M0 330 100 270l70 40 60-30 70 40v80H0Z" fill="#9fc9cf"/>
<path d="M0 360h300v40H0Z" fill="#0a3d40"/>
<rect x="200" y="325" width="40" height="30" fill="#ff7a1a"/><path d="M195 327l25-20 25 20Z" fill="#e8590c"/><rect x="214" y="337" width="10" height="10" fill="#ffc83d"/>
</svg>'''


def scene_safari(uid="s"):
    return f'''<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="sk{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8a3d"/><stop offset=".6" stop-color="#ffc56b"/><stop offset="1" stop-color="#ffe7b0"/></linearGradient></defs>
<rect width="300" height="400" fill="url(#sk{uid})"/>
<circle cx="150" cy="230" r="70" fill="#fff0b8" opacity=".9"/>
<path d="M0 290c70-10 230-10 300 0v110H0Z" fill="#c9862f"/>
<path d="M60 300v-60M60 240c-40 0-55-10-55-10s30-12 55-8 55-6 70 4c-15 10-40 14-70 14Z" stroke="#4a2c12" stroke-width="6" fill="#4a2c12"/>
<g fill="#4a2c12"><path d="M210 300v-40h4v40Zm24 0v-40h4v40Z"/><path d="M205 262c5-12 30-14 38-4 6-26 10-40 16-46l6 4c-4 8-8 24-10 46-8 6-40 6-50 0Z"/></g>
<path d="M0 330c80-10 200-10 300 5v65H0Z" fill="#a86b1f"/>
</svg>'''


def scene_sea_city(uid="sc"):
    return f'''<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="sk{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd07a"/><stop offset="1" stop-color="#ffefd2"/></linearGradient></defs>
<rect width="300" height="400" fill="url(#sk{uid})"/>
<circle cx="150" cy="150" r="46" fill="#ff9a3d"/>
<g fill="#fff"><rect x="10" y="200" width="50" height="80" rx="4"/><rect x="65" y="180" width="45" height="100" rx="4"/><rect x="190" y="190" width="45" height="90" rx="4"/><rect x="240" y="210" width="55" height="70" rx="4"/></g>
<path d="M115 280v-70a35 35 0 0 1 70 0v70Z" fill="#fff"/><path d="M115 210a35 35 0 0 1 70 0Z" fill="#14b8a6"/>
<g fill="#14b8a6"><rect x="25" y="215" width="8" height="12" rx="4"/><rect x="40" y="215" width="8" height="12" rx="4"/><rect x="78" y="200" width="8" height="12" rx="4"/><rect x="93" y="200" width="8" height="12" rx="4"/><rect x="203" y="205" width="8" height="12" rx="4"/><rect x="218" y="205" width="8" height="12" rx="4"/><rect x="255" y="225" width="8" height="12" rx="4"/></g>
<path d="M0 280h300v120H0Z" fill="#14b8a6"/>
<path d="M0 300c30 8 60 8 90 0s60-8 90 0 60 8 90 0 30-4 30-4M0 330c30 8 60 8 90 0s60-8 90 0 60 8 90 0 30-4 30-4" stroke="#7ce6d8" stroke-width="4" fill="none"/>
<path d="M180 330h60l-10 14h-40Z" fill="#fff"/><path d="M210 330v-40l22 32Z" fill="#ff7a1a"/>
</svg>'''


SCENES = {
    "mountains": scene_mountains, "city": scene_city, "beach": scene_beach,
    "aurora": scene_aurora, "safari": scene_safari, "seacity": scene_sea_city,
}


def avatar(skin, hair, shirt, bg, style=0):
    """Ілюстрований портрет (замість фотографії)."""
    hair_shapes = [
        f'<path d="M58 92c0-34 20-52 42-52s42 18 42 52c-6-14-18-26-42-26S64 78 58 92Z" fill="{hair}"/>',
        f'<path d="M54 120c-6-50 16-82 46-82s52 30 46 82c-4-20-8-36-14-44-10 8-38 10-62 2-8 10-12 24-16 42Z" fill="{hair}"/>',
        f'<path d="M60 86c0-28 18-44 40-44s40 16 40 44c-10-8-24-10-40-10s-30 2-40 10Z" fill="{hair}"/>',
        f'<path d="M52 150c-10-70 14-110 48-110s58 40 48 110c-4-30-6-58-12-70-14 6-58 6-72 0-6 12-8 40-12 70Z" fill="{hair}"/>',
    ]
    return f'''<svg viewBox="0 0 200 200" aria-hidden="true" style="background:{bg}">
<circle cx="100" cy="100" r="78" fill="#fff" opacity=".35"/>
<path d="M30 200c4-40 34-58 70-58s66 18 70 58Z" fill="{shirt}"/>
<rect x="88" y="120" width="24" height="26" rx="10" fill="{skin}"/>
<ellipse cx="100" cy="96" rx="38" ry="42" fill="{skin}"/>
{hair_shapes[style % 4]}
<circle cx="86" cy="100" r="4" fill="#1d2b33"/><circle cx="114" cy="100" r="4" fill="#1d2b33"/>
<path d="M88 118c6 6 18 6 24 0" stroke="#1d2b33" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<circle cx="78" cy="112" r="6" fill="#ff8f6b" opacity=".35"/><circle cx="122" cy="112" r="6" fill="#ff8f6b" opacity=".35"/>
</svg>'''
