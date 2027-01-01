# Builds the EN/TR/RU blog pages from body_<lang>.html. Local tool, not deployed.
import os, re, json
SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('SITE_ROOT') or os.path.dirname(os.path.dirname(SRC))
BASE = 'https://renewmyvilla.com'
tpl = open(SRC + '/template.html').read()
CSS = tpl[tpl.index('<style>'):tpl.index('</style>') + 8] + '''
<style>
.lsw{display:flex;border:1.5px solid var(--line);border-radius:999px;padding:3px}
.lsw a{font:600 14px Inter,sans-serif;min-width:42px;min-height:36px;display:grid;place-items:center;border-radius:999px;text-decoration:none;color:var(--mute)}
.lsw a[aria-current]{background:var(--teal);color:#fff}
@media(max-width:820px){.lsw{margin-inline-start:auto}.nav .btn{margin-inline-start:0}}
@media(max-width:480px){.nav .in{gap:8px;padding:0 12px}.lsw a{min-width:34px;font-size:13px}.logo{font-size:17px}.logo svg{width:26px;height:26px}}
.cards{display:grid;gap:22px;margin-top:26px}
.card{display:grid;grid-template-columns:260px 1fr;gap:20px;text-decoration:none;color:inherit;border:1px solid var(--line);border-radius:18px;overflow:hidden}
.card img{width:100%;height:100%;object-fit:cover;aspect-ratio:16/10}
.card div{padding:18px 18px 18px 0}
.card h2{font-size:22px;margin:.2em 0 .4em}.card p{margin:0;color:var(--mute);font-size:16px}
.card:hover h2{color:var(--teal2)}
@media(max-width:640px){.card{grid-template-columns:1fr}.card div{padding:0 18px 18px}}
.soon{margin-top:30px;color:var(--mute);font-size:16px}
</style>'''
LOGO = tpl[tpl.index('<svg width="32"'):tpl.index('</svg>', tpl.index('<svg width="32"')) + 6]
WAICON = tpl[tpl.index('<svg width="18"'):tpl.index('</svg>', tpl.index('<svg width="18"')) + 6]
L = {'en': {'hl': 'en-GB',
        'pre': '',
        'q': '?lang=en',
        'nav': ['Services', 'How it works', 'Areas', 'Blog', 'Contact'],
        'quote': 'Free quote',
        'home': 'Home',
        'more': 'More guides:',
        'all': 'all RenewMyVilla articles',
        'svc': 'our services',
        'foot': 'Renovation, repairs and villa care in Dalaman, Göcek, Fethiye and Dalyan',
        'ititle': 'Villa Care Guides for Turkey | RenewMyVilla Blog',
        'ih1': 'Villa care guides',
        'idesc': 'Practical guides for villa owners in Dalaman, Göcek, Fethiye and Dalyan: winter closing, damp, painting, pools, air conditioning and looking after your home from the UK.',
        'ilead': 'Practical advice for owners of holiday homes in Dalaman, Göcek, Fethiye and Dalyan, written by the team that does the work.',
        'wa2': 'Hello, I would like a quote for my villa.',
        'soon': 'A new guide every day. Next: flat roof and roof terrace leaks, and how waterproofing works on a Turkish villa.'},
 'tr': {'hl': 'tr',
        'pre': '/tr',
        'q': '?lang=tr',
        'nav': ['Hizmetler', 'Nasıl çalışıyoruz', 'Bölgeler', 'Blog', 'İletişim'],
        'quote': 'Ücretsiz teklif',
        'home': 'Ana sayfa',
        'more': 'Diğer rehberler:',
        'all': 'tüm RenewMyVilla yazıları',
        'svc': 'hizmetlerimiz',
        'foot': "Dalaman, Göcek, Fethiye ve Dalyan'da tadilat, onarım ve villa bakımı",
        'ititle': 'Villa Bakım Rehberleri | RenewMyVilla Blog',
        'ih1': 'Villa bakım rehberleri',
        'idesc': "Dalaman, Göcek, Fethiye ve Dalyan'daki villa sahipleri için pratik rehberler: kışa hazırlık, nem, boya, havuz, klima ve evinize uzaktan bakım.",
        'ilead': "Dalaman, Göcek, Fethiye ve Dalyan'da tatil evi olanlar için, işi yapan ekipten pratik öneriler.",
        'wa2': 'Merhaba, villam için teklif almak istiyorum.',
        'soon': "Her gün yeni bir rehber. Sıradaki: düz çatı ve çatı terası sızıntıları, villada su yalıtımı nasıl yapılır."},
 'ru': {'hl': 'ru',
        'pre': '/ru',
        'q': '?lang=ru',
        'nav': ['Услуги', 'Как мы работаем', 'Районы', 'Блог', 'Контакты'],
        'quote': 'Бесплатный расчёт',
        'home': 'Главная',
        'more': 'Другие статьи:',
        'all': 'все статьи RenewMyVilla',
        'svc': 'наши услуги',
        'foot': 'Ремонт и обслуживание вилл в Даламане, Гёджеке, Фетхие и Дальяне',
        'ititle': 'Советы по уходу за виллой в Турции | Блог RenewMyVilla',
        'ih1': 'Советы по уходу за виллой',
        'idesc': 'Практичные советы для владельцев вилл в Даламане, Гёджеке, Фетхие и Дальяне: подготовка к зиме, сырость, покраска, бассейн, кондиционеры и уход за домом издалека.',
        'ilead': 'Практичные советы для владельцев домов для отдыха в Даламане, Гёджеке, Фетхие и Дальяне от команды, которая делает эту работу.',
        'wa2': 'Здравствуйте, хочу получить расчёт для моей виллы.',
        'soon': 'Новая статья каждый день. Следующая: протечки плоской крыши и террасы и гидроизоляция виллы в Турции.'}}
POSTS = [dict(slug='closing-villa-for-winter-turkey', date='2026-12-12', img='villa-winter.webp', t={'en': {'crumb': 'Winter checklist',
        'by': 'By the RenewMyVilla team · 12 December 2026 · 7 min read',
        'title': "Closing Your Turkish Villa for Winter: Owner's Checklist",
        'h1': 'Closing Your Turkish Villa for Winter: A Checklist for Fethiye, Göcek, Dalaman and Dalyan Owners',
        'desc': 'A practical winter checklist for villa owners in Fethiye, Göcek, Dalaman and Dalyan: water, power, damp, pool, garden and security before you fly home.',
        'alt': 'White villa with teal shutters and a pool on the Turquoise Coast in late afternoon light',
        'cap': 'Illustration of a villa on the Turquoise Coast.',
        'wa': 'Hello, I read your winter checklist and would like a quote.',
        'ctah': 'Would you rather someone else did all this?',
        'ctap': 'We close villas for winter, visit them every month with a photo report, and get them ready for the season. English-speaking team in Dalaman, Göcek, Fethiye and Dalyan.',
        'ctab': 'Free quote on WhatsApp: +90 850 308 06 53',
        'cdate': '12 December 2026 · 7 min read',
        'ch2': 'Closing Your Turkish Villa for Winter: A Checklist',
        'cp': 'Water, power, damp, pool, garden and security: what to do before you fly home for the winter.'},
 'tr': {'crumb': 'Kış kontrol listesi',
        'by': 'RenewMyVilla ekibi · 12 Aralık 2026 · 7 dakikalık okuma',
        'title': 'Villanızı Kışa Hazırlama: Ev Sahibi Kontrol Listesi',
        'h1': 'Villanızı Kışa Hazırlama: Fethiye, Göcek, Dalaman ve Dalyan Ev Sahipleri İçin Kontrol Listesi',
        'desc': 'Fethiye, Göcek, Dalaman ve Dalyan villa sahipleri için kış kontrol listesi: su, elektrik, nem, havuz, bahçe ve güvenlik.',
        'alt': "Turkuaz Kıyı'da ikindi ışığında turkuaz panjurlu, havuzlu beyaz villa",
        'cap': "Turkuaz Kıyı'da bir villanın illüstrasyonu.",
        'wa': 'Merhaba, kış kontrol listenizi okudum, teklif almak istiyorum.',
        'ctah': 'Bunları başkası yapsın mı istersiniz?',
        'ctap': "Villaları kışa hazırlıyor, her ay fotoğraflı raporla kontrol ediyor ve sezona hazırlıyoruz. Dalaman, Göcek, Fethiye ve Dalyan'da çalışıyoruz.",
        'ctab': "WhatsApp'tan ücretsiz teklif: +90 850 308 06 53",
        'cdate': '12 Aralık 2026 · 7 dakikalık okuma',
        'ch2': 'Villanızı Kışa Hazırlama: Kontrol Listesi',
        'cp': 'Su, elektrik, nem, havuz, bahçe ve güvenlik: kış için ayrılmadan önce yapılacaklar.'},
 'ru': {'crumb': 'Зимний чек-лист',
        'by': 'Команда RenewMyVilla · 12 декабря 2026 · 7 минут чтения',
        'title': 'Как закрыть виллу в Турции на зиму: чек-лист владельца',
        'h1': 'Как закрыть виллу в Турции на зиму: чек-лист для владельцев в Фетхие, Гёджеке, Даламане и Дальяне',
        'desc': 'Практичный зимний чек-лист для владельцев вилл в Фетхие, Гёджеке, Даламане и Дальяне: вода, электричество, сырость, бассейн, сад и безопасность.',
        'alt': 'Белая вилла с бирюзовыми ставнями и бассейном на Бирюзовом побережье',
        'cap': 'Иллюстрация виллы на Бирюзовом побережье.',
        'wa': 'Здравствуйте, я прочитал ваш зимний чек-лист и хочу получить расчёт.',
        'ctah': 'Хотите, чтобы всё это сделали за вас?',
        'ctap': 'Мы закрываем виллы на зиму, каждый месяц проверяем их с фотоотчётом и готовим к сезону. Работаем в Даламане, Гёджеке, Фетхие и Дальяне.',
        'ctab': 'Бесплатный расчёт в WhatsApp: +90 850 308 06 53',
        'cdate': '12 декабря 2026 · 7 минут чтения',
        'ch2': 'Как закрыть виллу на зиму: чек-лист',
        'cp': 'Вода, электричество, сырость, бассейн, сад и безопасность: что сделать перед отъездом на зиму.'}})]
exec(open(SRC + '/posts_extra.py').read()) if os.path.exists(SRC + '/posts_extra.py') else None
from urllib.parse import quote
def hreflang(path):
    out = ''.join(f'<link rel="alternate" hreflang="{v["hl"]}" href="{BASE}{v["pre"]}{path}">\n' for k, v in L.items())
    return out + f'<link rel="alternate" hreflang="x-default" href="{BASE}{path}">\n'
def head(lg, title, desc, path, extra=''):
    v = L[lg]
    return f'''<!DOCTYPE html>
<html lang="{v['hl']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{v['pre']}{path}">
{hreflang(path)}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
{extra}{CSS}
</head>
<body>'''
def nav(lg, path, wa):
    v = L[lg]; n = v['nav']; h = '/' + v['q']
    sw = ''.join(f'<a href="{L[k]["pre"]}{path}" hreflang="{L[k]["hl"]}"' + (' aria-current="true"' if k == lg else '') + f'>{k.upper()}</a>' for k in L)
    return f'''
<header class="nav">
  <div class="in">
    <a class="logo" href="{h}" aria-label="RenewMyVilla">{LOGO}<span>Renew<b>MyVilla</b></span></a>
    <nav class="links" aria-label="Main">
      <a href="{h}#services">{n[0]}</a><a href="{h}#how">{n[1]}</a><a href="{h}#areas">{n[2]}</a><a href="{v['pre']}/blog/" aria-current="page">{n[3]}</a><a href="{h}#contact">{n[4]}</a>
    </nav>
    <div class="lsw" role="group" aria-label="Language">{sw}</div>
    <a class="btn" href="https://wa.me/908503080653?text={quote(wa)}" rel="noopener">{WAICON}<span>{v['quote']}</span></a>
  </div>
</header>
'''
def foot(lg):
    v = L[lg]; h = '/' + v['q']
    return f'''
<footer>
  <div class="in">
    <span>© 2026 RenewMyVilla · {v['foot']}</span>
    <span><a href="{h}">{v['home']}</a> · <a href="{v['pre']}/blog/">{v['nav'][3]}</a> · <a href="mailto:renewmyvilla@gmail.com">renewmyvilla@gmail.com</a> · <a href="https://www.instagram.com/renewmyvilla/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/renewmyvilla" target="_blank" rel="noopener">Facebook</a></span>
  </div>
</footer>
</body>
</html>
'''

def card(lg, P):
    v = L[lg]; t = P['t'][lg]
    return f'''    <a class="card" href="{v['pre']}/blog/{P['slug']}/">
      <img src="/blog/img/{P['img']}" width="1600" height="900" alt="{t['alt']}" loading="lazy">
      <div><p>{t['cdate']}</p><h2>{t['ch2']}</h2><p>{t['cp']}</p></div>
    </a>'''

for P in POSTS:
    for lg, v in L.items():
        t = P['t'][lg]; path = f"/blog/{P['slug']}/"; img = f"{BASE}/blog/img/{P['img']}"
        ld = ('<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": t['h1'], "description": t['desc'],
              "image": img, "datePublished": P['date'], "dateModified": P['date'], "inLanguage": v['hl'],
              "author": {"@type": "Organization", "name": "RenewMyVilla", "url": BASE + "/"}, "publisher": {"@type": "Organization", "name": "RenewMyVilla", "url": BASE + "/"},
              "mainEntityOfPage": BASE + v['pre'] + path}, ensure_ascii=False, separators=(",", ":")) + '\n</script>\n')
        og = (f'<meta property="og:type" content="article">\n<meta property="og:title" content="{t["title"]}">\n<meta property="og:description" content="{t["desc"]}">\n'
              f'<meta property="og:url" content="{BASE}{v["pre"]}{path}">\n<meta property="og:image" content="{img}">\n<meta name="twitter:card" content="summary_large_image">\n')
        body = open(f"{SRC}/body_{P['slug']}_{lg}.html").read()
        fm = re.search(r'<section class="faq">(.*?)</section>', body, re.S)
        if fm:
            qa = re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', fm.group(1), re.S)
            strip = lambda x: re.sub(r'<[^>]+>', '', x).strip()
            if qa:
                ld += ('<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": v['hl'],
                       "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a_)}} for q, a_ in qa]},
                       ensure_ascii=False, separators=(",", ":")) + '\n</script>\n')
        html = head(lg, t['title'], t['desc'], path, og + ld) + nav(lg, path, t['wa']) + f'''
<article>
  <p class="crumb"><a href="/{v['q']}">{v['home']}</a> › <a href="{v['pre']}/blog/">{v['nav'][3]}</a> › {t['crumb']}</p>
  <h1>{t['h1']}</h1>
  <p class="meta">{t['by']}</p>
  <img class="hero" src="/blog/img/{P['img']}" width="1600" height="900" alt="{t['alt']}">
  <p class="cap">{t['cap']}</p>

{body}
  <section class="cta" aria-labelledby="cta-h">
    <h2 id="cta-h">{t['ctah']}</h2>
    <p>{t['ctap']}</p>
    <a class="btn" href="https://wa.me/908503080653?text={quote(t['wa'])}" rel="noopener"><span>{t['ctab']}</span></a>
  </section>
  <p style="font-size:15px;color:var(--mute)">{v['more']} <a href="{v['pre']}/blog/">{v['all']}</a> · <a href="/{v['q']}#services">{v['svc']}</a></p>
</article>
''' + foot(lg)
        d = ROOT + v['pre'] + path; os.makedirs(d, exist_ok=True); open(d + 'index.html', 'w').write(html)

for lg, v in L.items():
    ipath = '/blog/'
    cards = '\n'.join(card(lg, P) for P in sorted(POSTS, key=lambda P: P['date'], reverse=True))
    ihtml = head(lg, v['ititle'], v['idesc'], ipath) + nav(lg, ipath, v['wa2']) + f'''
<article style="max-width:900px">
  <p class="crumb"><a href="/{v['q']}">{v['home']}</a> › {v['nav'][3]}</p>
  <h1>{v['ih1']}</h1>
  <p class="meta" style="font-size:18px">{v['ilead']}</p>
  <div class="cards">
{cards}
  </div>
  <p class="soon">{v['soon']}</p>
</article>
''' + foot(lg)
    d = ROOT + v['pre'] + ipath; os.makedirs(d, exist_ok=True); open(d + 'index.html', 'w').write(ihtml)
print('built', len(POSTS), 'posts')

# sitemap with language alternates
def alts(path):
    return ''.join(f'    <xhtml:link rel="alternate" hreflang="{v["hl"]}" href="{BASE}{v["pre"]}{path}"/>\n' for v in L.values()) + f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{path}"/>\n'
latest = max(P['date'] for P in POSTS)
urls = [f'  <url>\n    <loc>{BASE}/</loc>\n    <lastmod>{latest}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>1.0</priority>\n  </url>']
for path, date, pr, cf in [('/blog/', latest, '0.8', 'weekly')] + [(f"/blog/{P['slug']}/", P['date'], '0.7', 'monthly') for P in sorted(POSTS, key=lambda P: P['date'], reverse=True)]:
    for v in L.values():
        urls.append(f'  <url>\n    <loc>{BASE}{v["pre"]}{path}</loc>\n{alts(path)}    <lastmod>{date}</lastmod>\n    <changefreq>{cf}</changefreq>\n    <priority>{pr}</priority>\n  </url>')
open(ROOT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')
print('sitemap', len(urls), 'urls')
