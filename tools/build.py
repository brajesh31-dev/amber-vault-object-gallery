from pathlib import Path
from html import escape
from urllib.parse import urlparse
import argparse,json,shutil
ROOT=Path(__file__).resolve().parents[1];D=json.loads((ROOT/'src/content.json').read_text());BASE=D['base'];P=urlparse(BASE).path;OBJECTS=D['objects'];LAYERS=D['layers'];E=lambda v:escape(str(v),quote=True)
def url(r=''):return P+r
def img(name,alt):return f'<img src="{url("assets/"+name+".svg")}" width="1200" height="900" alt="{E(alt)}">'
def page(r,title,desc,body,section='',missing=False):
 links=''.join(f'<a href="{url(path)}"'+(' aria-current="page"' if section==key else '')+f'>{label}</a>' for key,path,label in [('home','','Gallery'),('objects','objects/','Collection'),('viewer','viewer/','Layer reader'),('about','about/','About')]);canon='<meta name="robots" content="noindex">' if missing else f'<link rel="canonical" href="{BASE+r}"><meta property="og:url" content="{BASE+r}">'
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)} — Amber Vault</title><meta name="description" content="{E(desc)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta name="theme-color" content="#201915"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'none'; form-action 'none'; object-src 'none'; base-uri 'none'">{canon}<link rel="stylesheet" href="{url("assets/style.css")}"><link rel="icon" href="{url("assets/favicon.svg")}"><script type="module" src="{url("assets/app.mjs")}"></script></head><body><a class="skip" href="#main">Skip to content</a><header><a class="brand" href="{url()}">Amber Vault<small>IMAGINED OBJECT STUDIES / GALLERY I</small></a><button class="menu" data-menu hidden aria-expanded="false" aria-controls="navigation">Menu</button><nav class="nav" data-nav id="navigation" aria-label="Primary">{links}</nav></header><main id="main" class="shell">{body}</main><footer><span>Fictional object gallery — original conceptual artwork, no actual provenance or products.</span><a href="{url("privacy/")}">Privacy &amp; provenance</a></footer></body></html>'''
def mast(label,title,text):return f'<section class="mast"><span class="label">{E(label)}</span><h1>{E(title)}</h1><p>{E(text)}</p></section>'
def cards():return '<div class="collection">'+''.join(f'<a class="object-card" href="{url("objects/"+p["id"]+"/")}">{img(p["id"],"Original conceptual artwork "+p["title"])}<span class="label">{E(p["number"])} / {E(p["medium"])}</span><h2>{E(p["title"])}</h2><p>{E(p["summary"])}</p></a>' for p in OBJECTS)+'</div>'
def defs(prefix):
 return f'''<defs>
 <linearGradient id="{prefix}-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3d7a1"/><stop offset=".34" stop-color="#ba8245"/><stop offset=".68" stop-color="#613d25"/><stop offset="1" stop-color="#deaa6c"/></linearGradient>
 <linearGradient id="{prefix}-ivory" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff4d9"/><stop offset=".45" stop-color="#d9b988"/><stop offset="1" stop-color="#82654c"/></linearGradient>
 <linearGradient id="{prefix}-copper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8ae76"/><stop offset=".42" stop-color="#aa6040"/><stop offset="1" stop-color="#46251e"/></linearGradient>
 <radialGradient id="{prefix}-bg"><stop offset="0" stop-color="#61442d"/><stop offset="1" stop-color="#170f0d"/></radialGradient>
 <radialGradient id="{prefix}-shade"><stop offset="0" stop-color="#080605" stop-opacity=".85"/><stop offset="1" stop-color="#080605" stop-opacity="0"/></radialGradient>
 </defs>'''
def shapes(name,prefix):
 gold='url(#'+prefix+'-gold)';ivory='url(#'+prefix+'-ivory)';copper='url(#'+prefix+'-copper)';shadow='url(#'+prefix+'-shade)'
 if name=='halo':return {
 'silhouette':f'<circle cx="400" cy="355" r="212" fill="{gold}" stroke="#e4b879" stroke-width="4"/><circle cx="400" cy="355" r="153" fill="#3a2820" stroke="#9b6a3e" stroke-width="7"/><path d="M235 240Q390 94 555 226" stroke="#f6dba6" stroke-width="7" fill="none" opacity=".7"/>',
 'field':f'<circle cx="400" cy="355" r="132" fill="{copper}"/><circle cx="400" cy="355" r="90" fill="#2b211b"/><path d="M310 300Q400 242 490 300" fill="none" stroke="#e1a06a" stroke-width="4"/>',
 'mark':f'<circle cx="400" cy="355" r="37" fill="{ivory}" stroke="#b58a55" stroke-width="3"/><path d="M382 355H418M400 337V373" stroke="#5b3d27" stroke-width="3"/>',
 'shadow':f'<ellipse cx="400" cy="595" rx="264" ry="76" fill="{shadow}"/><path d="M240 558H560" stroke="#7b5334" stroke-width="5" opacity=".6"/>'}
 if name=='vessel':return {
 'silhouette':f'<path d="M280 210Q400 150 520 210L500 320Q545 438 490 525Q400 570 310 525Q255 438 300 320Z" fill="{ivory}" stroke="#e3c79b" stroke-width="4"/><ellipse cx="400" cy="210" rx="120" ry="42" fill="#5b4230" stroke="#f0d5a6" stroke-width="7"/>',
 'field':f'<path d="M300 320Q400 275 500 320Q545 438 490 525Q400 570 310 525Q255 438 300 320Z" fill="{gold}" opacity=".86"/><path d="M321 340Q290 435 340 510" stroke="#f0d5a6" stroke-width="10" fill="none" opacity=".6"/>',
 'mark':f'<ellipse cx="400" cy="410" rx="83" ry="36" fill="{copper}"/><ellipse cx="400" cy="410" rx="54" ry="17" fill="#433027"/>',
 'shadow':f'<ellipse cx="400" cy="598" rx="230" ry="70" fill="{shadow}"/><path d="M300 558H500" stroke="#5e412a" stroke-width="6"/>'}
 return {
 'silhouette':f'<path d="M175 285L395 145L625 270L570 535L340 580L195 440Z" fill="{copper}" stroke="#dca671" stroke-width="4"/><path d="M175 285L395 145L340 580L195 440Z" fill="#76422d"/>',
 'field':f'<path d="M395 145L625 270L570 535L340 580Z" fill="{gold}"/><path d="M395 145L340 580" stroke="#f2d2a0" stroke-width="7" opacity=".8"/><path d="M625 270L460 350L570 535" stroke="#795331" stroke-width="5" fill="none"/>',
 'mark':f'<path d="M408 304L512 345L474 430L365 392Z" fill="{ivory}" stroke="#c8935c" stroke-width="4"/>',
 'shadow':f'<ellipse cx="400" cy="620" rx="265" ry="72" fill="{shadow}"/><path d="M240 580L570 580" stroke="#775033" stroke-width="5" opacity=".6"/>'}
def group(name,prefix,interactive=False):
 s=shapes(name,prefix);order=['shadow','silhouette','field','mark']
 if interactive:return f'<g class="object-group" data-object-group="{name}" data-active="{str(name=="halo").lower()}">'+''.join(f'<g class="visual-layer" data-layer="{id}" data-visible="true" data-selected="{str(id=="silhouette").lower()}" transform="translate(0 0)">{s[id]}</g>' for id in order)+'</g>'
 return ''.join(s[id] for id in order)
def art(a):
 a.mkdir(exist_ok=True)
 for obj in OBJECTS:
  id=obj['id'];prefix='plate-'+id
  (a/(id+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900">{defs(prefix)}<rect width="1200" height="900" fill="url(#{prefix}-bg)"/><g transform="translate(200 50)">{group(id,prefix)}</g><path d="M50 50h70m-70 0v70m1100 730h-70m70 0v-70" stroke="#9a714b" fill="none" stroke-width="3"/></svg>\n')
 prefix='cover'
 (a/'cover.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900">{defs(prefix)}<rect width="1200" height="900" fill="url(#{prefix}-bg)"/><g transform="translate(-55 175) scale(.76)">{group("halo",prefix)}</g><g transform="translate(400 50) scale(.8)">{group("vessel",prefix)}</g><g transform="translate(705 335) scale(.58)">{group("fold",prefix)}</g><path d="M110 765H1090" stroke="#9a714b" stroke-width="3"/></svg>\n')
 (a/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#201915"/><circle cx="32" cy="32" r="22" fill="#d9a35d"/><circle cx="32" cy="32" r="14" fill="#201915"/></svg>\n')
def build(out):
 out.mkdir(exist_ok=True,parents=True);a=out/'assets';art(a)
 for name in ['app.mjs','model.mjs','style.css']:shutil.copyfile(ROOT/'src'/name,a/name)
 (a/'data.mjs').write_text('export const objects='+json.dumps(OBJECTS,separators=(',',':'))+';\nexport const layers='+json.dumps(LAYERS,separators=(',',':'))+';\n')
 routes={}
 def put(r,title,desc,body,section='',missing=False):routes[r]=page(r,title,desc,body,section,missing)
 put('','An intimate collection','Fictional boutique artwork gallery and actual local visual layer reader.',f'<section class="hero"><div><span class="label">Fictional cabinet / Collection I</span><h1>Objects in<br>quiet light.</h1><p>Three imagined works of form, shadow and warm colour. Read their independently drawn visual layers through a local interpretive gallery.</p><a class="action" href="{url("viewer/")}">Open layer reader →</a></div><figure>{img("cover","Original conceptual collection of three layered warm-toned geometric artworks")}<figcaption>Collection I / Original imagined object studies</figcaption></figure></section><section class="strip"><h2>The cabinet</h2><span class="label">Three original works</span></section>{cards()}','home')
 put('objects/','Collection','Three independently drawn fictional object artworks.',mast('Collection I / Object studies','The cabinet.','Three original imagined artworks. No authentic artifacts, museum collection, ownership, real provenance or physical products are represented.')+cards(),'objects')
 for p in OBJECTS:
  put('objects/'+p['id']+'/',p['title'],p['summary'],mast(p['number']+' / '+p['medium'],p['title']+'.',p['summary'])+f'<div class="detail">{img(p["id"],"Original conceptual artwork "+p["title"])}<article class="prose"><h2>Reading the form</h2><p>{E(p["note"])}</p><a class="action" href="{url("viewer/?object="+p["id"])}">Read these layers →</a></article></div>','objects')
 options=''.join(f'<option value="{p["id"]}">{E(p["title"])}</option>' for p in OBJECTS);layeropts=''.join(f'<option value="{p["id"]}">{E(p["name"])}</option>' for p in LAYERS);checks=''.join(f'<label for="toggle-{p["id"]}">{E(p["name"])}<input type="checkbox" id="toggle-{p["id"]}" data-layer-toggle="{p["id"]}" checked></label>' for p in LAYERS)
 controls=f'<h2>Reading controls</h2><div><label for="object">Original work</label><select id="object">{options}</select></div><div><label for="separation">Visual separation <output data-separation-value for="separation">0%</output></label><input id="separation" type="range" min="0" max="100" value="0"></div><fieldset><legend>Visible visual layers</legend>{checks}</fieldset><div><label for="selected">Read a layer</label><select id="selected">{layeropts}</select></div><button type="button" data-isolate>Isolate selected layer</button><button type="button" data-show>Show all layers</button><button type="button" data-reset>Reset reading</button>'
 svg=f'<svg viewBox="0 0 800 850" role="img" aria-label="Original layered conceptual artwork"><rect width="800" height="850" fill="#21150f"/>{defs("viewer")}<rect width="800" height="850" fill="url(#viewer-bg)"/>'+''.join(group(p['id'],'viewer',True) for p in OBJECTS)+'</svg>'
 put('viewer/','Layer reader','Local visual-layer reader and independent conceptual artwork.',mast('Gallery reader / Local only','Look beneath the form.','Choose an original work, adjust the visual separation, hide or isolate layers and read their individual interpretive roles. These are graphic layers, not physical components or assembly instructions.')+f'<noscript><p>JavaScript is needed for the reader. Original object artwork remains available in the collection.</p></noscript><section class="viewer" data-viewer hidden><div class="controls">{controls}</div><div class="object-view"><header><span>ORIGINAL VISUAL OBJECT</span><span>INTERPRETIVE LAYERS</span></header><div class="object-stage">{svg}</div><div class="details"><p data-summary class="state"></p><h2 data-detail-title></h2><p data-detail-note></p><p data-detail-state class="state"></p><p data-status class="status" role="status" aria-live="polite"></p></div></div></section>','viewer')
 put('about/','About','Original fictional boutique craft artwork gallery.',mast('About / Fictional gallery','A place for looking.','Amber Vault is an imaginary fine-art cabinet, created as an independently authored static website template.')+'<article class="prose"><h2>Read the form</h2><p>The three conceptual artworks use original geometric shapes and warm gradient fields rather than photographs or actual artifacts.</p><h2>Read the visual layers</h2><p>The reader separates independently authored graphic layers to help compare what they contribute to the composition. No physical assembly, conservation procedure, production technique, real provenance or collection service is represented.</p></article>','about')
 put('privacy/','Privacy','Local visual state and independently authored artwork.',mast('Privacy / Local only','Nothing is collected.','No accounts, storage, uploads/downloads, forms, analytics, sales, bookings or external services.')+'<article class="prose"><h2>Local reading</h2><p>Object, layer visibility and separation exist only in the current tab. An existing valid object parameter can initialize the reader. Values are neither stored nor transmitted.</p><h2>Original artwork</h2><p>Five original geometric vector assets include the three object plates, cover and favicon. The interactive SVG uses the same original conceptual geometry. No authentic artifact, copyrighted artwork or actual physical specification is included.</p></article>')
 put('404.html','Missing artwork','The requested fictional item is missing.',mast('404 / Missing object','An empty cabinet.','This route is not part of the fictional gallery.')+f'<p><a class="action" href="{url()}">Return to gallery</a></p>',missing=True)
 for r,html in routes.items():
  f=out/(r if r.endswith('.html') else r+'index.html');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(html+'\n')
 (out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+BASE+r+'</loc></url>' for r in routes if r!='404.html')+'</urlset>\n');(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n');(out/'.nojekyll').write_text('')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'site');build(p.parse_args().output)
