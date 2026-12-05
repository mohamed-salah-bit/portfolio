#!/usr/bin/env python3
"""Builds the static site into dist/ from content/*.json and static/.
Run: python3 build.py   (no packages needed)."""
import json, os, shutil
from html import escape as e
R = os.path.dirname(os.path.abspath(__file__))
C = lambda n: json.load(open(os.path.join(R, 'content', n + '.json'), encoding='utf-8'))
OUT = os.path.join(R, 'dist')
NAV = [('index', 'Home'), ('surveys', 'Surveys'), ('work', 'Fieldwork'), ('background', 'Record'), ('certificates', 'Certificates')]
home, surv, rec, fw, cert = C('home'), C('surveys'), C('record'), C('fieldwork'), C('certificates')
def img(p): return (p or '').lstrip('/')
def page(name, title, body):
    nav = ''.join('<a href="%s.html"%s>%s</a>' % (k, ' class="on"' if k == name else '', v) for k, v in NAV)
    return f'''<!doctype html><html lang="en" class="no-js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<meta name="description" content="Mohamed Salah, marine surveyor and ASNT NDT Level I inspector, Port Said, Egypt. Draft, bunker, cargo, cargo damage, P&amp;I and condition surveys.">
<link rel="stylesheet" href="style.css"></head><body>
<header class="hdr"><div class="wrap hdr-in"><a class="brand" href="index.html">MOHAMED<span>.</span>SALAH</a><button class="menu-btn" aria-expanded="false" aria-label="Menu">Menu</button><nav>{nav}</nav></div></header>
{body}
<footer><div class="wrap"><span>{e(home['footer_left'])}</span><span>{e(home['footer_right'])}</span></div></footer>
<script src="site.js"></script></body></html>'''
def cards(items):
    return '<div class="cards">' + ''.join(f'<article class="card rv"><span class="no">{i+1:02d}</span><h3>{e(s["title"])}</h3><p>{e(s["text"])}</p></article>' for i, s in enumerate(items)) + '</div>'
def steps(l):
    return '<ol class="steps rv">' + ''.join(f'<li><b>{e(s["title"])}</b>{e(s["text"])}</li>' for s in l) + '</ol>'
def tl(items):
    out = ''
    for j in items:
        b = ''.join(f'<li>{e(x)}</li>' for x in j.get('bullets', []))
        out += f'<li><div class="when">{e(j["when"])}</div><h3>{e(j["title"])}</h3><div class="org">{e(j["org"])}</div>' + (f'<ul>{b}</ul>' if b else '') + '</li>'
    return out
H = home
stats = ''.join(f'<div class="stat"><b><i data-count="{int(s["number"])}">{int(s["number"])}</i></b><span>{e(s["label"])}</span></div>' for s in H['stats'])
ndt_img = img(cert['items'][0]['image']) if cert['items'] else ''
home_html = f'''
<section class="hero"><div class="wrap hero-grid"><div>
<span class="eyebrow">{e(H['eyebrow'])}</span>
<h1>{e(H['title_line1'])}<br><em>{e(H['title_line2'])}</em></h1>
<p class="lede">{e(H['lede'])}</p>
<a class="btn pri" href="#contact">Contact</a><a class="btn sec" href="surveys.html">Survey scope</a></div>
<div class="portrait"><img src="headshot.jpg" alt="Mohamed Salah, marine surveyor"></div></div></section>
<section class="stats"><div class="wrap stats-grid">{stats}</div></section>
<section class="light2"><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Scope</span><h2>{e(H['scope_title'])}</h2><p class="lede">{e(H['scope_lede'])}</p></div>
{cards(surv['surveys'])}<p class="rv" style="margin-top:36px"><a class="link" href="surveys.html">Full survey scope</a></p></div></section>
<section class="dark"><div class="wrap split"><div class="rv"><span class="eyebrow">Qualification</span><h2>{e(H['ndt_title'])}</h2><p class="lede" style="margin:22px 0 28px">{e(H['ndt_text'])}</p><a class="link" href="certificates.html">Certificate index</a></div>
<button class="zoom rv" data-lb="{e(ndt_img)}" data-cap="{e(cert['items'][0]['title'] if cert['items'] else '')}" aria-label="Enlarge certificate"><img src="{e(ndt_img)}" alt="Certificate"></button></div></section>
<section><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Method</span><h2>{e(H['method_title'])}</h2><p class="lede">{e(H['method_lede'])}</p></div>
{steps(H['method_steps'])}</div></section>
<section class="ink" id="contact"><div class="wrap contact rv"><span class="eyebrow">Contact</span><h2>{e(H['contact_title'])}</h2><p class="lede" style="margin-bottom:30px">{e(H['contact_text'])}</p><p><a class="mail" href="mailto:{e(H['email'])}">{e(H['email'])}</a></p><p style="margin-top:18px"><a class="link" href="{e(H['linkedin'])}">LinkedIn profile</a></p></div></section>'''
S = surv
sv = f'''<section class="phero"><div class="wrap"><span class="eyebrow">Survey scope</span><h1>{e(S['title'])}</h1><p class="lede">{e(S['lede'])}</p></div></section>
<section class="light2"><div class="wrap">{cards(S['surveys'])}</div></section>
<section class="dark"><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Reporting</span><h2>{e(S['reporting_title'])}</h2><p class="lede">{e(S['reporting_lede'])}</p></div>
{steps(S['steps'])}</div></section>
<section><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Non-destructive testing</span><h2>{e(S['ndt_title'])}</h2><p class="lede">{e(S['ndt_lede'])}</p></div><p class="rv"><a class="link" href="certificates.html">Certificate index</a></p></div></section>'''
cat = {c['id']: c['name'] for c in fw['categories']}
P = [p for p in fw['photos'] if p.get('category') in cat]
tabs = '<button class="tab on" data-f="all">All <small>%d</small></button>' % len(P) + ''.join(f'<button class="tab" data-f="{e(k)}">{e(v)} <small>{sum(1 for p in P if p["category"] == k)}</small></button>' for k, v in cat.items())
tiles = ''.join(f'<button class="tile" data-cat="{e(p["category"])}" data-lb="{e(img(p["image"]))}" data-cap="{e(p["title"])}" data-catname="{e(cat[p["category"]])}" aria-label="Enlarge: {e(p["title"])}"><img src="{e(img(p["image"]))}" alt="{e(p["title"])}" loading="lazy" width="1200" height="900"><span>{e(p["title"])}<small>{e(p.get("caption",""))}</small></span></button>' for p in P)
wk = f'''<section class="phero"><div class="wrap"><span class="eyebrow">Fieldwork</span><h1>{e(fw['title'])}</h1><p class="lede">{e(fw['lede'])}</p></div></section>
<section class="light2"><div class="wrap"><div class="tabs" role="tablist">{tabs}</div><div class="gallery">{tiles}</div></div></section>'''
def skills(g): return '<div><h3 style="margin-bottom:14px">%s</h3><div class="chips">%s</div></div>' % (e(g['group']), ''.join(f'<span class="chip">{e(c)}</span>' for c in g['chips']))
bg = f'''<section class="phero"><div class="wrap"><span class="eyebrow">Record</span><h1>{e(rec['title'])}</h1><p class="lede">{e(rec['lede'])}</p></div></section>
<section class="dark"><div class="wrap split" style="align-items:start"><div class="rv"><span class="eyebrow">Employment</span><h2>Experience</h2></div><ol class="tl rv">{tl(rec['experience'])}</ol></div></section>
<section class="light2"><div class="wrap split light" style="align-items:start"><div class="rv"><span class="eyebrow">Placements</span><h2>Training</h2></div><ol class="tl rv">{tl(rec['training'])}</ol></div></section>
<section class="dark"><div class="wrap split" style="align-items:start"><div class="rv"><span class="eyebrow">Education</span><h2>Qualifications</h2></div><ol class="tl rv">{tl(rec['education'])}</ol></div></section>
<section class="ink"><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Competence</span><h2>Skills and languages</h2></div><div class="skills rv">{''.join(skills(g) for g in rec['skills'])}</div></div></section>'''
ct = ''.join(f'<figure class="card rv" style="margin:0"><button class="zoom" data-lb="{e(img(i["image"]))}" data-cap="{e(i["title"])}" aria-label="Enlarge: {e(i["title"])}"><img src="{e(img(i["image"]))}" alt="{e(i["title"])}"></button><span class="no" style="margin:22px 0 10px">{n+1:02d}</span><h3>{e(i["title"])}</h3><p style="margin-top:8px">{e(i.get("description",""))}</p></figure>' for n, i in enumerate(cert['items']))
cp = f'''<section class="phero"><div class="wrap"><span class="eyebrow">Certificate index</span><h1>{e(cert['title'])}</h1><p class="lede">{e(cert['lede'])}</p></div></section>
<section class="light2"><div class="wrap"><div class="cards">{ct}</div></div></section>'''
if os.path.isdir(OUT): shutil.rmtree(OUT)
shutil.copytree(os.path.join(R, 'static'), OUT)
if os.path.isdir(os.path.join(R, 'admin')): shutil.copytree(os.path.join(R, 'admin'), os.path.join(OUT, 'admin'))
for n, t, b in [('index', H['page_title'], home_html), ('surveys', S['page_title'], sv), ('work', fw['page_title'], wk), ('background', rec['page_title'], bg), ('certificates', cert['page_title'], cp)]:
    open(os.path.join(OUT, n + '.html'), 'w', encoding='utf-8').write(page(n, t, b))
print('built', len(P), 'photos,', len(cert['items']), 'certificates')
