#!/usr/bin/env python3
"""Makes the morning email from today's edition: python3 tools/morning.py OUT.html [YYYY-MM-DD]
Prints the subject line. Words come straight from the checked edition and bills; nothing is rewritten here."""
import json,os,sys,html,datetime
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','');U='https://thepeopleswatchman.com/'
e=lambda s:html.escape(str(s),quote=True)
def J(p):
    with open(R+p,encoding='utf-8') as f:return json.load(f)
PL={'local':'Dallas–Fort Worth','texas':'Texas','us':'U.S.','world':'World'}
def pick(S):
    lead=next((s for s in S if s.get('lead')),S[0]);out=[lead]
    for p in('local','texas','us','world'):
        n=next((s for s in S if s['place']==p and s not in out),None)
        if n:out.append(n)
    return out
def make(date):
    d=J(f'editions/{date}.json');S=pick(d['stories']);B=J('bills/index.json');B=B if isinstance(B,list) else B['bills']
    B=[b for b in B if b.get('yes') and b.get('no') and 'other bill' not in b['short'] and os.path.exists(R+f"bill/{b['id']}/index.html")]
    D=datetime.date.fromisoformat(date);b=B[D.toordinal()%len(B)]
    day=f'{D:%A}, {D:%B} {D.day}, {D.year}';F='font-family:Arial,Helvetica,sans-serif;'
    a=lambda u,t,s='':f'<a href="{U}{u}" style="color:#0c1d2e;text-decoration:underline;{s}">{t}</a>'
    btn=lambda u,t:f'<a href="{U}{u}" style="display:inline-block;background:#ffd84a;color:#0c1d2e;{F}font-size:17px;font-weight:bold;text-decoration:none;padding:12px 20px;border-radius:6px">{t}</a>'
    p=lambda t,s='':f'<p style="margin:0 0 12px;{F}font-size:17px;line-height:1.5;color:#1d2429;{s}">{t}</p>'
    h=lambda t,z:f'<h2 style="margin:0 0 8px;font-family:Georgia,serif;font-size:{z}px;line-height:1.25;color:#0c1d2e">{t}</h2>'
    tag=lambda t:f'<p style="margin:0 0 6px;{F}font-size:15px;font-weight:bold;color:#7a4108">{e(t)}</p>'
    row=lambda c,x='':f'<tr><td style="padding:22px 24px;border-bottom:1px solid #d9dde0;{x}">{c}</td></tr>'
    L=S[0];ph=L.get('photo');img=''
    if ph:img=f'<img src="{U}{e(ph["file"])}" alt="{e(ph["alt"])}" width="552" style="display:block;width:100%;max-width:552px;height:auto;border-radius:6px;margin:0 0 6px"><p style="margin:0 0 14px;{F}font-size:14px;color:#59636b">{e(ph["credit"])}</p>'
    body=row(tag(PL[L['place']])+h(a(f"story/{L['id']}/",e(L['headline'])),26)+img+p(e(L['summary']))+''.join(p('&bull;&nbsp; '+e(f),'margin-bottom:8px') for f in L['facts'][:3])+'<div style="padding-top:8px">'+btn(f"story/{L['id']}/",'Read the full story')+'</div>')
    for s in S[1:]:body+=row(tag(PL[s['place']])+h(a(f"story/{s['id']}/",e(s['headline'])),20)+p(e(s['summary']),'margin-bottom:0'))
    num=f" ({e(b['num'])})" if b.get('num') else ''
    body+=row(tag('One bill in plain words')+h(a(f"bill/{b['id']}/",e(b['title'])),22)+p(e(b['short']))+p(f'<b>Why some want it:</b> {e(b["yes"])}')+p(f'<b>Why some don’t:</b> {e(b["no"])}')+p(f'<b>Where it stands{num}:</b> {e(b["status"])}')+'<div style="padding-top:4px">'+btn(f"bill/{b['id']}/",'See the bill')+'</div>','background:#f3f5f6')
    foot=lambda t:f'<p style="margin:0 0 10px;{F}font-size:14px;line-height:1.5;color:#59636b">{t}</p>'
    body+=f'<tr><td style="padding:22px 24px">{p(a("",  "See all of today’s news","font-weight:bold"))}<p lang="es" style="margin:0 0 18px;{F}font-size:17px;color:#1d2429">{a("?lang=es","Leer las noticias en español")}</p>'
    body+=p('<b>Know a neighbor who would like this?</b> Forward it to them. Did someone send this to you? '+a('','Sign up free')+' at thepeopleswatchman.com.')
    body+=foot(f'These stories were checked for our {e(d["updated"])} edition. News can change during the day. Claude, an AI, writes them from published reports, and a separate AI check compares them with those reports. See a mistake? Email <a href="mailto:corrections@thepeopleswatchman.com" style="color:#0c1d2e">corrections@thepeopleswatchman.com</a>.')
    body+=foot('You got this because you signed up at thepeopleswatchman.com.<br>The People’s Watchman, PO Box 1423, Hurst, Texas 76053')+foot('<a href="{$unsubscribe}" style="color:#0c1d2e">Unsubscribe</a>')+'</td></tr>'
    t=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The People’s Watchman</title></head>
<body style="margin:0;padding:0;background:#e6eaec"><div style="display:none;max-height:0;overflow:hidden">{e(L["summary"])}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#e6eaec"><tr><td align="center" style="padding:16px 8px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#ffffff">
<tr><td style="background:#0c1d2e;padding:20px 24px;border-bottom:4px solid #ffd84a"><a href="{U}" style="font-family:Georgia,serif;font-size:26px;font-weight:bold;color:#ffffff;text-decoration:none">The People’s Watchman</a><p style="margin:6px 0 0;{F}font-size:16px;color:#dfe6ea">{day}</p></td></tr>
{body}</table></td></tr></table></body></html>'''
    return L['headline'],t
if __name__=='__main__':
    date=sys.argv[2] if len(sys.argv)>2 else J('editions/index.json') and sorted(f[:-5] for f in os.listdir(R+'editions') if f[:2]=='20')[-1]
    s,t=make(date);open(sys.argv[1],'w',encoding='utf-8').write(t);print(date);print(s)
