"""Find real human passages on the same topic and level as a piece of text.
usage: python find_examples.py --level academic --text "paragraph" [-n 6] [--source essays] [--lang nl]
       python find_examples.py --level everyday --file draft.txt      (runs once per paragraph)
       python find_examples.py --level super_casual --random -n 25"""
import argparse,glob,json,math,os,random,re,sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
LV=['super_casual','everyday','academic','super_formal']
STOP=set("the a an and or but of to in on for with at by from as is are was were be been it its this that these those i you he she we they my your our their me him her us them not no do does did have has had will would can could should may might so if then than there here what which who when how all any some more most very just also about into over out up".split())
STOPNL=set("de het een en of maar want dat die dit deze van in op te ten ter met voor aan bij uit over om door naar tot als dan er is zijn was waren wordt worden werd heeft hebben had ben bent ik je jij u hij ze zij we wij jullie mijn jouw uw haar hun hen hem mij me ons onze niet geen ook nog al wel toch zo heel erg meer veel wat wie waar hoe kan kunnen zou zouden moet moeten gaat gaan zal zullen".split())
NL=False
def tok(t):
    if NL:
        out=[]
        for w in re.findall(r"[a-zà-ÿ]+",t.lower()):
            if w in STOPNL or len(w)<3: continue
            for s in('eren','en','er','e','s','t'):
                if w.endswith(s) and len(w)-len(s)>=4: w=w[:-len(s)]; break
            out.append(w)
        return out
    out=[]
    for w in re.findall(r"[a-z]+",t.lower().replace("'",'')):
        if w in STOP or len(w)<3: continue
        for s in('ing','ies','ed','es','s'):
            if w.endswith(s) and len(w)-len(s)>=4: w=w[:-len(s)]; break
        out.append(w)
    return out
def main():
    a=argparse.ArgumentParser(); a.add_argument('--level',required=True,choices=LV); a.add_argument('--lang',default='en',choices=['en','nl']); a.add_argument('--text'); a.add_argument('--file'); a.add_argument('-n',type=int,default=6); a.add_argument('--source',default=''); a.add_argument('--random',action='store_true'); a=a.parse_args()
    global NL; NL=a.lang=='nl'
    d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data',a.lang); B=[]
    for p in sorted(glob.glob(os.path.join(d,a.level+'-*.jsonl'))):
        with open(p,encoding='utf8') as f: B+=[json.loads(l) for l in f]
    B=[b for b in B if a.source.lower() in b['source'].lower()]
    if not B: sys.exit('no passages match that source')
    show=lambda b:print(f"[{b['source']}; {b['cite']}] {b['text']}\n")
    if a.random:
        for b in random.sample(B,min(a.n,len(B))): show(b)
        return
    t=a.text or (open(a.file,encoding='utf-8-sig').read() if a.file else sys.stdin.read())
    docs=[Counter(tok(b['text'])) for b in B]; L=[sum(d.values()) for d in docs]; av=sum(L)/len(L); df=Counter(w for d in docs for w in d); N=len(B); used=set()
    paras=[x for x in re.split(r'\n\s*\n',t) if len(x.split())>=4] or [t]
    for i,q in enumerate(paras):
        qs=set(tok(q)); sc=[]
        for j,d in enumerate(docs):
            s=sum(math.log(1+(N-df[w]+.5)/(df[w]+.5))*d[w]*2.2/(d[w]+1.2*(.25+.75*L[j]/av)) for w in qs if w in d)
            if s and j not in used: sc.append((s,j))
        sc.sort(reverse=True); pick=[]; per=Counter(); cap=max(2,math.ceil(a.n*.6)) if not a.source else a.n
        for s,j in sc:
            if per[B[j]['source']]>=cap: continue
            per[B[j]['source']]+=1; pick.append(j)
            if len(pick)>=a.n: break
        if len(paras)>1: print(f"=== paragraph {i+1}: {' '.join(q.split()[:9])}...")
        if not pick: print('(nothing close; use --random for general examples)\n')
        for j in pick: used.add(j); show(B[j])
if __name__=='__main__': main()
