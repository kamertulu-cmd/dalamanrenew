import json, sys, base64, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
FONTS = HERE / 'node_modules/@fontsource/manrope/files'

def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

CSS = """
@font-face{font-family:M;font-weight:500;src:url(data:font/woff2;base64,%s)}
@font-face{font-family:M;font-weight:700;src:url(data:font/woff2;base64,%s)}
@font-face{font-family:M;font-weight:800;src:url(data:font/woff2;base64,%s)}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:M,sans-serif;background:#ccc}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;color:#13222a;background:#f3eee5;padding:96px 88px}
.s.teal{background:#0b6b75;color:#fff}
.top{display:flex;align-items:center;gap:16px;font-weight:800;font-size:30px;letter-spacing:.2px}
.top svg{width:46px;height:46px}
.pg{position:absolute;right:88px;top:104px;font-weight:700;font-size:26px;opacity:.55}
.kick{margin-top:64px;font-weight:700;font-size:30px;letter-spacing:2px;text-transform:uppercase;color:#c2185b}
.teal .kick{color:#ffd1e3}
h1{font-weight:800;font-size:84px;line-height:1.04;letter-spacing:-1.5px;margin-top:22px}
h2{font-weight:800;font-size:66px;line-height:1.08;letter-spacing:-1px;margin-top:22px}
.lead{font-weight:500;font-size:36px;line-height:1.38;margin-top:28px;opacity:.85}
.img{position:absolute;left:0;right:0;bottom:0;height:560px;background-size:cover;background-position:center}
.swipe{position:absolute;right:88px;bottom:620px;background:#c2185b;color:#fff;font-weight:800;font-size:30px;padding:18px 30px;border-radius:999px}
.items{margin-top:44px;display:flex;flex-direction:column;gap:22px}
.it{background:#fff;border-radius:26px;padding:26px 30px;display:flex;gap:24px;align-items:flex-start;box-shadow:0 2px 0 #dde5e6}
.teal .it{background:rgba(255,255,255,.1);box-shadow:none}
.n{flex:none;width:58px;height:58px;border-radius:50%%;background:#0b6b75;color:#fff;font-weight:800;font-size:30px;display:grid;place-items:center}
.teal .n{background:#fff;color:#0b6b75}
.n.ok{background:#2f8f5b}
.it b{display:block;font-weight:800;font-size:36px;line-height:1.15}
.it span{display:block;font-weight:500;font-size:28px;line-height:1.35;margin-top:6px;opacity:.8}
.cta{position:absolute;left:88px;right:88px;bottom:96px}
.wa{display:inline-block;margin-top:34px;background:#25d366;color:#08331a;font-weight:800;font-size:38px;padding:24px 36px;border-radius:999px}
.url{margin-top:26px;font-weight:700;font-size:34px;opacity:.9}
.foot{position:absolute;left:88px;right:88px;bottom:70px;font-weight:700;font-size:24px;opacity:.5}
"""

LOGO = '<svg viewBox="0 0 48 48"><path d="M24 6 4 22h6v20h28V22h6z" fill="%s"/><rect x="20" y="28" width="8" height="14" rx="1" fill="%s"/></svg>'

def slide(d, i, n, img):
    cls = 's teal' if d.get('teal') else 's'
    wall, door = ('#fff', '#c2185b') if d.get('teal') else ('#0b6b75', '#c2185b')
    h = [f'<div class="{cls}">',
         f'<div class="top">{LOGO % (wall, door)}RenewMyVilla</div>',
         f'<div class="pg">{i}/{n}</div>']
    if d.get('kick'): h.append(f'<div class="kick">{d["kick"]}</div>')
    if d.get('h1'): h.append(f'<h1>{d["h1"]}</h1>')
    if d.get('h2'): h.append(f'<h2>{d["h2"]}</h2>')
    if d.get('lead'): h.append(f'<p class="lead">{d["lead"]}</p>')
    if d.get('items'):
        h.append('<div class="items">')
        for k, it in enumerate(d['items'], 1):
            mark = '✓' if d.get('check') else str(k)
            ok = ' ok' if d.get('check') else ''
            sub = f'<span>{it[1]}</span>' if len(it) > 1 and it[1] else ''
            h.append(f'<div class="it"><div class="n{ok}">{mark}</div><div><b>{it[0]}</b>{sub}</div></div>')
        h.append('</div>')
    if d.get('img'):
        h.append(f'<div class="img" style="background-image:url(data:image/webp;base64,{img})"></div>')
        h.append(f'<div class="swipe">{d.get("swipe","Swipe →")}</div>')
    if d.get('cta'):
        c = d['cta']
        h.append(f'<div class="cta"><div class="wa">{c["wa"]}</div><div class="url">{c["url"]}</div></div>')
    if d.get('foot'): h.append(f'<div class="foot">{d["foot"]}</div>')
    h.append('</div>')
    return ''.join(h)

def main(spec_path, out_dir):
    spec = json.load(open(spec_path))
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    img = b64((pathlib.Path(spec_path).parent / spec['image']).resolve()) if spec.get('image') else ''
    css = CSS % (b64(FONTS / 'manrope-latin-500-normal.woff2'), b64(FONTS / 'manrope-latin-700-normal.woff2'), b64(FONTS / 'manrope-latin-800-normal.woff2'))
    n = len(spec['slides'])
    body = ''.join(slide(d, i, n, img) for i, d in enumerate(spec['slides'], 1))
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'
    (out / 'slides.html').write_text(html)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        pg.set_content(html); pg.wait_for_timeout(400)
        over = pg.evaluate("""[...document.querySelectorAll('.s')].map((s,i)=>{const r=s.getBoundingClientRect();let bad=[];s.querySelectorAll('.items,.cta,.lead,h1,h2').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>r.bottom-60)bad.push(e.className||e.tagName)});const it=s.querySelector('.items');const cta=s.querySelector('.cta');if(it&&cta&&it.getBoundingClientRect().bottom>cta.getBoundingClientRect().top-20)bad.push('items-overlap-cta');const img=s.querySelector('.img');const tx=s.querySelector('h1,h2,.lead');if(img){const last=[...s.querySelectorAll('h1,h2,.lead')].pop();if(last.getBoundingClientRect().bottom>img.getBoundingClientRect().top-90)bad.push('text-overlap-img')}return [i+1,bad]})""")
        print('overflow check:', over)
        for i, el in enumerate(pg.query_selector_all('.s'), 1):
            el.screenshot(path=str(out / f'{i:02d}.jpg'), type='jpeg', quality=92)
        b.close()

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
