"""Build the dependency-free ZAF Academy website. Run: python build.py"""
import json, re, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
PAGES = json.loads((ROOT / 'content/pages.json').read_text())
BASE = 'https://zulqarnaincxs.github.io/ZAF/'
esc = html.escape
source = (ROOT / 'content/home-template.txt').read_text()
css = re.search(r'<style>(.*?)</style>', source, re.S)[1]
extra = """
.navlinks{gap:21px}.navlinks [aria-current=page]{color:#9a6b16;text-decoration:underline;text-underline-offset:6px}
.pagehero{padding:55px 0 48px;background:linear-gradient(115deg,#f8f7f2 45%,#e5ecdf)}
.crumb{font-size:11px;color:var(--muted);margin-bottom:30px;display:flex;gap:10px;flex-wrap:wrap}
.crumb a{text-decoration:underline;text-underline-offset:3px}
.pagehero h1{font:normal clamp(38px,5vw,62px)/1.12 Georgia;letter-spacing:-.035em;max-width:850px;margin:19px 0}
.pagehero .intro{max-width:710px}.readingmeta{font-size:11px;color:var(--muted);margin-top:20px}
.articlelayout{display:grid;grid-template-columns:minmax(0,760px) 255px;gap:65px;padding-top:50px;padding-bottom:70px;align-items:start}
.longform h2{font:normal 29px/1.25 Georgia;letter-spacing:-.02em;margin:0 0 18px}
.longform p{font-size:16px;line-height:1.9;color:#4f6158;margin:0}
.longform section{margin-bottom:38px;scroll-margin-top:105px}
.toc{position:sticky;top:110px;border:1px solid var(--line);padding:24px;border-radius:8px;background:#fffdf7}
.toc h2{font-size:12px;letter-spacing:.08em;margin:0 0 15px}.toc ol{padding-left:17px;margin:0 0 24px;font-size:12px}
.toc li{margin-bottom:12px}.toc a:hover{text-decoration:underline}.toc .btn{width:100%;font-size:11px}
.toc small{display:block;font-size:11px;color:var(--muted);margin:15px 0}
.related{padding:45px 0;background:#eaf0e5}.related h2{font:normal 32px Georgia;margin:0 0 25px}
.related .course h3{font-size:24px}.directory{padding-top:45px}.directory .course h3{font-size:25px}
.directory .cards{grid-template-columns:repeat(3,minmax(0,1fr))}.directory .course{margin:0}
.directory h2{font:normal 32px Georgia;margin:0 0 25px}.directory .course p{flex:1}
.mega{display:grid;grid-template-columns:repeat(4,1fr);gap:30px;margin-bottom:38px}
.mega h3{font-size:12px;letter-spacing:.1em;text-transform:uppercase}.mega a{display:block;color:var(--muted);font-size:12px;margin:7px 0}.mega a:hover{text-decoration:underline}
.sources{font-size:12px!important;border-top:1px solid var(--line);padding-top:20px;margin-top:30px!important}.sources a{text-decoration:underline}
.navlinks a{white-space:nowrap}.enrolpanel{padding:55px 0;background:#eff1e9}.enrolpanel .contactgrid{align-items:start}
@media(min-width:681px) and (max-width:900px){.menu{display:block}.navlinks{display:none;position:absolute;top:82px;left:0;right:0;background:var(--cream);padding:22px 25px;border-bottom:1px solid var(--line);flex-direction:column;align-items:stretch}.navlinks.open{display:flex}.navlinks .btn{display:flex}}
@media(max-width:950px){.navlinks{gap:14px;font-size:12px}.articlelayout{gap:30px;grid-template-columns:minmax(0,1fr) 230px}}
@media(max-width:760px){.articlelayout{display:flex;flex-direction:column;gap:28px}.toc{position:static;width:100%;order:-1}.toc ol{display:none}.toc h2{margin-bottom:10px}.toc small{margin:8px 0}.toc .btn{max-width:260px}.directory .cards{grid-template-columns:1fr}.mega{grid-template-columns:1fr 1fr;gap:22px}.longform p{font-size:15px;line-height:1.85}.pagehero{padding:35px 0}.pagehero h1{font-size:40px}.longform h2{font-size:26px}.navlinks{gap:11px}.navlinks .btn{padding:10px}}
"""
(ROOT/'assets/site.css').write_text(css+extra)
script = re.search(r'<script>(.*?)</script>',source,re.S)[1]
script = script.replace("document.querySelector('#enquiry').addEventListener", "document.querySelector('#enquiry')?.addEventListener")
script = script.replace("document.querySelector('#programme').value=a.dataset.programme", "document.querySelector('#programme')&&(document.querySelector('#programme').value=a.dataset.programme)")
(ROOT/'assets/site.js').write_text(script)
by_slug={p['slug']:p for p in PAGES}
groups={'Programmes':['programmes','igcse','o-level','a-level'], 'Subject guides':['courses','mathematics-tuition','physics-tuition','chemistry-tuition','biology-tuition','english-tuition'], 'Tuition & academy':['tuition','online-tuition','hybrid-learning','about','admissions'], 'Learning journal':['blog','blog/revision-timetable','blog/past-paper-practice','blog/o-level-to-a-level','blog/online-vs-in-person']}
def href(slug,prefix=''):
    return prefix+slug+'.html'
def brand(prefix):
    return f'<a class="brand" href="{prefix}index.html" aria-label="ZAF Academy home"><span class="mark" aria-hidden="true">Z</span><span><strong>ZAF</strong><small>ACADEMY</small></span></a>'
def nav(prefix,slug=''):
    items=[('programmes','Programmes'),('courses','Courses'),('tuition','Tuition'),('blog','Blog'),('about','About')]
    links=''.join(f'<a href="{href(s,prefix)}"'+(' aria-current="page"' if slug==s else '')+f'>{name}</a>' for s,name in items)
    return f'<header><nav class="wrap" aria-label="Main navigation">{brand(prefix)}<button class="menu" aria-expanded="false" aria-controls="navlinks">Menu ☰</button><div class="navlinks" id="navlinks">{links}<a class="btn" href="{href("admissions",prefix)}">Enquire now ↗</a></div></nav></header>'
def footer(prefix):
    cols=''.join('<div><h3>'+name+'</h3>'+''.join(f'<a href="{href(s,prefix)}">{esc(by_slug[s]["title"])}</a>' for s in slugs)+'</div>' for name,slugs in groups.items())
    return f'<footer class="footer"><div class="wrap"><div class="mega">{cols}</div><div class="footrow">{brand(prefix)}<p>© <span id="year">2026</span> ZAF Academy. Learn. Practise. Progress.</p><a href="tel:+923339199236">0333 9199236</a></div></div></footer><a class="wa" href="https://wa.me/923339199236" target="_blank" rel="noopener" aria-label="Chat with ZAF Academy on WhatsApp">WhatsApp us ↗</a>'
def cards(slugs,prefix):
    return '<div class="cards">'+''.join(f'<article class="course"><span class="eyebrow">{esc(by_slug[s]["tag"])}</span><h3>{esc(by_slug[s]["title"])}</h3><p>{esc(by_slug[s]["intro"])}</p><a href="{href(s,prefix)}">Read more <span aria-hidden="true">↗</span></a></article>' for s in slugs)+'</div>'
def directory(slug,prefix):
    indexes={'programmes':['igcse','o-level','a-level'],'courses':groups['Subject guides'][1:],'tuition':['online-tuition','hybrid-learning','admissions'],'blog':groups['Learning journal'][1:]}
    if slug not in indexes: return ''
    title='Latest study guides' if slug=='blog' else 'Explore your options'
    return f'<section class="wrap directory" aria-label="{title}"><h2>{title}</h2>{cards(indexes[slug],prefix)}</section>'
def head(title,desc,url,prefix,schema=None):
    ld=json.dumps(schema,ensure_ascii=False) if schema else ''
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | ZAF Academy</title><meta name="description" content="{esc(desc)}"><meta name="theme-color" content="#153d38"><link rel="canonical" href="{url}"><meta property="og:title" content="{esc(title)} | ZAF Academy"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><link rel="stylesheet" href="{prefix}assets/site.css">'+(f'<script type="application/ld+json">{ld}</script>' if ld else '')+'</head><body>'
top='<a href="#main" class="skip">Skip to content</a><div class="topbar">Learning that fits your world <span>•</span> Online & in-person tuition</div>'
sources={'igcse':('Official IGCSE programme information','https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-upper-secondary/cambridge-igcse/'),'o-level':('Official O Level programme information','https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-upper-secondary/cambridge-o-level/'),'a-level':('Official AS & A Level subject information','https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-advanced/cambridge-international-as-and-a-levels/subjects/'),'blog/past-paper-practice':('Official Cambridge syllabus materials and past papers','https://www.cambridgeinternational.org/find-syllabus-materials/')}
form=re.search(r'<form class="form".*?</form>',source,re.S)[0]
counts={}
for p in PAGES:
    slug=p['slug']; prefix='../' if '/' in slug else ''
    words=sum(len(re.findall(r"\b[\w’'-]+\b",s[1])) for s in p['sections'])
    assert words>=500,(slug,words)
    counts[slug]=words
    url=BASE+slug+'.html'
    schema={'@context':'https://schema.org','@type':'Article' if slug.startswith('blog/') else 'WebPage','name':p['title'],'description':p['intro'],'url':url,'inLanguage':'en'}
    if slug.startswith('blog/'):schema.update({'headline':p['title'],'author':{'@type':'Organization','name':'ZAF Academy'}})
    crumb=f'<a href="{prefix}index.html">Home</a><span>/</span>'
    if slug.startswith('blog/'):crumb+=f'<a href="{prefix}blog.html">Blog</a><span>/</span>'
    crumb+=f'<span>{esc(p["title"])}</span>'
    hero=f'<section class="pagehero"><div class="wrap"><div class="crumb" aria-label="Breadcrumb">{crumb}</div><div class="eyebrow">{esc(p["tag"])}</div><h1>{esc(p["title"])}</h1><p class="intro">{esc(p["intro"])}</p><div class="readingmeta">{max(3,round(words/200))} minute read · ZAF Academy</div></div></section>'
    sections=''.join(f'<section id="section-{i}"><h2>{esc(h)}</h2><p>{esc(t)}</p></section>' for i,(h,t) in enumerate(p['sections'],1))
    if slug in sources:
        label,link=sources[slug]
        sections+=f'<p class="sources">Further reading: <a href="{link}" target="_blank" rel="noopener">{label} ↗</a>. Check the documents for your own examination year and syllabus.</p>'
    toc='<aside class="toc" aria-label="On this page"><h2>IN THIS GUIDE</h2><ol>'+''.join(f'<li><a href="#section-{i}">{esc(h)}</a></li>' for i,(h,t) in enumerate(p['sections'],1))+'</ol><a class="btn" href="https://wa.me/923339199236?text=Hello%20ZAF%20Academy%2C%20I%20would%20like%20to%20enquire%20about%20tuition." target="_blank" rel="noopener">Discuss tuition ↗</a><small>IGCSE · O Level · A Level<br>Online & in-person enquiries</small></aside>'
    article='<div class="wrap articlelayout"><article class="longform">'+sections+'</article>'+toc+'</div>'
    enrol=''
    if slug=='admissions':
        enrol='<section class="enrolpanel" id="enquire"><div class="wrap contactgrid"><div><div class="eyebrow">LET’S BEGIN</div><h2>Tell us about your studies.</h2><p>Prepare your message below, or contact us directly.</p><a class="contactnumber" href="tel:+923339199236">0333 9199236 ↗</a><p>Confirm the teaching location with us before an in-person visit.</p></div>'+form+'</div></section>'
    if slug.startswith('blog/'):rel=[s for s in groups['Learning journal'][1:] if s!=slug][:3]
    elif slug.endswith('-tuition') and slug!='online-tuition':rel=['courses','tuition','admissions']
    elif slug in ['igcse','o-level','a-level']:rel=['courses','hybrid-learning','admissions']
    else:rel=[s for s in ['programmes','blog','admissions','tuition'] if s!=slug][:3]
    related='<section class="related"><div class="wrap"><h2>Keep exploring.</h2>'+cards(rel,prefix)+'</div></section>'
    output=head(p['title'],p['intro'],url,prefix,schema)+top+nav(prefix,slug)+'<main id="main">'+hero+directory(slug,prefix)+article+enrol+related+'</main>'+footer(prefix)+f'<script src="{prefix}assets/site.js" defer></script></body></html>'
    dest=ROOT/(slug+'.html');dest.parent.mkdir(exist_ok=True,parents=True);dest.write_text(output)
# Preserve the original homepage composition, promote its sections into page links.
home=re.sub(r'<style>.*?</style>','<link rel="stylesheet" href="assets/site.css">',source,flags=re.S)
home=re.sub(r'<header>.*?</header>',nav(''),home,flags=re.S)
home=re.sub(r'<footer class="footer">.*?</footer>',footer(''),home,flags=re.S)
# footer() already includes the floating link.
home=re.sub(r'(<a class="wa".*?</a>)(?:<a class="wa".*?</a>)',r'\1',home,flags=re.S)
home=home.replace('<script>'+re.search(r'<script>(.*?)</script>',source,re.S)[1]+'</script>','<script src="assets/site.js" defer></script>')
home=home.replace('href="./"','href="index.html"')
for prog,slug in [('IGCSE','igcse'),('O Level','o-level'),('A Level','a-level')]:
    home=home.replace(f'href="#contact" data-programme="{prog}"',f'href="{slug}.html"')
home=home.replace('href="#programmes"','href="programmes.html"').replace('href="#hybrid"','href="hybrid-learning.html"')
home=home.replace('href="#admissions"','href="admissions.html"')
home=home.replace('<meta name="theme-color"',f'<link rel="canonical" href="{BASE}"><meta name="theme-color"',1)
blogsection='<section class="section"><div class="wrap"><div class="sectionhead"><div><div class="eyebrow">THE LEARNING JOURNAL</div><h2>Good habits.<br>A clearer way forward.</h2></div><a class="btn light" href="blog.html">Explore the blog ↗</a></div>'+cards(groups['Learning journal'][1:4],'')+'</div></section>'
home=home.replace('</main>',blogsection+'</main>')
(ROOT/'index.html').write_text(home)
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+BASE+path+'</loc></url>' for path in ['']+[p['slug']+'.html' for p in PAGES])+'</urlset>')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n')
(ROOT/'.nojekyll').write_text('')
(ROOT/'content/word-counts.json').write_text(json.dumps(counts,indent=2))
print(json.dumps({'new_pages':len(PAGES),'minimum_article_words':min(counts.values()),'total_article_words':sum(counts.values()),'counts':counts},indent=2))
