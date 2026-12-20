import re,random,statistics as st
W=re.compile(r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’-]*")
ABB=re.compile(r'\b(dhr|mevr|mw|dr|drs|prof|mr|ir|ing|bijv|bv|enz|etc|nr|art|blz|p|d\.w\.z|o\.a|m\.b\.t|t\.o\.v|i\.p\.v|n\.a\.v|a\.u\.b|z\.o\.z|e\.d|resp|ca|max|min|incl|excl|vgl|jl)\.',re.I)
def sents(t):
    t=ABB.sub(lambda m:m.group(0)[:-1],t); return [x for x in re.split(r'(?<=[.!?])["”’)]*\s+|\n+',t) if W.search(x)]
SUBJ=r"(?:ik|je|jij|u|hij|ze|zij|het|dat|dit|we|wij|jullie|er|die|de|men)\b"
def measure(docs,cap=1500000):
    docs=docs[:]; random.shuffle(docs); o=[];n=0
    for d in docs:
        d=d.replace('\r',''); o.append(d); n+=len(W.findall(d))
        if n>cap: break
    T='\n'.join(o); S=[]
    for d in o: S+=sents(d)
    L=[len(W.findall(s)) for s in S]; N=max(1,sum(L)); K=1000/N; I=re.I
    c=lambda p,f=0:len(re.findall(p,T,f)); pct=lambda a,b:round(100*a/b,1) if b else None
    def before(w,s=''): a=c(r',\s+'+w+r'\b'+s,I); b=c(r'(?<=[\wÀ-ÿ])\s+'+w+r'\b'+s,I); return pct(a,a+b)
    st_=lambda w:round(100*sum(bool(re.match(w,s.lstrip('"“‘- '),re.I)) for s in S)/max(1,len(S)),2)
    ox=c(r'\w+, \w+, (?:en|of) \w+',I); nox=c(r'\w+, \w+ (?:en|of) \w+',I)
    je,u=c(r"\b(?:je|jij|jou|jouw)\b",I),c(r"\b(?:u|uw)\b",I)
    return dict(docs=len(o),words=N,sent_mean=round(st.mean(L),1) if L else 0,sent_sd=round(st.pstdev(L),1) if L else 0,sent_median=st.median(L) if L else 0,short_le7=pct(sum(x<=7 for x in L),len(L)),long_ge30=pct(sum(x>=30 for x in L),len(L)),
     comma_1000=round(c(',')*K,1),comma_before_maar=before('maar'),comma_maar_fullclause=before('maar',r'\s+'+SUBJ),comma_before_want=before('want'),comma_before_omdat=before('omdat'),comma_before_dat=before('dat'),comma_en_fullclause=before('en',r'\s+(?:ik|je|hij|ze|we|wij|zij|het)\b'),oxford=pct(ox,ox+nox),
     start_maar=st_(r'maar\b'),start_en=st_(r'en\b'),start_dus=st_(r'dus\b'),start_echter=st_(r'echter\b'),start_daarnaast_etc=st_(r'(daarnaast|bovendien|tevens|verder|ten slotte|tot slot|kortom|al met al|daarbij)\b'),start_ik=st_(r'ik\b'),start_dit=st_(r'(dit|deze)\b'),start_daarom=st_(r'(daarom|hierdoor|daardoor|zo)\b'),
     echter_1000=round(c(r'\bechter\b',I)*K,2),dash_1000=round(c(r'—|--|\s–\s|\s-\s')*K,2),emdash_1000=round(c('—')*K,2),semicolon_1000=round(c(';')*K,2),colon_1000=round(c(r':(?=\s)')*K,2),exclam_1000=round(c('!')*K,2),quest_1000=round(c(r'\?')*K,2),ellipsis_1000=round(c(r'\.\.+|…')*K,2),paren_1000=round(c(r'\((?=\w)')*K,2),
     particles_1000=round(c(r'\b(?:wel|toch|even|eens|gewoon|eigenlijk|nou|hoor|best|sowieso|misschien|denk ik|volgens mij|een beetje)\b',I)*K,2),worden_1000=round(c(r'\b(?:wordt|worden|werd|werden)\b',I)*K,2),
     ie_for_hij=c(r"\b(?:heeft|is|dat|als|wat|kan|had|was|moet|gaat) ?-?'?ie\b",I),short_forms_1000=round(c(r"(?<!\w)(?:['’]t|['’]n|m['’]n|z['’]n|d['’]r|zo['’]n)(?!\w)",I)*K,2),
     je_vs_u=pct(je,je+u),lower_start=pct(sum(bool(re.match(r'[a-zà-ÿ]',d.strip())) for d in o),len(o)),no_end_punct=pct(sum(bool(re.search(r'[\w)]$',d.strip())) for d in o),len(o)),
     waardoor_1000=round(c(r',\s+(?:waardoor|waarbij|waarmee|wat (?:zorgt|leidt|bijdraagt|resulteert))\b',I)*K,3),omte_1000=round(c(r'\bom\b[^.,;!?\n]{1,60}\bte\b',I)*K,2),nietalleen_1000=round(c(r'\bniet (?:alleen|slechts|enkel)\b',I)*K,3),
     ai_words_1000=round(c(r'\b(?:cruciaa?l\w*|essentieel|essentiële|naadlo\w+|robuust\w*|waardevol\w*|bevorder\w*|benadruk\w*|onderstreep\w*|uitgebreid\w*|diverse|inzicht\w*|optimal\w*|verbeter\w*|effectie\w+|significant\w*|belangrijk\w*|zorgen voor|zorgt voor|bijdra\w+|bij te dragen|draagt|veelzijdig\w*|boeiend\w*)\b',I)*K,3),words_per_doc=st.median(len(W.findall(d)) for d in o) if o else 0)
