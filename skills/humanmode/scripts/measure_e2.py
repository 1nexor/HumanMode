"""Style numbers for Polish (pl), Swedish (sv), Ukrainian (ua), Indonesian (id), Portuguese of Brazil (pt-br) and of Portugal (pt-pt)."""
import re,statistics as st
LANGS=('pl','sv','ua','pt-br','pt-pt','id')
_L=r"[A-Za-zÀ-ÖØ-öø-ÿ]"; _P=r"[A-Za-zÀ-ÖØ-öø-ÿĄĆĘŁŃÓŚŹŻąćęłńóśźż]"; _U=r"[А-Яа-яЁёЄєІіЇїҐґA-Za-z]"
CH={'pl':_P,'sv':_L,'ua':_U,'pt-br':_L,'pt-pt':_L,'id':_L}
W={l:re.compile(c+"+(?:['-]"+c+"+)*") for l,c in CH.items()}
def b(s,l): c=CH[l]; return '(?<!'+c+')(?:'+s+')(?!'+c+')'
def norm(t,l): return t.replace('\r','').replace('’',"'").replace('ʼ',"'").replace('`',"'")
_AB={'pl':r'np|itd|itp|tzn|tj|prof|dr|mgr|inż|ul|al|r|w|ok|godz|nr|art|ust|poz|str|s|św|m\.in|pt|ww|zob|por|wg|red|im|ks|gen|hab',
 'sv':r't\.ex|t\. ?ex|bl\.a|bl\. ?a|dvs|d\.v\.s|kl|ca|nr|osv|m\.m|m\.fl|f\.d|s\.k|resp|st|kap|jfr|prof|dr|sid|ev|inkl|exkl|tel|p\.g\.a|fr\.o\.m|t\.o\.m',
 'ua':r'т|д|ін|ст|р|рр|м|с|грн|тис|млн|млрд|напр|проф|вул|див|ім|гр|кв|обл|п|пп|ч|о|акад|доц|канд|наук|пор|тзв|буд|коп',
 'pt':r'Srs?|Sras?|Dr[as]?|Exmos?|Exmas?|Exa|Ex\.ª|V|Prof|Profa|n|art|arts|p|pág|págs|ex|etc|vol|ed|av|séc|cap|fig|tel|St|D|Ilmo',
 'id':r'dr|drs|prof|ir|hj?|jl|no|dll|dsb|dst|dkk|tgl|hlm|vol|pt|tbk|yth|mr|mrs|st|kh|sdr|a\.n|s\.d|m\.si|s\.h|m\.sc'}
_ABB={l:re.compile(r'(?<!'+CH[l]+r')('+_AB[l[:2]]+r'|\d{1,3}|[A-ZÀ-ÞŁŚŻŹĆА-ЯЄІЇҐ])\.(?=\s*\S)',re.I if l!='sv' else 0) for l in LANGS}
def sents(t,l='pl'):
    t=_ABB[l].sub(lambda m:m[1],t.replace('\r',''))
    return [s for s in re.split(r'(?<=[.!?…])["”»\')]*\s+|\n+',t) if W[l].search(s)]
SHORT={'id':5,'pl':5,'sv':7,'ua':5,'pt-br':7,'pt-pt':7}; LONG={'id':25,'pl':25,'sv':28,'ua':25,'pt-br':30,'pt-pt':30}
_pt=lambda a,z:{'pt-br':a,'pt-pt':z}
BUT={'id':'tapi|tetapi','pl':'ale','sv':'men','ua':'але','pt-br':'mas','pt-pt':'mas'}
BECAUSE={'id':'karena|soalnya|sebab|krn|karna','pl':'bo|ponieważ|gdyż','sv':'eftersom|därför att','ua':'бо|тому що|оскільки','pt-br':'porque|pois','pt-pt':'porque|pois'}
THAT={'pl':'że|który|która|które|których|którego|żeby','ua':'що|який|яка|яке|які|яких|щоб','sv':'som|att'}
I={'id':'saya|aku|gue|gw|gua|sy','pl':'ja','sv':'jag','ua':'я','pt-br':'eu','pt-pt':'eu'}
_LPT='além disso|portanto|contudo|no entanto|entretanto|todavia|ademais|dessa forma|desta forma|desse modo|deste modo|nesse sentido|neste sentido|por conseguinte|em suma|em conclusão|em resumo|por fim|adicionalmente|assim sendo'
LINK={'id':'selain itu|oleh karena itu|oleh sebab itu|dengan demikian|namun|selanjutnya|di samping itu|sementara itu|akan tetapi|secara keseluruhan|kesimpulannya|di sisi lain|lebih lanjut|sebagai kesimpulan|dengan kata lain|akibatnya','pl':'ponadto|jednakże|dlatego też|w związku z tym|co więcej|podsumowując|w rezultacie|dodatkowo|natomiast|niemniej jednak|tym samym|zatem|wobec tego|w konsekwencji|warto zauważyć|z kolei',
 'sv':'dessutom|därför|emellertid|således|vidare|följaktligen|sammanfattningsvis|avslutningsvis|därmed|däremot|dock|i synnerhet|å andra sidan|slutligen|därutöver',
 'ua':"крім того|окрім того|таким чином|отже|однак|проте|водночас|більше того|у підсумку|зокрема|відтак|натомість|у зв'язку з цим|внаслідок цього|на завершення|підсумовуючи",'pt-br':_LPT,'pt-pt':_LPT}
SPOKEN={'id':r'sih|kok|deh|dong|donk|lah|kan|nih|tuh|ya|yah|iya|aja|banget|bgt|udah|udh|gitu|gini|emang|kayak|kyk|cuma|cuman|doang|malah|mah|loh|lho|gak|nggak|enggak|ngga|ga|gk|kalo|pake|gimana|bikin|bakal|wk(?:wk)+\w*|ha(?:ha)+h?','pl':'no|chyba|jakoś|właśnie|w sumie|może|raczej|przecież|po prostu|niby|jeszcze|już|też|akurat|zresztą|w ogóle|generalnie|spoko|dobra|ok|hmm|wiem|sorry|bo|jednak|naprawdę|trochę|nawet',
 'sv':'ju|väl|nog|typ|alltså|liksom|iofs|iaf|iallafall|asså|jo|nja|kanske|faktiskt|egentligen|bara|lite|okej|ok|hmm|tror|nåt|nån|sen|jaja|va|ganska|rätt|visst|precis',
 'ua':"ну|ж|же|ось|от|якось|мабуть|напевно|взагалі|трохи|типу|ок|ага|угу|наче|здається|нормально|блін|таки|хоч|якраз",
 'pt-br':'né|aí|então|tipo|cara|pra|pro|tá|tô|to|ta|acho|mesmo|bem|só|já|daí|ué|beleza|blz|valeu|vlw|pois é|a gente|vc|vcs|tb|eh|sei lá|legal|mano|ok|nossa',
 'pt-pt':'pois|pá|então|tipo|acho|mesmo|bem|só|já|lá|cá|olha|epá|tás|tou|tá|fixe|malta|se calhar|pronto|giro|ya|ok|afinal|aliás|portanto|sei lá|ora|é que'}
_APT=r'fornecer|fornece|habilidades?|capacidade|incluindo|permitindo|lembre-se|crucia(?:l|is)|fundamenta(?:l|is)|essencia(?:l|is)|desafios?|garantir|garantindo|abrangentes?|inovador\w*|significativ\w+|explorar|promover|promovendo|aprimorar|potencializar|otimizar|optimizar|enriquecedor\w*|valios[oa]s?|robust[oa]s?|dinâmic[oa]s?|experiências?|jornada|impactantes?|eficazmente|variedade|equilíbrio'
AI={'id':r'penting untuk|memastikan|pastikan|berbagai|signifikan|optimal|mengoptimalkan|efektif|efisien|menciptakan|pengalaman|tantangan|solusi|inovatif|komprehensif|berkelanjutan|beragam|mendalam|memungkinkan|menjelajahi|berkontribusi|keseimbangan|krusial|esensial|unik|menawarkan|mengatasi|mempromosikan|memberikan|membantu|meningkatkan|kebutuhan|strategi','pl':r'upewnij się|pamiętaj|umożliwia\w*|oferuj\w+|odpowiedni\w*|kluczow\w+|istotn\w+|niezwykle|wyjątkow\w+|zapewni\w+|różnorodn\w+|efektywn\w+|innowacyjn\w+|kompleksow\w+|znacząc\w+|wyzwani\w+|optymaln\w+|optymalizac\w+|niezbędn\w+|wspiera\w*|odgrywa\w*|harmoni\w+|inspiruj\w+|równowag\w+|cenn\w+|doświadczeni\w+',
 'sv':r'avgörande|viktigt|faktorer|uppnå\w*|i åtanke|säkerställa\w*|betydande|omfattande|främja\w*|utmaning\w*|innovativ\w*|unika?t?|effektivt|möjliggör\w*|förbättra\w*|optimera\w*|mångsidig\w*|värdefull\w*|bidra\w*|balans\w*|hållbar\w*|upplevelse\w*|utforska\w*|dynamisk\w*|betona\w*',
 'ua':r"важлив\w+|призвести|призводить|покращ\w+|ключов\w+|забезпеч\w+|ефективн\w+|інноваційн\w+|унікальн\w+|значн\w+|виклик\w*|сприя\w+|різноманітн\w+|необхідн\w+|комплексн\w+|всебічн\w+|оптимальн\w+|оптимізац\w+|гармоні\w+|цінн\w+|досвід\w*|баланс\w*|невід'ємн\w+|надзвичайно",'pt-br':_APT,'pt-pt':_APT}
NODIA={'pl':'sie|ze|juz|tez|zeby|moze|bedzie|jesli|cos|ktos|dziekuje|dzieki|wiec|byc|bylo|wlasnie|mozna|jeszcze raz|zle|rowniez|robic|mam dosc|pozniej','pt':"nao|voce|tambem|entao|ja|so|ate|la|ai|esta|sera|e'|alguem|ninguem|voces|codigo|possivel|configuracao|informacao"}
def ends(S,p): return round(100*sum(bool(re.search(p,s,re.I)) for s in S)/max(1,len(S)),1)
def measure(docs,l):
    D=[norm(d,l) for d in docs]; T='\n'.join(D); S=[s for d in D for s in sents(d,l)]; L=[len(W[l].findall(s)) for s in S]; N=max(1,sum(L)); K=1000/N
    c=lambda p:len(re.findall(p,T,re.I)); r1=lambda p,n=2:round(c(p)*K,n); pct=lambda a,x:round(100*a/x,1) if x else None; bb=lambda s:b(s,l)
    def cb(w): a=c(r',\s+(?:i |a |та |e |och )?'+bb(w)); z=c(CH[l]+r'\s+'+bb(w)); return pct(a,a+z)
    E=[d for d in D if d.strip()]
    r=dict(words=N,sent_mean=round(st.mean(L),1) if L else 0,sent_sd=round(st.pstdev(L),1) if L else 0,short=pct(sum(x<=SHORT[l] for x in L),len(L)),long=pct(sum(x>=LONG[l] for x in L),len(L)),
     comma_1000=r1(',',1),comma_before_but=cb(BUT[l]),comma_before_because=cb(BECAUSE[l]))
    if l in THAT and l!='sv': r['comma_before_that']=cb(THAT[l])
    r.update(linkers_1000=r1(bb(LINK[l])),spoken_1000=r1(bb(SPOKEN[l]),1),ai_words_1000=r1(bb(AI[l])),start_I=ends(S,r'^\W*'+bb(I[l])),
     semicolon_1000=r1(r';(?![-)(DPp*/])'),colon_1000=r1(r':(?=\s)'),dash_1000=r1(r'(?<=\S)[ \t][–—-]\s|(?<=\w)—'),exclam_1000=r1('!'),quest_1000=r1(r'\?'),ellipsis_1000=r1(r'\.\.+|…'),no_end_punct=pct(sum(bool(W[l].search(d.strip()[-1:])) for d in E),len(E)),lower_start=pct(sum(bool(re.match(r'\W*[a-zà-ÿąćęłńóśźżа-яєіїґ]',d)) for d in E),len(E)))
    if l[:2] in NODIA: r['nodia_1000']=r1(bb(NODIA[l[:2]]))
    if l=='sv': r['man_1000']=r1(bb('man')); r['passive_1000']=r1(r'(?<!\w)\w{3,}(?:as|ades|ats|es|des|ts)(?!\w)(?<!mas)(?<!finns)',1)
    if l=='pl': r['passive_1000']=r1(bb(r'został\w*|zostan\w+|jest \w+(?:ny|na|ne|ty|ta|te)|\w{4,}(?:no|to) się')); r['sie_1000']=r1(bb('się|sie'),1)
    if l[:2]=='pt':
        r['voce_1000']=r1(bb('você|vocês|vc|vcs|voce')); r['tu_1000']=r1(bb('tu|te|ti|contigo|teu|tua|teus|tuas')); r['gente_1000']=r1(bb('a gente'))
        g=c(bb(r'(?:est\w+|tô|to|tá|ta|tou|tás|ficar?|fico|ando|anda)')+r' \w+(?:ando|endo|indo)(?!\w)'); a=c(bb(r'(?:est\w+|tô|tá|tou|tás|fic\w+|ando|anda)')+r' a \w+r(?!\w)'); r['gerund']=pct(g,g+a)
    if l=='id':
        g=c(bb('gak|nggak|enggak|ngga|ga|gk|kagak|kaga|engga|ndak')); a=c(bb('tidak|tak|tdk')); r['gak_share']=pct(g,g+a)
        r['shortened_1000']=r1(bb('yg|dgn|utk|tdk|krn|dlm|jg|sdh|blm|bgt|org|dr|pd|sy|spt|tp|dg|bs|sm|kpd|skrg|udh|gk|klo|kl|tsb|lgsg|stlh|trs|jd|dpt|bnyk|emg|knp|gmn|dmn|aj|ak|km')); r['anda_1000']=r1(bb('anda')); r['kamu_1000']=r1(bb('kamu|kau|lu|lo|loe|elo|elu|km'))
        r['passive_1000']=r1(r'(?<![\w-])di(?!a |ri |a\b|ri\b|mana|sini|situ|rinya|am)[a-z]{4,}(?!\w)',1); r['doubled_1000']=r1(r'(?<!\w)(\w{3,})-\1',1); r['english_1000']=r1(bb('the|is|and|of|so|btw|imo|lol|post|thread|by|for|not|in|to|you|it|that|sorry|please|thanks|anyway|literally|basically'),1)
    return r
