"""Profil SVG'lerini üretir: kimlik kartı, terminal paneli ve ayraç.
Maskot görselleri _foto.b64 / _poz.b64 dosyalarından SVG'nin içine gömülür (GitHub dış bağlantı yüklemez).

    python assets/uret.py
"""
from pathlib import Path

D = Path(__file__).resolve().parent
FOTO = (D / "_foto.b64").read_text().strip()
POZ = (D / "_poz.b64").read_text().strip()

# Voaxy paleti: mor gece, turuncu kapüşon, krem boynuz, lila deri
BG, PANEL, KENAR = "#150d1d", "#1d1228", "#3b2a4f"
TURUNCU, LILA, KREM, YESIL = "#f07a2a", "#b48ad0", "#f3d9a4", "#7ee787"
YAZI, SOLUK = "#efe6f5", "#9c8aab"
FONT = '-apple-system, "Segoe UI", Helvetica, Arial, sans-serif'
MONO = '"SF Mono", ui-monospace, Menlo, Consolas, monospace'

ayrac = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="6" viewBox="0 0 900 6">
  <defs><linearGradient id="s" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{TURUNCU}" stop-opacity="0"/><stop offset=".2" stop-color="{TURUNCU}"/><stop offset=".5" stop-color="{LILA}"/><stop offset=".8" stop-color="{KREM}"/><stop offset="1" stop-color="{KREM}" stop-opacity="0"/>
  </linearGradient></defs>
  <rect y="2" width="900" height="2" rx="1" fill="url(#s)"/>
</svg>
'''


def alan(x, y, etiket, deger, renk=YAZI, boyut=19, mono=False):
    cls = "val mono" if mono else "val"
    return (f'<text x="{x}" y="{y}" class="lab">{etiket}</text>'
            f'<text x="{x}" y="{y + 26}" class="{cls}" style="fill:{renk};font-size:{boyut}px">{deger}</text>')


barkod = "".join(
    f'<rect x="{620 + i * 6}" y="352" width="{(2 if (i * 7) % 5 else 4)}" height="34" fill="{KREM}" opacity="{.35 + ((i * 13) % 7) / 12:.2f}"/>'
    for i in range(36))

kimlik = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="440" viewBox="0 0 900 440">
  <style>
    text {{ font-family: {FONT}; fill: {YAZI}; }}
    .mono {{ font-family: {MONO}; }}
    .lab {{ font-size: 11px; letter-spacing: 2px; fill: {SOLUK}; font-weight: 600; }}
    .val {{ font-size: 19px; font-weight: 600; }}
    .holo {{ animation: sh 7s linear infinite; }}
    @keyframes sh {{ from {{ transform: translateX(-900px); }} to {{ transform: translateX(900px); }} }}
    .tara {{ animation: tr 3.2s ease-in-out infinite; }}
    @keyframes tr {{ 0%,100% {{ transform: translateY(0); opacity: .0; }} 10% {{ opacity: .9; }} 50% {{ transform: translateY(226px); opacity: .9; }} 60% {{ opacity: 0; }} }}
    .yan {{ animation: yn 1.6s ease-in-out infinite; }}
    @keyframes yn {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .25; }} }}
  </style>
  <defs>
    <linearGradient id="kart" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#24162f"/><stop offset=".55" stop-color="{BG}"/><stop offset="1" stop-color="#2b1530"/></linearGradient>
    <linearGradient id="hl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".46" stop-color="{LILA}" stop-opacity="0"/><stop offset=".5" stop-color="{TURUNCU}" stop-opacity=".18"/><stop offset=".54" stop-color="{KREM}" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <linearGradient id="serit" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{TURUNCU}"/><stop offset=".5" stop-color="{LILA}"/><stop offset="1" stop-color="{KREM}"/></linearGradient>
    <clipPath id="c"><rect x="20" y="20" width="860" height="400" rx="26"/></clipPath>
    <clipPath id="ph"><rect x="64" y="118" width="190" height="230" rx="16"/></clipPath>
  </defs>
  <rect x="20" y="20" width="860" height="400" rx="26" fill="url(#kart)" stroke="{KENAR}"/>
  <g clip-path="url(#c)">
    <rect x="20" y="20" width="860" height="70" fill="#0c0711" opacity=".6"/>
    <rect x="20" y="88" width="860" height="3" fill="url(#serit)"/>
    <g opacity=".08" stroke="{LILA}" fill="none">
      <circle cx="770" cy="250" r="50"/><circle cx="770" cy="250" r="80"/><circle cx="770" cy="250" r="110"/><circle cx="770" cy="250" r="140"/>
    </g>
    <rect class="holo" x="20" y="20" width="860" height="400" fill="url(#hl)"/>
  </g>
  <text x="64" y="62" class="lab" style="fill:#d9cbe4;font-size:13px">SİBER OPERATÖR KİMLİĞİ</text>
  <text x="836" y="62" text-anchor="end" class="mono" style="font-size:13px;fill:{TURUNCU}">TR · 0xV0AXY</text>
  <image href="data:image/jpeg;base64,{FOTO}" x="64" y="118" width="190" height="230" preserveAspectRatio="xMidYMid slice" clip-path="url(#ph)"/>
  <g clip-path="url(#ph)"><rect class="tara" x="64" y="118" width="190" height="4" fill="{TURUNCU}" opacity=".0"/></g>
  <rect x="64" y="118" width="190" height="230" rx="16" fill="none" stroke="{TURUNCU}" stroke-width="2"/>
  <text x="159" y="378" text-anchor="middle" class="mono" style="font-size:11px;fill:{SOLUK};letter-spacing:2px">MASKOT · VOAXY</text>

  {alan(292, 132, "KOD ADI", "VOAXY-0", KREM, 30)}
  {alan(292, 196, "ROL", "Yazılımcı · siber güvenlik meraklısı")}
  {alan(292, 254, "KANAL", "@cybervoaxy", TURUNCU, 19, True)}
  {alan(560, 254, "YETKİ", "ETİK · SEVİYE 3", LILA, 17, True)}
  <text x="292" y="312" class="lab">DURUM</text>
  <circle class="yan" cx="300" cy="333" r="6" fill="{YESIL}"/>
  <text x="314" y="339" class="val mono" style="fill:{YESIL};font-size:16px">ÇEVRİMİÇİ</text>
  <text x="560" y="312" class="lab">SLOGAN</text>
  <text x="560" y="338" class="val" style="font-size:15px;fill:#d9cbe4">60 saniyede siber güvenlik</text>
  {barkod}
  <text x="292" y="392" class="mono" style="font-size:12px;fill:{SOLUK}">ID 56 4F 41 58 59 · github.com/Voaxy-0</text>
</svg>
'''

satirlar = [
    ("k", "$ whoami"),
    ("c", "voaxy-0 · kendince bir şeyler yapan yazılımcı"),
    ("k", "$ cat ilgi_alanlari.txt"),
    ("c", "siber güvenlik · web · otomasyon · yapay zekâ"),
    ("k", "$ ls projeler/"),
    ("l", "happy-cat-qr-menu/   cybervoaxy-shorts/   moodle-ollama/"),
    ("k", "$ nmap -sV yetenekler"),
    ("s", "> taranıyor..."),
    ("p", "22/tcp    open   python"),
    ("p", "80/tcp    open   javascript"),
    ("p", "443/tcp   open   html-css"),
    ("p", "8080/tcp  open   c++"),
    ("o", "[OK] firewall active"),
    ("k", "$ sudo passwd"),
    ("r", "access denied"),
]
renk = {"k": TURUNCU, "c": YAZI, "l": LILA, "s": SOLUK, "p": KREM, "o": YESIL, "r": "#ff7b72"}
govde = []
y = 112
for i, (t, metin) in enumerate(satirlar):
    govde.append(f'<text x="44" y="{y}" class="mono sat" style="fill:{renk[t]};animation-delay:{0.25 + i * 0.28:.2f}s">{metin}</text>')
    y += 25 if t not in ("c", "l", "r", "o") else 32
imlec_y = y
gecikme = 0.25 + len(satirlar) * 0.28

terminal = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="560" viewBox="0 0 900 560">
  <style>
    text {{ font-family: {FONT}; fill: {YAZI}; font-size: 15px; }}
    .mono {{ font-family: {MONO}; }}
    .sat {{ white-space: pre; opacity: 0; animation: gel .35s ease-out forwards; }}
    @keyframes gel {{ from {{ opacity: 0; transform: translateX(-6px); }} to {{ opacity: 1; transform: translateX(0); }} }}
    .imlec {{ opacity: 0; animation: gel .1s linear {gecikme:.2f}s forwards, yan 1s steps(1) {gecikme:.2f}s infinite; }}
    @keyframes yan {{ 50% {{ opacity: 0; }} }}
    .salla {{ transform-origin: 760px 520px; animation: sl 4s ease-in-out infinite; }}
    @keyframes sl {{ 0%,100% {{ transform: rotate(0deg); }} 50% {{ transform: rotate(-2.5deg); }} }}
  </style>
  <rect x=".5" y=".5" width="899" height="559" rx="16" fill="{PANEL}" stroke="{KENAR}"/>
  <rect x=".5" y=".5" width="899" height="44" rx="16" fill="#2b1b3a"/>
  <rect x=".5" y="30" width="899" height="15" fill="#2b1b3a"/>
  <line x1="0" y1="45" x2="900" y2="45" stroke="{KENAR}"/>
  <circle cx="30" cy="23" r="7" fill="{TURUNCU}"/><circle cx="52" cy="23" r="7" fill="#f3c98b"/><circle cx="74" cy="23" r="7" fill="#9b6bb5"/>
  <text x="450" y="28" text-anchor="middle" class="mono" style="font-size:13px;fill:{SOLUK}">voaxy@cyber: ~</text>
  {"".join(govde)}
  <text x="44" y="{imlec_y}" class="mono" style="fill:{TURUNCU}">$</text>
  <rect class="imlec" x="60" y="{imlec_y - 14}" width="9" height="18" fill="{LILA}"/>
  <g class="salla">
    <rect x="618" y="92" width="246" height="58" rx="14" fill="#2b1b3a" stroke="{KENAR}"/>
    <path d="M730 150 l12 16 l6 -16 z" fill="#2b1b3a" stroke="{KENAR}"/>
    <rect x="729" y="148" width="20" height="4" fill="#2b1b3a"/>
    <text x="741" y="117" text-anchor="middle" style="font-size:14px;font-weight:600;fill:{KREM}">60 saniyede siber güvenlik</text>
    <text x="741" y="138" text-anchor="middle" class="mono" style="font-size:13px;fill:{TURUNCU}">@cybervoaxy</text>
    <image href="data:image/webp;base64,{POZ}" x="642" y="176" width="235" height="340"/>
  </g>
</svg>
'''

(D / "divider.svg").write_text(ayrac, encoding="utf-8")
(D / "idcard.svg").write_text(kimlik, encoding="utf-8")
(D / "terminal.svg").write_text(terminal, encoding="utf-8")
print("tamam:", [p.name for p in D.glob("*.svg")])

# Staj projesi kartı: küçük bir sunucu dolabı + terminal satırları
raf = "".join(
    f'<rect x="40" y="{60 + i * 46}" width="150" height="36" rx="6" fill="#2b1b3a" stroke="{KENAR}"/>'
    f'<circle class="led" cx="58" cy="{78 + i * 46}" r="4" fill="{YESIL}" style="animation-delay:{i * .4:.1f}s"/>'
    f'<rect x="72" y="{74 + i * 46}" width="{90 - i * 12}" height="6" rx="3" fill="{LILA}" opacity=".6"/>'
    for i in range(4))
staj = f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="270" viewBox="0 0 440 270">
  <style>
    text {{ font-family: {MONO}; font-size: 13px; fill: {YAZI}; }}
    .led {{ animation: ld 1.4s ease-in-out infinite; }}
    @keyframes ld {{ 50% {{ opacity: .25; }} }}
  </style>
  <rect x=".5" y=".5" width="439" height="269" rx="14" fill="{PANEL}" stroke="{KENAR}"/>
  <text x="40" y="38" style="fill:{SOLUK};font-size:11px;letter-spacing:2px">STAJ · SİSTEM YÖNETİMİ</text>
  {raf}
  <text x="214" y="82" style="fill:{TURUNCU}">$ systemctl status</text>
  <text x="214" y="106" style="fill:{YESIL}">● moodle-4.5  active</text>
  <text x="214" y="130" style="fill:{YESIL}">● düğüm-2      active</text>
  <text x="214" y="154" style="fill:{YESIL}">● ollama      active</text>
  <text x="214" y="190" style="fill:{TURUNCU}">$ uptime</text>
  <text x="214" y="214" style="fill:{KREM}">yüksek erişilebilirlik</text>
</svg>
'''
(D / "staj-kart.svg").write_text(staj, encoding="utf-8")
print("staj-kart.svg")
