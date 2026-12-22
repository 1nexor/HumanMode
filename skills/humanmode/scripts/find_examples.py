"""Find real human passages on the same topic and level as a piece of text.
usage: python find_examples.py --level academic --text "paragraph" [-n 6] [--source essays] [--lang nl|es|fr|de|fa|ar]
       python find_examples.py --level everyday --file draft.txt      (runs once per paragraph)
       python find_examples.py --level super_casual --random -n 25"""
import argparse,json,math,os,random,re,sys,unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
LV=['super_casual','everyday','academic','super_formal']
STOP=set("the a an and or but of to in on for with at by from as is are was were be been it its this that these those i you he she we they my your our their me him her us them not no do does did have has had will would can could should may might so if then than there here what which who when how all any some more most very just also about into over out up".split())
STOPNL=set("de het een en of maar want dat die dit deze van in op te ten ter met voor aan bij uit over om door naar tot als dan er is zijn was waren wordt worden werd heeft hebben had ben bent ik je jij u hij ze zij we wij jullie mijn jouw uw haar hun hen hem mij me ons onze niet geen ook nog al wel toch zo heel erg meer veel wat wie waar hoe kan kunnen zou zouden moet moeten gaat gaan zal zullen".split())
NL=RTL=False; EU=''
STOPEU=dict(es="que los las una unos unas por para con sin sobre entre pero porque como mas muy esta este esto esa ese eso estos estas son fue era ser hay han has hemos habia tiene tengo sus les nos mis tus todo toda todos todas otro otra cuando donde quien cual tambien asi solo hasta desde bien aqui ahora puede puedo hacer hace algo nada cada".split(),
 fr="les des une est sont dans par pour sur avec sans mais que qui quoi dont pas plus tres cette ces cet son ses leur leurs notre nos votre vos mon mes ton tes nous vous ils elles elle lui moi toi soi ont ete etre avoir fait faire aussi comme tout tous toute toutes bien peut meme alors donc car quand comment ici cela rien etait avait suis".split(),
 de="der die das den dem des ein eine einen einem einer eines und oder aber wenn weil dass als wie auch nicht noch nur schon sehr mit von vor bei aus nach zum zur fur auf uber unter durch gegen ohne ich wir ihr sie man mich mir dir dich uns euch ihm ihn ihnen sein seine ihre mein dein ist sind war waren wird werden wurde wurden hat habe haben hatte kann konnen muss mussen soll sollte will diese dieser dieses hier dort dann doch mal was wer mehr".split())
STOPRTL=set('و در به از که را رو این آن با برای یک هم تا است بود شد می من ما شما او ها های یا هر اما ولی اگر في من على إلى الى أن ان عن مع هذا هذه التي الذي ما لا هو هي كان كانت قد كل أو او ثم إن لم بين بعد كما ذلك'.split())
def data(*p):
    d=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data',*p)
    return '\\\\?\\'+d if os.name=='nt' and not d.startswith('\\\\') else d  # Windows refuses paths over 260 characters otherwise
def tok(t):
    if RTL:
        t=re.sub('[\u064b-\u0652\u0640]','',t.replace('ي','ی').replace('ى','ی').replace('ك','ک').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه')); out=[]
        for w in re.findall('[\u0621-\u06d3]+',t):
            if w in STOPRTL or len(w)<3: continue
            w=re.sub('^(?:وال|بال|لل|ال)(?=.{3})','',w); w=re.sub('(?<=...)(?:های|ها|ات|ون|ین)$','',w); out.append(w)
        return out
    if EU:
        t=''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('ß','ss').replace('œ','oe')) if not unicodedata.combining(c)); out=[]
        for w in re.findall(r"[a-z]+",t):
            if w in STOPEU[EU] or len(w)<3: continue
            for s in dict(es=('mente','es','as','os','a','o','s'),fr=('ment','ees','es','ee','er','e','s','x'),de=('ern','en','er','es','em','e','n','s'))[EU]:
                if w.endswith(s) and len(w)-len(s)>=4: w=w[:-len(s)]; break
            out.append(w)
        return out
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
STOPRTL={re.sub('[أإآ]','ا',w.replace('ي','ی').replace('ى','ی').replace('ك','ک')) for w in STOPRTL}
def main():
    a=argparse.ArgumentParser(); a.add_argument('--level',required=True,choices=LV); a.add_argument('--lang',default='en',choices=['en','nl','es','fr','de','fa','ar']); a.add_argument('--text'); a.add_argument('--file'); a.add_argument('-n',type=int,default=6); a.add_argument('--source',default=''); a.add_argument('--random',action='store_true'); a=a.parse_args()
    global NL,RTL,EU; EU=a.lang if a.lang in('es','fr','de') else ''; NL=a.lang=='nl'; RTL=a.lang in('fa','ar')
    d=data(a.lang); B=[]
    for p in sorted(os.listdir(d)):
        if not(p.startswith(a.level+'-') and p.endswith('.jsonl')): continue
        with open(os.path.join(d,p),encoding='utf8') as f: B+=[json.loads(l) for l in f]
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
