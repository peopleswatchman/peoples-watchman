#!/usr/bin/env python3
"""Makes one plain page for each story, bill, investigation and health topic, in English and Spanish, so search
engines can find them, plus lists of every page, sitemap.xml and robots.txt.
tools/es.py build runs this by itself. Never edit the pages by hand."""
import json,os,re,sys,html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import es as X
R=X.R;U='https://thepeopleswatchman.com/'
e=lambda s:html.escape(str(s),quote=True)
def J(p):
    with open(R+p,encoding='utf-8') as f:return json.load(f)
D={}
for l in open(R+'es/es.js',encoding='utf-8').read().split('const T=`')[1].split('`,D=')[0].split('\n'):
    a,_,b=l.partition('|');D[a]=b
MO='January February March April May June July August September October November December'.split()
ME='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
W={'all':('All stories, bills and investigations','Todas las noticias, proyectos e investigaciones'),'home':('Read today’s news','Leer las noticias de hoy'),'none':('',''),
'stories':('Stories','Noticias'),'bills':('Bills and laws','Proyectos y leyes'),'cases':('Investigations','Investigaciones'),'health':('Health and fitness','Salud y ejercicio'),'by':('Filed by','Presentado por'),'eff':('Takes effect','Entra en vigor'),
'status':('Where it stands','En qué va'),'does':('What it does','Qué hace'),'photo':('Photo','Foto'),'upd':('Last checked','Última revisión'),
'note':('Claude, an AI, wrote this from the reports listed here, and a separate AI check compared it with them. Open the sources before acting on anything important. See a mistake? Email','Claude, una inteligencia artificial (IA), escribió esto a partir de los reportes que aparecen aquí y lo tradujo del inglés. Otra revisión de IA comparó las versiones. Abra las fuentes antes de actuar en algo importante. ¿Ve un error? Escriba a'),
'tag':('News in everyday words. Facts checked. Both sides shown.','Noticias en palabras de todos los días. Datos revisados. Los dos lados.')}
PL={'local':('Dallas–Fort Worth','Dallas–Fort Worth'),'texas':('Texas','Texas'),'us':('U.S.','Estados Unidos'),'world':('World','Mundo')}
P={'s':('story/','es/noticia/'),'b':('bill/','es/proyecto/'),'i':('investigation/','es/investigacion/'),'h':('health/','es/salud/')}
def day(d,g):
    y,m,x=map(int,d.split('-'));return f'{x} de {ME[m-1]} de {y}' if g else f'{MO[m-1]} {x}, {y}'
def words(s,g):
    if not g:return s
    m=re.match(r'(\w+) (\d+), (\d{4})$',s);return f'{m[2]} de {ME[MO.index(m[1])]} de {m[3]}' if m and m[1] in MO else s
def build():
    changed=0;smap=[];lists={0:{'s':[],'b':[],'i':[],'h':[]},1:{'s':[],'b':[],'i':[],'h':[]}}
    def put(p,t):
        nonlocal changed
        f=R+p;os.makedirs(os.path.dirname(f) or '.',exist_ok=True)
        if os.path.exists(f) and open(f,encoding='utf-8').read()==t:return
        open(f,'w',encoding='utf-8').write(t);changed+=1
    def tr(s,g):return D.get(s,s) if g else s
    def shell(g,path,other,title,desc,body,img='share.jpg',ld=None,typ='article'):
        alt=f'<link rel="alternate" hreflang="en" href="{U}{path if not g else other}"><link rel="alternate" hreflang="es" href="{U}{other if not g else path}"><link rel="alternate" hreflang="x-default" href="{U}{path if not g else other}">' if other else ''
        sw=f'<a class="btn" lang="{"en" if g else "es"}" href="/{other}">{"English" if g else "Español"}</a>' if other else ''
        q='?lang=es' if g else '?lang=en'
        l=f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace("<","&lt;" if 0 else chr(92)+"u003c")}</script>' if ld else ''
        return f'''<!DOCTYPE html>
<html lang="{'es' if g else 'en'}"><head><meta charset="utf-8"><title>{e(title)} | The People’s Watchman</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{U}{path}">{alt}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{U}{path}"><meta property="og:type" content="{typ}"><meta property="og:site_name" content="The People’s Watchman"><meta property="og:image" content="{U}{img}"><meta property="og:locale" content="{'es_US' if g else 'en_US'}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><meta name="theme-color" content="#0c1d2e">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;600&family=Zilla+Slab:wght@700&display=swap"><link rel="stylesheet" href="/page.css">{l}</head><body>
<div class="top"><div class="w"><a href="/{q}"><b>The People’s Watchman</b></a>{sw}</div></div>
<main class="w">{body}
<p style="margin-top:38px"><a class="btn" href="/{q}">{W['home'][g]}</a></p><p><a href="/{'es/todo/' if g else 'all/'}">{W['all'][g]}</a></p></main>
<footer><div class="w"><p>{W['note'][g]} <a href="mailto:corrections@thepeopleswatchman.com">corrections@thepeopleswatchman.com</a>.</p><p style="margin:0">{W['tag'][g]}</p></div></footer></body></html>
'''
    H=lambda s,g:f'<h2>{e(tr(s,g))}</h2>'
    ul=lambda a:'<ul>'+''.join(f'<li>{e(x)}</li>' for x in a)+'</ul>' if a else ''
    def claims(a,h,g):return (H(h,g) if a else '')+''.join(f'<div class="c"><h3>{e(c["claim"])}</h3><span class="v">{e(tr(c["verdict"],g))}</span><p>{e(c["why"])}</p></div>' for c in a or [])
    def src(a,g):return H('Sources',g)+'<ul class="ls">'+''.join(f'<li><a href="{e(s["url"])}" rel="noopener">{e(s["name"])}</a></li>' for s in a)+'</ul>' if a else ''
    def photo(s):
        p=s.get('photo');return f'<img src="/{e(p["file"])}" alt="{e(p["alt"])}"><p class="mut" style="margin-top:6px">{e(p["credit"])}</p>' if p else ''
    def sides(s,g):
        o=''
        for k,h,c in(('left','Left-leaning coverage','l'),('right','Right-leaning coverage','r')):
            if s.get(k):o+=f'<div class="sd {c}"><h3>{e(tr(h,g))}</h3><p>{e(s[k])}</p></div>'
        o=(H('How each side told it',g)+o) if o else ''
        return o+(f'<div class="sd m"{"" if o else " style=margin-top:34px"}><h3>{e(tr("What the evidence supports",g))}</h3><p>{e(s["bottom"])}</p></div>' if s.get('bottom') else '')
    def emit(k,i,items,date,news=None):
        """items: {0: english, 1: spanish or None}; each is (title,desc,body,img)"""
        for g in(0,1):
            if not items[g]:continue
            t,d,b,im=items[g];path=P[k][g]+i+'/';oth=P[k][1-g]+i+'/' if items[1-g] else ''
            iso=news or date
            ld={"@context":"https://schema.org","@type":"NewsArticle" if k=='s' else "Article","headline":t[:110],"description":d,"inLanguage":"es" if g else "en","dateModified":iso,"mainEntityOfPage":U+path,"image":[U+im],"author":{"@type":"Organization","name":"The People’s Watchman","url":U},"publisher":{"@type":"Organization","name":"The People’s Watchman","url":U}}
            if k=='s':ld["datePublished"]=iso
            put(path+'index.html',shell(g,path,oth,t,d,b,im,ld))
            lists[g][k].append((path,t,date));smap.append((path,date,oth,g,t if k=='s' else ''))
    def spanish(path,en,key):
        """Spanish entries that still match their English, by position"""
        if not os.path.exists(R+'es/'+path):return {}
        m={x.get('h'):x for x in J('es/'+path)[key]};return {i:m[X.fp(x)] for i,x in enumerate(en) if X.fp(x) in m}
    rss={0:[],1:[]}
    seen=set();days=sorted(J('editions/index.json'),reverse=True)
    for d in days:
        ed=J(f'editions/{d}.json');S=spanish(f'editions/{d}.json',ed['stories'],'stories')
        m=re.match(r'(\d+):(\d+) ([ap])',ed.get('updated',''))
        from zoneinfo import ZoneInfo;import datetime as dt
        h=(int(m[1])%12+(12 if m[3]=='p' else 0),int(m[2])) if m else (6,0)
        iso=dt.datetime(*map(int,d.split('-')),*h,tzinfo=ZoneInfo('America/Chicago')).isoformat()
        for n,s in enumerate(ed['stories']):
            if s['id'] in seen:continue
            seen.add(s['id']);it={}
            for g,z in((0,s),(1,S.get(n))):
                if not z:it[g]=None;continue
                b=f'<p class="eb">{e(PL[z["place"]][g])} · {e(tr(z["topic"],g))}</p><h1>{e(z["headline"])}</h1><p class="sum">{e(z["summary"])}</p><p class="mut">{day(d,g)}</p>{photo(z)}'
                b+=(H('What is confirmed',g)+ul(z['facts']) if z.get('facts') else '')+(f'<p style="margin-top:20px"><b>{e(tr("Please note:",g))}</b> {e(z["note"])}</p>' if z.get('note') else '')
                b+=claims(z.get('claims'),'Claims we checked',g)+sides(z,g)
                b+=''.join(f'<p style="margin-top:18px"><a href="{e(x.get("u") or x.get("url"))}">{e(x.get("t") or x.get("name"))}</a></p>' for x in z.get('links') or [] if isinstance(x,dict))
                it[g]=(z['headline'],z['summary'],b+src(z.get('sources'),g),z['photo']['file'] if z.get('photo') else 'share.jpg')
            emit('s',s['id'],it,d,iso)
            for g,z in((0,s),(1,S.get(n))):
                if z and len(rss[g])<30:rss[g].append((P['s'][g]+s['id']+'/',z,iso,g))
    bi=J('bills/index.json');S=spanish('bills/index.json',bi['bills'],'bills');today=days[0]
    def iso(t):
        m=re.match(r'(\w+) (\d+), (\d{4})',t or '');return f'{m[3]}-{MO.index(m[1])+1:02}-{int(m[2]):02}' if m and m[1] in MO else today
    for n,s in enumerate(bi['bills']):
        it={}
        for g,z in((0,s),(1,S.get(n))):
            if not z:it[g]=None;continue
            y=z.get('easy') or {'what':z['short'],'points':z['does'][:3],'yes':z['yes'],'no':z['no'],'vote':z['vote']}
            num=tr(z['num'],g)
            b=f'<p class="eb">{e(tr(z["scope"],g))} · {e(tr(z["topic"],g))} · {e(num)}</p><h1>{e(z["title"])}</h1><p class="sum">{e(y["what"])}</p><p class="mut">{W["upd"][g]}: {e(words(bi["updated"],g))}</p>'
            b+=H('What to know',g)+ul(y['points'])
            b+=f'<div class="sd m" style="margin-top:30px"><h3>{e(tr("Why some people want it",g))}</h3><p>{e(y["yes"])}</p></div><div class="sd m"><h3>{e(tr("Why some people don’t",g))}</h3><p>{e(y["no"])}</p></div>'
            b+=H('Is it the law yet?',g)+f'<p>{e(z["status"])}</p>'+(f'<p>{W["by"][g]}: {e(z["by"])}</p>' if z.get('by') else '')+(f'<p>{W["eff"][g]}: {e(z["eff"])}</p>' if z.get('eff') else '')
            b+=H('Do I get to vote on it?',g)+f'<p>{e(y["vote"])}</p>'+claims(z.get('claims'),'Heard this?',g)
            b+=H('The full rundown',g)+ul(z['does'])+(H('What it does not do',g)+ul(z['nott']) if z.get('nott') else '')
            for k,h in(('who','Who it affects'),('now','How it works now')):b+=H(h,g)+f'<p>{e(z[k])}</p>' if z.get(k) else ''
            b+=f'<p>{e(z["note"])}</p>' if z.get('note') else ''
            b+=''.join(f'<p style="margin-top:14px"><a href="{e(x["u"])}">{e(x["t"])}</a></p>' for x in z.get('track') or [])
            t=z['title'] if num.lower() in z['title'].lower() or not re.search(r'\d',num) else f'{num}: {z["title"]}'
            it[g]=(t,y['what'],b+src(z.get('sources'),g),'share.jpg')
        emit('b',s['id'],it,iso(bi['updated']))
    iv=J('investigations/index.json');S=spanish('investigations/index.json',iv['cases'],'cases')
    for n,s in enumerate(iv['cases']):
        it={}
        for g,z in((0,s),(1,S.get(n))):
            if not z:it[g]=None;continue
            b=f'<p class="eb">{e(tr(z["sector"],g))} · {e(tr(z["status"],g))}</p><h1>{e(z["headline"])}</h1><p class="sum">{e(z["summary"])}</p><p class="mut">{W["upd"][g]}: {e(words(iv["updated"],g))}</p>{photo(z)}'
            b+=''.join(f'<div class="c"><h3>{e(x["n"])}</h3><p>{e(x["t"])}</p></div>' for x in z.get('money') or [])
            b+=H('How it began and how it ended',g)+'<ul class="ls">'+''.join(f'<li><b>{e(x["when"])}</b><br>{e(x["what"])}</li>' for x in z.get('timeline') or [])+'</ul>'
            b+=H('What is confirmed',g)+ul(z['facts'])+claims(z.get('claims'),'Claims we checked',g)+sides(z,g)
            b+=(H('See for yourself',g)+''.join(f'<p><a href="{e(x["u"])}">{e(x["t"])}</a></p>' for x in z['watch'])) if z.get('watch') else ''
            it[g]=(z['headline'],z['summary'],b+src(z.get('sources'),g),z['photo']['file'] if z.get('photo') else 'share.jpg')
        emit('i',s['id'],it,iso(iv['updated']))
    he=J('health/index.json');S=spanish('health/index.json',he['items'],'items')
    for n,s in enumerate(he['items']):
        it={}
        for g,z in((0,s),(1,S.get(n))):
            if not z:it[g]=None;continue
            b=f'<p class="eb">{e(tr(z["topic"],g))}</p><h1>{e(z["title"])}</h1><p class="sum">{e(z["short"])}</p><p><b>{e(tr("How good is the evidence?",g))}</b> {e(z["proof"])}</p><p class="mut">{W["upd"][g]}: {e(words(he["updated"],g))}</p>'
            if z.get('chart'):
                t=z['chart'];cell='padding:10px 8px 10px 0;border-bottom:1px solid var(--line);text-align:left;vertical-align:top'
                b+=f'<h2>{e(t["title"])}</h2><div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;font-size:15px;line-height:1.35"><tr>'+''.join(f'<th scope="col" style="{cell}">{e(h)}</th>' for h in t['head'])+'</tr>'+''.join('<tr>'+f'<th scope="row" style="{cell}">{e(r[0])}</th>'+''.join(f'<td style="{cell}">{e(c)}</td>' for c in r[1:])+'</tr>' for r in t['rows'])+f'</table></div><p class="mut" style="margin-top:10px">{e(t["note"])}</p>'
            if z.get('compare'):b+=H(z.get('ct') or 'Side by side, for building muscle',g)+f'<p class="mut">{e(tr("The order and labels are ours, based on the studies listed below.",g))}</p>'+''.join(f'<div class="c"><h3>{e(c["what"])}</h3><span class="v">{e(c["grade"])}</span><p>{e(c["text"])}</p></div>' for c in z['compare'])
            b+=H('What studies found',g)+ul(z['helps'])+H('Risks and side effects',g)+ul(z['risks'])+f'<div class="sd m" style="margin-top:30px"><h3>{e(tr("Be careful",g))}</h3><p>{e(z["care"])}</p></div>'
            b+=claims(z['claims'],'Heard this?',g)+(H('In court',g)+ul(z['courts']) if z.get('courts') else '')+H('What we still do not know',g)+f'<p>{e(z["unknown"])}</p>'
            b+=f'<p style="margin-top:24px"><b>{e(tr("This page is information, not medical advice. Talk to your doctor or pharmacist before you start or stop anything. In an emergency, call 911.",g))}</b></p>'
            it[g]=(z['title'],z['short'],b+src(z.get('sources'),g),'share.jpg')
        emit('h',s['id'].removeprefix('health-'),it,iso(he['updated']))
    for g in(0,1):
        b=f'<h1>{W["all"][g]}</h1>'
        for k,h in(('s','stories'),('b','bills'),('i','cases'),('h','health')):
            b+=f'<h2>{W[h][g]}</h2><ul class="ls">'+''.join(f'<li><a href="/{p}">{e(t)}</a>'+(f'<br><span class="mut">{day(d,g)}</span>' if k=='s' else '')+'</li>' for p,t,d in lists[g][k])+'</ul>'
        path,oth=('es/todo/','all/') if g else ('all/','es/todo/');put(path+'index.html',shell(g,path,oth,W['all'][g],W['tag'][g],b,typ='website'));smap.append((path,today,oth,g,''))
    recent=set(days[:2]);x='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    x+=f'<url><loc>{U}</loc><lastmod>{today}</lastmod></url>\n'
    for p,d,o,g,t in smap:
        a=''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{U}{q}"/>' for l,q in((('es','en')[1-g],p),(('en','es')[1-g],o))) if o else ''
        x+=f'<url><loc>{U}{p}</loc><lastmod>{d}</lastmod>{a}</url>\n'
    put('sitemap.xml',x+''.join(f'<url><loc>{U}{d}/</loc></url>\n' for d in('students','about') if os.path.exists(R+d+'/index.html'))+'</urlset>\n');put('robots.txt',f'User-agent: *\nAllow: /\n\nSitemap: {U}sitemap.xml\n')
    from email.utils import format_datetime
    for g in(0,1):
        o=''
        for path,z,iso_,_ in rss[g]:
            ph=z.get('photo');c=(f'<img src="{U}{e(ph["file"])}" alt="{e(ph["alt"])}"><p>{e(ph["credit"])}</p>' if ph else '')+f'<p>{e(z["summary"])}</p>'+ul(z.get('facts'))+(f'<p><b>{e(tr("Please note:",g))}</b> {e(z["note"])}</p>' if z.get('note') else '')+claims(z.get('claims'),'Claims we checked',g)+sides(z,g)+src(z.get('sources'),g)+f'<p>{W["note"][g]} corrections@thepeopleswatchman.com.</p>'
            c=re.sub(r' (class|style)=("[^"]*"|[^ >]+)','',c).replace(']]>',']]&gt;')
            f=R+ph['file'] if ph else '';en=f'<enclosure url="{U}{e(ph["file"])}" length="{os.path.getsize(f)}" type="image/jpeg"/><media:content url="{U}{e(ph["file"])}" medium="image" type="image/jpeg"/>' if ph and os.path.exists(f) else ''
            o+=f'<item><title>{e(z["headline"])}</title><link>{U}{path}</link><guid isPermaLink="true">{U}{path}</guid><pubDate>{format_datetime(dt.datetime.fromisoformat(iso_))}</pubDate><dc:creator>The People’s Watchman</dc:creator><category>{e(PL[z["place"]][g])}</category><category>{e(tr(z["topic"],g))}</category><description>{e(z["summary"])}</description>{en}<content:encoded><![CDATA[{c}]]></content:encoded></item>\n'
        path=('feed.xml','es/feed.xml')[g];home=U+('?lang=es' if g else '')
        put(path,f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:media="http://search.yahoo.com/mrss/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>The People’s Watchman</title><link>{home}</link><atom:link href="{U}{path}" rel="self" type="application/rss+xml"/><description>{W["tag"][g]}</description><language>{"es" if g else "en-us"}</language><image><url>{U}share.jpg</url><title>The People’s Watchman</title><link>{home}</link></image>\n{o}</channel></rss>\n')
    print('pages:',len(smap),'| files changed:',changed)
if __name__=='__main__':build()
