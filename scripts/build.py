from pathlib import Path
import re, json, html
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'public'
esc=html.escape
DATA=json.loads((ROOT/'content/projects.json').read_text())
PROFESSIONAL_SLUGS = ('china-commercial-truck', 'tym', 'dual-side', 'dedprz')
HIDDEN_SLUGS = {'truck-demo-poc'}
DATA = [project for project in DATA if project['slug'] not in HIDDEN_SLUGS]
professional = [project for project in DATA if project['slug'] in PROFESSIONAL_SLUGS]
other = [project for project in DATA if project['slug'] not in PROFESSIONAL_SLUGS]
RESUME='https://docs.google.com/document/d/1YlKa5ZuRMR9DLJ7JFTwKS4FwP5eNudg3/edit?usp=sharing'
EMAIL='minghong.peter.li@gmail.com'
def head(title,desc,image='assets/previews/tym.jpg',path='index.html'):
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | Ming-Hong Li</title><meta name="description" content="{esc(desc)}"><meta name="theme-color" content="#171B19"><meta property="og:title" content="{esc(title)} | Ming-Hong Li"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:image" content="https://minghongli.com/{esc(image)}"><link rel="canonical" href="https://minghongli.com/{'' if path=='index.html' else path}"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><script defer src="site.js"></script></head><body><a class="skip" href="#main">Skip to content</a><header class="header"><a class="brand" href="index.html" aria-label="Ming-Hong Li home">mhli<span>●</span></a><nav aria-label="Main navigation"><a href="index.html#work">Work</a><a href="other-projects.html">Other Projects</a><a href="index.html#about">About</a><a class="nav-contact" href="mailto:{EMAIL}">Let’s talk <span aria-hidden="true">↗</span></a></nav></header>'''
def footer():
 return f'''<footer class="footer"><a class="brand" href="index.html">mhli<span>●</span></a><p>© <span data-year>2026</span> Ming-Hong Li</p><a href="#main">Back to top ↑</a></footer></body></html>'''
def card(p,featured=False):
 return f'''<article class="project-card {'featured' if featured else ''}" data-category="{p['category']}"><a class="project-image" href="{p['slug']}.html" aria-label="View {esc(p['name'])} case study"><img src="assets/previews/{p['slug']}.jpg" width="1200" height="675" alt="{esc(p['name'])} — {esc(p['tag'])}" loading="lazy"><span class="image-arrow" aria-hidden="true">↗</span></a><div class="project-info"><div><p class="eyebrow">{esc(p['tag'])} <span> / {p.get('year','Exploration')}</span></p><h3><a href="{p['slug']}.html">{esc(p['name'])}</a></h3><p>{esc(p['summary'])}</p></div></div></article>'''
intro='UX/UI designer connecting people, interfaces, and the physical world. HMI, aviation, and digital product design.'
home=head('Ming-Hong (Peter) Li — UX/UI Designer',intro)
home+='''<main id="main"><section class="hero wrap"><div class="hero-top"><p class="eyebrow">UX/UI DESIGNER · HMI & DIGITAL PRODUCTS</p><p class="availability"><span></span> Open to opportunities</p></div><h1>Ming-Hong (Peter) Li</h1><div class="hero-bottom"><p>I design products that make complex information easier to understand<br class="hero-intro-break"> and help people make decisions and get things done.</p><a class="round-link" href="#work"><span>Explore my work</span><span class="circle" aria-hidden="true">↓</span></a></div><div class="credentials"><p><span class="credential-icon">✳</span> D&amp;AD New Blood Award <strong>2021</strong></p><p><span class="credential-icon">↗</span> Exhibited at Touch Taiwan <strong>2025</strong></p><p>HMI <span class="dot">·</span> Digital products <span class="dot">·</span> Physical experiences</p></div></section><section id="work" class="work wrap"><div class="section-heading"><div><h2>Selected Work</h2></div></div><div class="featured-grid">'''
home += ''.join(card(project, featured=(index == 0)) for index, project in enumerate(professional))
home+='''</div></section><section id="about" class="about"><div class="wrap about-grid"><div><h2>About</h2></div><div class="about-copy"><p>My work spans HMI, retail environments, aviation displays, and digital products. I work closely with the people building both hardware and software, connecting user needs with the realities of implementation.</p><a class="text-link" href="'''+RESUME+'''" target="_blank" rel="noopener">View my résumé ↗</a><dl class="expertise"><div><dt>Understand</dt><dd>User research · Benchmarking · HCI</dd></div><div><dt>Shape</dt><dd>Information architecture · Interaction flows · UX/UI</dd></div><div><dt>Connect</dt><dd>Prototyping · Hardware–software integration · Collaboration</dd></div></dl></div></div></section><section id="contact" class="contact wrap"><h2>Contact</h2><div class="contact-bottom"><a href="mailto:'''+EMAIL+'''">'''+EMAIL+''' <span aria-hidden="true">↗</span></a></div></section></main>'''
(OUT/'index.html').write_text(home+footer())
other_page = head('Other Projects', 'Academic projects, design research, and independent explorations.', path='other-projects.html')
other_page += """<main id="main" class="work wrap"><div class="section-heading"><div><h1>Other Projects</h1><p>Academic projects, design research, and independent explorations.</p></div></div><div class="more-grid">"""
other_page += ''.join(card(project) for project in other)
(OUT/'other-projects.html').write_text(other_page + '</div></main>' + footer())

for p in DATA:
 collection = professional if p in professional else other
 collection_url = 'index.html#work' if p in professional else 'other-projects.html'
 collection_label = 'Selected Work' if p in professional else 'Other Projects'
 s=head(p['name'],p['summary'],f"assets/previews/{p['slug']}.jpg",p['slug']+'.html')
 s+=f'''<main id="main"><section class="case-hero wrap"><a class="back" href="{collection_url}">← {collection_label}</a><p class="eyebrow">{esc(p['tag'])}</p><h1>{esc(p['name'])}</h1><p class="case-subtitle">{esc(p['headline'])}</p><dl class="project-meta">'''
 for label,val in p['meta']: s+=f'<div><dt>{esc(label)}</dt><dd>{esc(val)}</dd></div>'
 s+=f'''</dl><img class="case-cover" src="assets/previews/{p['slug']}.jpg" width="1200" height="675" alt="{esc(p['name'])} project overview" fetchpriority="high"></section><div class="case-layout wrap"><aside class="case-toc"><p class="eyebrow">IN THIS CASE STUDY</p><nav aria-label="Case study contents"><a href="#overview">01 · Overview</a><a href="#challenge">02 · The challenge</a><a href="#approach">03 · My contribution</a><a href="#project">04 · Design in detail</a></nav></aside><article class="case-body"><section id="overview"><h2>Overview</h2><p>{esc(p['overview'])}</p><div class="outcome"><span class="eyebrow">{esc(p['outcome_label'])}</span><p>{esc(p['outcome'])}</p></div></section><section id="challenge"><h2>The challenge</h2><p>{esc(p['brief'])}</p></section><section id="approach"><h2>My contribution</h2><p>{esc(p['solution'])}</p></section><section id="project"><h2>Design in detail</h2><p class="gallery-hint">Explore the original project boards. Select an image to view it in detail.</p><div class="gallery">'''
 for j,img in enumerate(p['images']):
  caption=p.get('captions',[])[j] if j<len(p.get('captions',[])) else f"{p['name']} · Project board {j+1:02d}"
  s+=f'''<figure><a class="enlarge" href="{esc(img)}" target="_blank" rel="noopener" aria-label="Enlarge {esc(caption)}"><img src="{esc(img)}" alt="{esc(caption)}" loading="lazy" decoding="async"><span aria-hidden="true">Expand ↗</span></a><figcaption>{esc(caption)}</figcaption></figure>'''
 nxt = collection[(collection.index(p) + 1) % len(collection)]
 s+=f'''</div></section></article></div><section class="next-project wrap"><p class="eyebrow">NEXT PROJECT</p><a href="{nxt['slug']}.html">{esc(nxt['name'])}<span aria-hidden="true">↗</span></a><a class="text-link" href="{collection_url}">View {collection_label}</a></section></main>'''
 (OUT/(p['slug']+'.html')).write_text(s+footer())
(OUT/'404.html').write_text(head('Page not found','Return to the portfolio of Ming-Hong Li.')+'<main id="main" class="wrap contact"><p class="eyebrow">404 / PAGE NOT FOUND</p><h1>Page not found</h1><a class="text-link" href="index.html">Explore the portfolio →</a></main>'+footer())
print(f'Built homepage, {len(DATA)} case studies, and 404 page.')
