"""Style numbers for Italian (it), Turkish (tr), Hindi (hi), Korean (ko) and Japanese (ja).
Japanese has no spaces between words, so there everything is counted in characters."""
import re,statistics as st
LANGS=('it','tr','hi','ko','ja')
CH=dict(it=r"[A-Za-zÀ-ÖØ-öø-ÿ]",tr=r"[A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû]",hi=r"[\u0900-\u0963\u0966-\u097fA-Za-z]",ko=r"[\uac00-\ud7a3\u3131-\u318eA-Za-z]",ja=r"[\u3040-\u30ff\u3400-\u9fff々ーA-Za-z0-9０-９]")
W={l:re.compile(c if l=='ja' else c+'+' if l!='it' else c+r"+(?:['’]"+c+r"+)?") for l,c in CH.items()}
def b(s,l):
    """word boundaries that also work for Hindi vowel signs and Turkish letters"""
    if l in('ja','ko'): return '(?:'+s+')'
    c=CH[l]; return '(?<!'+c+')(?:'+s+')(?!'+c+')'
def norm(t,l):
    t=t.replace('\r','').replace('’',"'")
    return t.replace('İ','i').replace('I','ı') if l=='tr' else t
_ABB=re.compile(r"\b(sig|dott|prof|art|artt|ecc|es|pag|pagg|n|nr|cfr|sec|ca|avv|on|ing|vd|vb|vs|yy|örn|bkz|dr|doç|yrd|no|st|mad|sn|\d{1,2})\.(?=\s+\S)",re.I)
def sents(t,l='it'):
    t=t.replace('\r','')
    if l=='ja': x=re.split(r'(?<=[。！？!?｡])[」』）)]*|\n+',t)
    else: x=re.split(r'(?<=[.!?…।])["”»\')]*\s+|\n+',_ABB.sub(lambda m:m[1],t) if l in('it','tr') else re.sub(r'(?<=\d)\.(?=\s)','',t) if l=='ko' else re.sub(r'(डॉ|प्रो|श्री)\.',r'\1',t))
    return [s for s in x if W[l].search(s)]
SHORT=dict(it=7,tr=5,hi=7,ko=4,ja=15); LONG=dict(it=30,tr=22,hi=30,ko=20,ja=70)
COMMA=dict(it=',',tr=',',hi=',',ko=',',ja='[、，,]')
BUT=dict(it='ma|però',tr='ama|fakat|ancak',hi='लेकिन|मगर|पर|परंतु|परन्तु|किंतु|lekin|par|but',ko='하지만|그런데|근데|그러나',ja='でも|しかし|けど|だが|ただ')
LINK=dict(it="inoltre|pertanto|tuttavia|dunque|di conseguenza|in conclusione|in sintesi|infine|in definitiva|altresì|nondimeno",
 tr='ayrıca|bununla birlikte|dolayısıyla|bu nedenle|bu bağlamda|sonuç olarak|öte yandan|ek olarak|nitekim|böylece|bunun yanı sıra',
 hi='इसके अलावा|इसके अतिरिक्त|इसलिए|अतः|हालाँकि|हालांकि|इस प्रकार|साथ ही|अंततः|निष्कर्षतः|फलस्वरूप',
 ko='또한|따라서|그러므로|뿐만 아니라|즉|한편|결론적으로|나아가|더불어|아울러',
 ja='また、|さらに|したがって|そのため|つまり|一方で|加えて|このように|結論として|なお、')
SPOKEN=dict(it="boh|beh|mah|dai|allora|cioè|comunque|magari|insomma|mica|proprio|tipo|quindi|vabbè|vabbe|ecco|ok|un po'|un po|secondo me|penso|credo|cmq|nn|xke|xkè|raga|figurati|in effetti|in realtà",
 tr='ya|yaa|valla|vallahi|yani|işte|hani|şey|aslında|galiba|bence|sanırım|falan|filan|tamam|neyse|abi|hocam|ee|hmm|evet|yok|bi|biraz|herhalde|zaten|mesela|di mi|değil mi',
 hi='na|yaar|yar|arre|haan|han|accha|acha|achha|theek|thik|matlab|bas|kya|kyun|toh|to|bhi|nahi|nhi|hai|hain|mujhe|tum|aap|koi|bahut|तो|ना|न|यार|अरे|हाँ|हां|अच्छा|ठीक|मतलब|बस|शायद|वैसे|जी|ही|भी',
 ko='ㅋ+|ㅎ+|ㅠ+|ㅜ+|(?<![\uac00-\ud7a3])(?:근데|그냥|진짜|좀|뭐|어+|음+|아+|네|넵|걍|완전|너무|일단|사실|그쵸|글쎄요?|아마)(?![\uac00-\ud7a3])|(?:거|건)든요|네요|군요|는데요|잖아요?|더라고요?',
 ja='よね|よ(?=[。！!\\n]|$)|ね(?=[。！？!?ー～\\n]|$)|かな|かも|けど|じゃ|って|なんか|ちょっと|まあ|とりあえず|やっぱ|ですけど|っぽい|とか|(?<![ぁ-ん])あ、|えっと|w+(?=[\\s。]|$)|笑')
AI=dict(it="cruciale|fondamentale|essenzial[ei]|sfide|sfida|valorizzare|ottimizzare|esplorare|garantire|garantendo|innovativ[oaie]|significativ[oaie]|significativamente|approfondire|straordinari[oae]|coinvolgent[ei]|arricchire|panoramica|dinamic[oaih]+|efficacemente|promuovere|percorso|equilibrio|preziosi?|preziose?|unic[oa]",
 tr='önemli bir rol|kapsamlı|benzersiz|etkileyici|sağlamak|sağlayarak|optimize|keşfetmek|zenginleştir\\w*|vazgeçilmez|çeşitli|dinamik|yenilikçi|sürdürülebilir|temel|kritik|unutulmaz|destekleyerek|geliştirmek|deneyim\\w*',
 hi='महत्वपूर्ण|महत्त्वपूर्ण|सुनिश्चित|विभिन्न|अद्वितीय|समृद्ध|प्रभावी|चुनौतियाँ|चुनौतियों|अनुभव|संतुलन|प्रोत्साहित|आवश्यक|योगदान|व्यापक|नवाचार|बढ़ावा|उल्लेखनीय',
 ko='중요한 역할|다양한|효과적(?:으로|인)|혁신적|필수적|풍부한|제공합니다|도움이 됩니다|최적화|극대화|지속 가능한|의미 있는|중요합니다|뿐만 아니라|통해|균형|경험을',
 ja='重要な役割|さまざまな|様々な|不可欠|効果的|魅力的|豊かな|提供し|実現し|最適化|促進|可能性を|重要です|バランス|多様な|包括的|革新的|することができます|と言えるでしょう|ではないでしょうか')
def ends(S,p): return round(100*sum(bool(re.search(p,s,re.I)) for s in S)/max(1,len(S)),1)
def measure(docs,lang):
    l=lang; D=[norm(d,l) for d in docs]; T='\n'.join(D); S=[s for d in D for s in sents(d,l)]; L=[len(W[l].findall(s)) for s in S]; N=max(1,sum(L)); K=1000/N; F=0 if l in('ko','ja') else re.I
    c=lambda p:len(re.findall(p,T,F)); r1=lambda p,n=2:round(c(p)*K,n); pct=lambda a,x:round(100*a/x,1) if x else None; bb=lambda s:b(s,l)
    end=lambda p:ends(S,p+r"[\s.!?…。！？~～ㅋㅎㅠㅜ^)\]」』\"”wｗ]*$")
    r=dict(words=N,sent_mean=round(st.mean(L),1) if L else 0,sent_sd=round(st.pstdev(L),1) if L else 0,short=pct(sum(x<=SHORT[l] for x in L),len(L)),long=pct(sum(x>=LONG[l] for x in L),len(L)),
     comma_1000=r1(COMMA[l],1),linkers_1000=r1(bb(norm(LINK[l],l) if l=='tr' else LINK[l])),spoken_1000=r1(bb(SPOKEN[l]),1),ai_words_1000=r1(bb(AI[l])),
     semicolon_1000=r1('[;；]'),colon_1000=r1(r'[:：](?=\s)'),emdash_1000=r1('—'),exclam_1000=r1('[!！]'),quest_1000=r1('[?？]'),ellipsis_1000=r1(r'\.\.+|…+'),
     no_end_punct=pct(sum(bool(W[l].search(d.strip()[-1:])) for d in D if d.strip()),len([d for d in D if d.strip()])))
    if l in('it','tr'):
        w=dict(it='ma|però',tr='ama|fakat|ancak')[l]; a=c(r',\s+'+bb(w)); z=c(CH[l]+r'\s+'+bb(w)); r['comma_before_but']=pct(a,a+z)
    if l=='it':
        a=c(r',\s+'+bb('perché|perchè')); z=c(CH[l]+r'\s+'+bb('perché|perchè')); r['comma_before_because']=pct(a,a+z); r['start_I']=ends([s for s in S],r'^\W*[Ii]o\b')
        r['subj_verbs_1000']=r1(bb('sia|siano|abbia|abbiano|fosse|avesse|possa|debba|faccia|vada')); r['no_accent_1000']=r1(bb("perche|piu|cosi|gia|puo|cioe|e'|perche'|piu'|cosi'"))
    if l=='tr':
        r['start_I']=ends(S,r'^\W*ben(?!'+CH[l]+')'); r['dir_end']=end(r'(?:[dt][ıiuü]r)'); r['yor_1000']=r1(CH[l]+r'+[ıiuü]yo(?:r'+CH[l]+'*)?(?!'+CH[l]+')',1); r['ascii_only']=pct(sum(not re.search('[çğışöü]',norm(d,l).replace('ı','')) for d in D),len(D))
    if l=='hi':
        dn=c('।'); fs=len(re.findall(r'[\u0900-\u097f]\s*\.(?!\w)',T)); r['danda']=pct(dn,dn+fs); la=len(re.findall('[A-Za-z]+',T)); r['latin_words']=pct(la,N); r['english_1000']=r1(bb('टाइम|प्रॉब्लम|मैसेज|फोन|ऑफिस|मीटिंग|प्लीज|सॉरी|थैंक्स|ओके|लिंक|पेज|time|please|sorry|thanks|ok|okay|movie|problem|actually|but|and'))
        r['passive_1000']=r1(bb('गया|गई|गयी|गए|गये|जाता|जाती|जाते|जाना')); 
    if l=='ko':
        r['yo_end']=end('요'); r['nida_end']=end('니[다까]'); r['plain_end']=end('(?<!니)다'); r['laugh_1000']=r1('[ㅋㅎㅠㅜ]{1,}'); r['i_1000']=r1(r'(?<![\uac00-\ud7a3])(?:저는|제가|나는|내가|전 |난 )')
    if l=='ja':
        r['desumasu']=end(r'(?:です|ます|ました|ません|でした|でしょう|ください|ませんか|ますか|ですか|ましょう)(?:よね|ね|よ|か|が|けど)?'); r['dearu']=end('(?:である|であった|であろう)'); r['ta_da']=end('(?<!まし)(?<!でし)[ただ]'); r['noun_end']=end('[一-鿿ァ-ヴ]'); r['i_1000']=r1('(?:私|僕|俺|わたし|自分)[はがもの]')
        kn=len(re.findall('[一-鿿]',T)); r['kanji']=pct(kn,N)
    return r
