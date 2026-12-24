"""Style numbers for Spanish (es for Spain, es-la for Latin America), French (fr) and German (de)."""
import re,statistics as st
W=re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿŒœßñÑ]+(?:-[A-Za-zÀ-ÖØ-öø-ÿŒœß]+)*")
b=lambda s:r"(?<![\wÀ-ÿœŒ'’-])(?:"+s+r")(?![\wÀ-ÿœŒ])"
ABB=re.compile(r"\b(Sr|Sra|Srta|Sres|Dr|Dra|D|Dña|Ud|Uds|Vd|Vds|art|arts|núm|n|pág|págs|p|pp|ej|aprox|etc|EE|UU|M|MM|Mme|Mlle|Mgr|av|cf|ex|env|no|vol|z|B|bzw|ca|usw|Nr|Abs|Art|Hr|Fr|Prof|evtl|ggf|vgl|inkl|bspw|sog|u|a|d|h|i|St|Str|Mio|Mrd|Tel|\d{1,2})\.(?=\s+[\wÀ-ÿ(])|\b(?:z|d|u|i|o)\. ?(?=[A-Za-z]\.)")
def sents(t):
    t=re.sub(r'\b([zZdDuUiIoO])\. ?([BbhHaAdDRrÄä])\.',r'\1\2',t); t=ABB.sub(lambda m:m[0].replace('.',''),t); return [x for x in re.split(r'(?<=[.!?…])["”»’)]*\s+(?=[^a-zà-ÿ]|[a-zà-ÿ])|\n+',t) if W.search(x)]
BUT=dict(es='pero',fr='mais',de='aber'); BECAUSE=dict(es='porque',fr="parce qu(?:e|['’])|car",de='denn')
AND=dict(es='[ye]|o',fr='et|ou',de='und|oder')
I=dict(es='yo',fr="je|j['’]",de='ich')
LINK=dict(es='además|asimismo|por otro lado|por otra parte|en consecuencia|por lo tanto|por tanto|no obstante|sin embargo|en definitiva|en conclusión|en resumen|cabe destacar',
 fr="de plus|en outre|par ailleurs|par conséquent|ainsi|toutefois|cependant|néanmoins|en conclusion|en résumé|en somme|de surcroît",
 de='zudem|darüber hinaus|außerdem|ferner|des weiteren|weiterhin|jedoch|allerdings|folglich|somit|insgesamt|zusammenfassend|abschließend')
PART=dict(es='pues|bueno|vale|venga|vaya|hombre|claro|vamos|oye|mira|o sea|la verdad|de hecho|en plan|creo que|me parece|un poco|bastante|igual|ya|a ver|ni idea|supongo|tío|tía|tio|tia',
 fr="bah|ben|bon|quoi|en fait|du coup|voilà|voila|enfin|hein|bref|ouais|genre|un peu|je pense|je crois|à mon avis|quand même|quand meme|vraiment|juste|plutôt|franchement|perso|d'ailleurs",
 de='ja|doch|mal|halt|eben|schon|einfach|eigentlich|wohl|naja|na ja|eh|irgendwie|ziemlich|vielleicht|glaube ich|ich glaube|ich denke|auch|gerade|ganz|echt')
AI=dict(es='asegúr(?:ate|ese|arse)|desafíos|emocionantes?|explora(?:r|ndo)?|inolvidables?|proporciona(?:r|n|ndo)?|brinda(?:r|n|ndo)?|optimiza(?:r|ndo)?|significativ(?:[oa]s?|amente)|vibrantes?|crucial(?:es)?|esencial(?:es)?|enriquecedor[a]?|valios[oa]s?|innovador[a]?s?|robust[oa]s?|aborda(?:r|ndo)?|integral(?:es)?|enfoque|fomentar?|variedad',
 fr="défis|assurez-vous|offrant|uniques|cruciale?s?|captivante?s?|efficacement|optimiser|explorer|précieu(?:x|ses?)|essentiel(?:le)?s?|variété|renforcer|incontournables?|opportunités|innovante?s?|appropriée?s?|garantir|favoriser|enrichissante?s?|robustes?|significati(?:fs?|ves?|vement)|passionnante?s?",
 de='sicherzustellen|sicherstellen|betonen|betont|herausforderung(?:en)?|vielfältig\\w*|authentisch\\w*|unterstreich\\w*|fördern|fördert|essen[tz]iell\\w*|inspirier\\w*|optimieren|ermöglich(?:t|en)|gewährleisten|wertvoll\\w*|entscheidend\\w*|einzigartig\\w*|faszinierend\\w*|innovativ\\w*|nahtlos\\w*|ganzheitlich\\w*|effektiv\\w*|umfassend\\w*|bereichernd\\w*|bewältigen|vielzahl')
for _d in(BUT,BECAUSE,AND,I,LINK,AI): _d['es-la']=_d['es']
PART['es-la']='pues|bueno|ya|la verdad|o sea|a ver|creo que|me parece|un poco|bastante|igual|nomás|nomas|ahorita|dale|che|pucha|capaz|ni idea|supongo|de hecho|la neta|po|pe|oye|mira|mirá|claro|listo|ta|jaja\\w*|en serio|de una'
def measure(docs,lang):
    T='\n'.join(docs).replace('\r','').replace('’',"'"); S=[s for d in docs for s in sents(d.replace('\r','').replace('’',"'"))]; L=[len(W.findall(s)) for s in S]; N=max(1,sum(L)); K=1000/N; F=re.I
    c=lambda p,f=F:len(re.findall(p,T,f)); pct=lambda a,x:round(100*a/x,1) if x else None; r1=lambda p,n=2,f=F:round(c(p,f)*K,n)
    def before(w): a=c(r',\s+(?:'+w+r')(?![\wÀ-ÿ])'); z=c(r'[\wÀ-ÿ)"»]\s+(?:'+w+r')(?![\wÀ-ÿ])'); return pct(a,a+z)
    st_=lambda w:round(100*sum(bool(re.match(r'[^\wÀ-ÿ]*(?:'+w+r')(?![\wÀ-ÿ])',s,F)) for s in S)/max(1,len(S)),2)
    A=AND[lang]; ox=c(r'\w+, \w+, (?:'+A+r') \w+'); nox=c(r'\w+, \w+ (?:'+A+r') \w+')
    r=dict(words=N,sent_mean=round(st.mean(L),1) if L else 0,sent_sd=round(st.pstdev(L),1) if L else 0,short_le7=pct(sum(x<=7 for x in L),len(L)),long_ge30=pct(sum(x>=30 for x in L),len(L)),
     comma_1000=r1(',',1),comma_before_but=before(BUT[lang]),comma_before_because=before(BECAUSE[lang]),oxford=pct(ox,ox+nox),start_but=st_(BUT[lang]),start_and=st_(dict(es='y',fr='et',de='und')[lang[:2]]),start_I=st_(I[lang]) if lang!='fr' else round(100*sum(bool(re.match(r"[^\wÀ-ÿ]*(?:je\b|j')",s,F)) for s in S)/max(1,len(S)),2),start_linker=st_(LINK[lang]),
     linkers_1000=r1(b(LINK[lang])),particles_1000=r1(b(PART[lang]),1),ai_words_1000=r1(b(AI[lang])),emdash_1000=r1('—'),dash_1000=r1(r'—|\s[–-]\s'),semicolon_1000=r1(';'),colon_1000=r1(r':(?=\s)'),exclam_1000=r1('!'),quest_1000=r1(r'\?'),ellipsis_1000=r1(r'\.\.+|…'),paren_1000=r1(r'\((?=\w)'),
     lower_start=pct(sum(bool(re.match(r'[a-zà-ÿ]',d.strip())) for d in docs),len(docs)),no_end_punct=pct(sum(bool(re.search(r'[\wÀ-ÿ)]$',d.strip())) for d in docs),len(docs)))
    if lang[:2]=='es':
        q=c(r'\?+'); o=c('¿'); e=c('!+'); oe=c('¡'); r.update(open_quest=pct(min(o,q),q),open_exclam=pct(min(oe,e),e),yo_1000=r1(b('yo')),tu=c(b('tú|te|ti|contigo|tu|tus')),usted=c(b('usted|ustedes|ud|vd')),vosotros=c(b('vosotros|vosotras|os|vuestr[oa]s?')))
    if lang=='es-la': r.update(vos_1000=r1(b(r'vos|sos|ten[eé]s|pod[eé]s|quer[eé]s|sab[eé]s|dec[ií]s|and[aá]|fijate|mir[aá]|hac[eé]s')),tu_1000=r1(b('tú|contigo|tienes|puedes|quieres|sabes|eres|dices|haces|estás|estas')),usted_1000=r1(b('usted|ud')),ustedes_1000=r1(b('ustedes|uds')))
    if lang=='fr':
        ne=c(r"\b(?:ne|n')\s?(?:[\w'à-ÿ]+\s+){1,3}?(?:pas|plus|jamais|rien)\b"); al=c(r"\b(?:pas|jamais|rien)\b"); r.update(ne_kept=pct(min(ne,al),al),space_before_mark=pct(c(r'[\wà-ÿ)][ \xa0\u202f][?!]'),c(r'[\wà-ÿ)][ \xa0\u202f]?[?!]')),on_1000=r1(b('on')),nous_1000=r1(b('nous')),tu=c(b("tu|t'|te|toi|ton|ta|tes")),vous=c(b('vous|votre|vos')))
    if lang=='de':
        r.update(comma_before_dass=before('dass|daß'),comma_before_weil=before('weil'))
        r.pop('comma_before_but')
        r.update(passive_1000=r1(b('wird|werden|wurde|wurden|worden')),man_1000=r1(b('man')),du=c(b('du|dich|dir|dein\\w*')),sie=len(re.findall(r'(?<=[a-zäöüß,] )(?:Sie|Ihnen|Ihr(?:e|en|em|er|es)?)\b',T)),apostrophe_1000=r1(r"\b(?:hab|geht|gibt|ist|war|is|gibts|gehts|hats|ich)'s?\b"))
    return r
