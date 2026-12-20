import sys,re,pickle,random,statistics as st,json
sys.stdout.reconfigure(encoding='utf-8'); random.seed(3)
W=re.compile(r"[A-Za-z][A-Za-z'’]*"); 
ABB=re.compile(r'\b(Mr|Mrs|Ms|Dr|St|etc|e\.g|i\.e|vs|No|Fig|al|hon|Inc|Co)\.',re.I)
def sents(t):
    t=ABB.sub(lambda m:m.group(0)[:-1],t); return [x for x in re.split(r'(?<=[.!?])["”’)]*\s+|\n+',t) if W.search(x)]
CON=r"\b(?:dont|cant|wont|isnt|didnt|doesnt|wasnt|arent|couldnt|wouldnt|shouldnt|havent|hasnt|im|ive|thats|whats|youre|theyre)\b"
CONA=r"\b(?:don|can|won|isn|didn|doesn|wasn|aren|couldn|wouldn|shouldn|haven|hasn)['’]t\b|\b(?:i['’]m|i['’]ve|that['’]s|what['’]s|you['’]re|they['’]re)\b"
FULL=r"\b(?:do not|cannot|can not|will not|is not|did not|does not|was not|are not|could not|would not|should not|have not|has not|i am|i have|that is|you are|they are)\b"
def measure(docs,cap=1500000):
    docs=docs[:]; random.shuffle(docs); o=[];n=0
    for d in docs:
        d=re.sub(r'\r','',d); o.append(d); n+=len(W.findall(d))
        if n>cap: break
    T='\n'.join(o); low=T.lower(); S=[]; 
    for d in o: S+=sents(d)
    L=[len(W.findall(s)) for s in S]; N=sum(L); K=1000/N
    c=lambda p,f=0:len(re.findall(p,T,f)); I=re.I
    pct=lambda a,b:round(100*a/b,1) if b else None
    bc=c(r',\s+but\b',I); bn=c(r'(?<=\w)\s+but\b',I); sub=r'(?:i|he|she|it|they|we|you|there|this|that)\b'
    bcs=c(r',\s+but\s+'+sub,I); bns=c(r'(?<=\w)\s+but\s+'+sub,I)
    ac=c(r',\s+and\s+(?:i|he|she|it|they|we|you)\b',I); an=c(r'(?<=\w)\s+and\s+(?:i|he|she|it|they|we|you)\b',I)
    ox=c(r'\w+, \w+, (?:and|or) \w+',I); nox=c(r'\w+, \w+ (?:and|or) \w+',I)
    st_=lambda w:round(100*sum(bool(re.match(w,s,re.I)) for s in S)/len(S),2)
    ca,cn,cf=c(CONA,I),c(CON,I),c(FULL,I)
    ends=[d.strip() for d in o]
    r=dict(docs=len(o),words=N,sent_mean=round(st.mean(L),1),sent_median=st.median(L),sent_sd=round(st.pstdev(L),1),short_le7=pct(sum(x<=7 for x in L),len(L)),long_ge30=pct(sum(x>=30 for x in L),len(L)),
    comma_1000=round(c(',')*K,1),comma_before_but=pct(bc,bc+bn),comma_but_fullclause=pct(bcs,bcs+bns),comma_and_fullclause=pct(ac,ac+an),oxford=pct(ox,ox+nox),
    start_but=st_(r'but\b'),start_and=st_(r'and\b'),start_however=st_(r'however\b'),start_moreover_etc=st_(r'(moreover|furthermore|additionally|in addition|consequently)\b'),start_I=st_(r"i\b"),start_the=st_(r'the\b'),start_this=st_(r'(this|these)\b'),
    however_1000=round(c(r'\bhowever\b',I)*K,2),
    emdash_1000=round(c(r'—|--|\s–\s|\s-\s')*K,2),semicolon_1000=round(c(';')*K,2),colon_1000=round(c(r':(?=\s)')*K,2),exclam_1000=round(c('!')*K,2),quest_1000=round(c(r'\?')*K,2),ellipsis_1000=round(c(r'\.\.+|…')*K,2),paren_1000=round(c(r'\(')*K,2),
    contracted=pct(ca+cn,ca+cn+cf),apostrophe_dropped=pct(cn,ca+cn),
    u_for_you=pct(c(r'\bu\b',I),c(r'\bu\b',I)+c(r'\byou\b',I)),lower_i=pct(c(r'\bi\b'),c(r'\bi\b')+c(r'\bI\b')),starts_lower=pct(sum(bool(re.match(r'[a-z]',d)) for d in ends),len(ends)),no_end_punct=pct(sum(bool(re.search(r'\w$',d)) for d in ends),len(ends)),
    tail_ing_1000=round(c(r',\s+(?:highlighting|ensuring|making|allowing|emphasizing|emphasising|underscoring|reflecting|showcasing|creating|demonstrating|fostering|leading|providing|contributing|enabling)\b',I)*K,3),
    notjust_1000=round(c(r"\bnot (?:just|only|merely|simply)\b",I)*K,3),
    ai_words_1000=round(c(r'\b(?:delv\w+|crucial|pivotal|underscor\w+|showcas\w+|foster\w*|leverag\w+|multifaceted|intricate|comprehensive|robust|seamless\w*|nuanced|landscape|tapestry|testament|realm|navigat\w+|enhanc\w+|vital)\b',I)*K,3),
    words_per_doc=st.median(len(W.findall(d)) for d in o))
    return r
if __name__=='__main__':
    C,fl=pickle.load(open(sys.argv[1]+'/data/corp.pkl','rb')); R={k:measure(v) for k,v in C.items()}
    json.dump(R,open(sys.argv[1]+'/data/stats.json','w'),indent=1)
    ks=list(R); print('metric'.ljust(22),*[k[:10].rjust(10) for k in ks])
    for m in R[ks[0]]: print(m.ljust(22),*[str(R[k][m]).rjust(10) for k in ks])
