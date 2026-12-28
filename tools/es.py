#!/usr/bin/env python3
"""Spanish copy of the site's data.
  python3 tools/es.py todo  OUT.json   lists English text with no Spanish yet: {"0": "English text", ...}
  python3 tools/es.py build IN.json    IN.json is {"English text": "Spanish text", ...}. Adds it, checks numbers, rebuilds es/
  python3 tools/es.py build            rebuilds es/ from what is already translated
Run "build" after ANY change to the English files. Each Spanish entry carries a fingerprint of its
English entry. If the English changed, the page shows the English until Spanish is rebuilt."""
import json,os,re,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
SKIP={'id','place','topic','file','name','url','u','read','date','d','checked','scope','stage','num','sector','verdict','link','channel','c','kind','updated','source','lean','use'}
LISTS=('stories','bills','items','people','cases')
FIRST='2026-12-23' # older editions stay in English
def files():
    return ['editions/%s.json'%d for d in json.load(open(R+'editions/index.json')) if d>=FIRST]+['bills/index.json','calendar/index.json','sides/index.json','latest.json','reporters/index.json','investigations/index.json','health/index.json']
def skip(f,k):
    return k in SKIP or (f in('latest.json','investigations/index.json') and k=='status') or (f=='calendar/index.json' and k=='who') or (f=='reporters/index.json' and k in('kind','title','t'))
def walk(o,f,cb):
    for k,v in (list(o.items()) if isinstance(o,dict) else list(enumerate(o))):
        if k=='sources': continue
        if isinstance(v,str):
            if v and not (isinstance(o,dict) and skip(f,k)): o[k]=cb(v)
        elif isinstance(v,(dict,list)): walk(v,f,cb)
def fp(x):
    h=0;b=json.dumps(x,ensure_ascii=False,separators=(',',':')).encode('utf-16-le')
    for i in range(0,len(b),2): h=(h*31+b[i]+256*b[i+1])&0xffffffff
    return format(h,'x')
def nums(s): return sorted(re.findall(r'\d+',re.sub(r'(?<=\d),(?=\d{3})','',s)))
def main():
    p=R+'es/memory.json';M=json.load(open(p)) if os.path.exists(p) else {}
    if sys.argv[1]=='todo':
        t=[]
        def add(v):
            if v not in M and v not in t: t.append(v)
            return v
        for f in files(): walk(json.load(open(R+f)),f,add)
        json.dump({str(i):v for i,v in enumerate(t)},open(sys.argv[2],'w'),ensure_ascii=False,indent=1);print(len(t),'pieces to translate');return
    if len(sys.argv)>2: M.update(json.load(open(sys.argv[2])))
    used={};left=0
    for f in files():
        en=json.load(open(R+f));es=json.load(open(R+f));miss=[]
        def tr(v):
            if v in M: used[v]=M[v];return M[v]
            miss.append(v);return v
        key=next(k for k in LISTS if isinstance(en.get(k),list));out=[]
        for a,b in zip(en[key],es[key]):
            n=len(miss);walk(b,f,tr)
            if len(miss)==n: b['h']=fp(a);out.append(b)
        top={k:v for k,v in es.items() if k!=key};n=len(miss);walk(top,f,tr)
        top['h0']=fp({k:v for k,v in en.items() if k!=key}) if len(miss)==n else ''
        top[key]=out;left+=len(miss)
        os.makedirs(os.path.dirname(R+'es/'+f),exist_ok=True)
        json.dump(top,open(R+'es/'+f,'w'),ensure_ascii=False,indent=1)
    json.dump(used,open(p,'w'),ensure_ascii=False,indent=0)
    for a,b in used.items():
        if nums(a)!=nums(b) and not re.search(r'[bt]illion',a): print('CHECK NUMBERS |',a,'|',b)
    print('built;',left,'pieces still English')
    try:
        import pages;pages.build()
    except Exception as x: print('PAGES NOT REBUILT:',repr(x),'(the main site is fine; report this)')
if __name__=='__main__': main()
