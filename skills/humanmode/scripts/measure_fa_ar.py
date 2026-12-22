import re,random,statistics as st
W=re.compile(r"[\u0621-\u065f\u066e-\u06d3\u06d5-\u06ff\u200cA-Za-z]+")
def sents(t): return [x for x in re.split(r'(?<=[.!?؟…])["”»)]*\s+|\n+',t) if W.search(x)]
def b(w): return r'(?<![\u0621-\u06ff\u200c])(?:'+w+r')(?![\u0621-\u06ff\u200c])'
SPOKEN={'fa':b('رو|می\u200c?خوام|می ?خوای|می\u200c?شه|میشه|نمیشه|می\u200c?دونم|نمی\u200c?دونم|می\u200c?گه|میگم|اگه|دیگه|یه|چی|چیه|کجاس|هستش|اینو|اونو|اون|برا|واسه|چطوری|چجوری|میتونی|میتونم|بشه|بره|ا?ز?شون|همه\u200c?چی|الان'),
 'ar':b('هلق|هلأ|شو|ليش|هاد|هاي|هيك|لسا|لسه|منشان|مشان|كتير|بدي|بدو|بدك|بدنا|بدها|عم|رح|شلون|هون|متل|يلي|اللي|مو|مش|منيح|منيحة|شوي|وين|كمان|بس|حدا|شي|انو|إنو|لأنو|لحتى|نحنا|يعني')}
BUT={'fa':'اما|ولی|ولي|امّا','ar':'لكن|ولكن|لكنه|لكنها'}
LINK={'fa':b('همچنین|علاوه بر این|بنابراین|در نتیجه|از این رو|لذا|به طور کلی|در نهایت'),'ar':b('كما|علاوة على ذلك|بالإضافة إلى|وبالتالي|بالتالي|لذلك|وعلاوة على ذلك|من ناحية أخرى|في الختام|وفي الختام')}
AI={'fa':r'نقش (?:مهمی?|کلیدی|حیاتی|بسزایی|اساسی)|حائز اهمیت|چشمگیر|بی\u200c?نظیر|شایان ذکر|در دنیای امروز|به طور قابل توجهی|ارتقا[یء]?|بهینه|جامع|نوآورانه|در راستای','ar':r'دور[اًا]* (?:هام|مهم|حيوي|محوري|حاسم|بارز)\w*|جدير بالذكر|تجدر الإشارة|في عالمنا اليوم|في ظل|بشكل كبير|بشكل ملحوظ|تعزيز|مبتكر\w*|شامل\w*|سلس\w*|محوري\w*'}
def measure(docs,lang,cap=1500000):
    docs=docs[:]; random.shuffle(docs); T='\n'.join(docs)[:cap*6]; S=[s for d in docs for s in sents(d)]; L=[len(W.findall(s)) for s in S]; N=max(1,sum(L)); K=1000/N
    c=lambda p:len(re.findall(p,T)); pct=lambda a,d:round(100*a/d,1) if d else None
    bc=c(r'[،,]\s*'+b(BUT[lang])); bn=c(r'(?<=[\u0621-\u06ff])\s+'+b(BUT[lang]))
    r=dict(words=N,sent_mean=round(st.mean(L),1) if L else 0,sent_sd=round(st.pstdev(L),1) if L else 0,short_le7=pct(sum(x<=7 for x in L),len(L)),long_ge30=pct(sum(x>=30 for x in L),len(L)),
     comma_1000=round(c('[،,]')*K,1),comma_before_but=pct(bc,bc+bn),semicolon_1000=round(c('[؛;]')*K,2),colon_1000=round(c(r':(?=\s)')*K,2),emdash_1000=round(c('—')*K,2),exclam_1000=round(c('!')*K,2),quest_1000=round(c('[?؟]')*K,2),
     linkers_1000=round(c(LINK[lang])*K,2),spoken_1000=round(c(SPOKEN[lang])*K,1),ai_words_1000=round(c(AI[lang])*K,2),no_end_punct=pct(sum(bool(re.search(r'[\w)]$',d.strip())) for d in docs),len(docs)))
    if lang=='fa': z,s,j=c('(?<![\u0621-\u06ff])ن?می\u200c'),c(r'(?<![\u0621-\u06ff])ن?می (?=[\u0621-\u06ff])'),c('(?<![\u0621-\u06ff])ن?می(?=[\u0621-\u06ff]{3})'); r.update(halfspace_mi=pct(z,z+s+j))
    else: r.update(start_wa=pct(sum(bool(re.match(r'\W*و[\u0621-\u064a]{2,}|\W*و ',s)) for s in S),len(S)),shadda_tanwin_1000=round(c('[\u064b-\u0652]')*K,1))
    return r
