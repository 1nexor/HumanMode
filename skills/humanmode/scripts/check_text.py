"""Compare a text with how real people write at a level, and with the original for lost facts.
usage: python check_text.py --level academic --file new.txt [--original old.txt] [--voice my_samples.txt] [--lang nl|fa|ar]
Ranges are the middle 80% of real human ~350-word blocks. Being outside one is a hint, not an error."""
import argparse,json,os,re,sys
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from measure import measure,sents
NAMES=dict(sent_mean='average sentence length',sent_sd='sentence length variation',short_le7='% sentences of 7 words or fewer',long_ge30='% sentences of 30+ words',comma_1000='commas per 1000 words',comma_before_but='% of "but" with a comma before',comma_and_fullclause='% of "and I/he/they.." with a comma before',oxford='% lists with a comma before the last "and"',emdash_1000='dashes per 1000 words',semicolon_1000='semicolons per 1000',colon_1000='colons per 1000',exclam_1000='exclamation marks per 1000',contracted='% contracted (dont/don\'t vs do not)',start_I='% sentences starting with I',start_moreover_etc='% starting Moreover/Furthermore/Additionally',start_this='% starting This/These',tail_ing_1000='", ensuring/highlighting..." endings per 1000',ai_words_1000='"crucial/robust/enhance" type words per 1000')
AI="underscoring showcases showcase delves delving fosters navigating leveraging aligned aligns align aligning foundational nuanced underscores underscore reinforcing reinforces highlights highlighting highlighted broader frameworks ensuring ensures insights shaping consistently thereby lens grounded enabling fostering showcasing delve crucial pivotal navigate interplay mitigate emphasizing enhancing enhances enhance robust notably meaningful collectively fundamentally inherently alongside comprehensive multifaceted intricate seamless landscape tapestry testament leverage realm trajectory".split()
TELLS=[(r"\bnot (?:just|only|merely|simply)\b[^.!?\n]{3,90}?(?:\bbut\b|;|—|, it)",'"not just X but Y"'),(r"\b(?:it|this|that)(?:['’]s| is) not [^.!?\n]{2,60}[.;,—] ?(?:it|this|that)(?:['’]s| is)\b",'"it\'s not X, it\'s Y"'),(r",\s+(?:highlighting|ensuring|allowing|emphasi[sz]ing|underscoring|reflecting|showcasing|demonstrating|fostering|enabling|reinforcing|contributing)\b",'sentence ending in ", -ing ..."'),(r"(?m)^(?:in conclusion|overall|ultimately|in summary|in essence),?",'neat wrap-up opener'),(r"\b(?:plays? an? (?:crucial|vital|key|pivotal|important|significant) role|it is (?:important|worth|crucial) (?:to note|noting)|in today['’]s (?:\w+ ){0,2}world|a testament to|when it comes to|at its core|i hope this (?:email|message) finds you well)\b",'stock phrase'),(r"—",'em dash'),(r"\b(?:here['’]s the thing|the best part\?|the result\?|let that sink in)",'fake-casual hook')]
NAMES_NL=dict(sent_mean='average sentence length',sent_sd='sentence length variation',short_le7='% sentences of 7 words or fewer',long_ge30='% sentences of 30+ words',comma_1000='commas per 1000 words',comma_before_maar='% of "maar" with a comma before',comma_before_omdat='% of "omdat" with a comma before',oxford='% lists with a comma before the last "en"',particles_1000='toch/wel/gewoon/eigenlijk.. per 1000',emdash_1000='long dashes per 1000 words',semicolon_1000='semicolons per 1000',colon_1000='colons per 1000',exclam_1000='exclamation marks per 1000',start_ik='% sentences starting with Ik',start_echter='% starting Echter',start_daarnaast_etc='% starting Daarnaast/Bovendien/Kortom..',start_dit='% starting Dit/Deze',waardoor_1000='", waardoor/waarbij/wat zorgt" per 1000',ai_words_1000='"cruciaal/essentieel/inzicht" words per 1000')
AI_NL=re.compile(r"\b(?:essentie(?:el|ële)|cruciaa?l\w*|waardevol\w*|naadlo\w+|robuuste?|diepgaande?|unieke?|toewijding|creëren|verscheidenheid|significante?|potentieel|omvat\w*|dynami\w+|nauwkeurig\w*|optimaliser\w+|benadrukt|baanbrekend\w*|veelzijdig\w*)\b",re.I)
TELLS_NL=[(r"\b(?:is|gaat|draait|zijn) niet (?:alleen|slechts|zomaar|enkel)\b[^.!?\n]{3,90}?(?:\bmaar\b|;|—|, het)",'"niet alleen X, maar Y"'),(r"\b(?:het|dit|dat) is geen [^.!?\n]{2,60}[.;,—] ?(?:het|dit|dat) is\b",'"het is geen X, het is Y"'),(r",\s+(?:wat (?:zorgt|leidt|bijdraagt|resulteert|benadrukt)|waardoor|waarbij)\b",'sentence tail ", waardoor/wat zorgt voor ..."'),(r"(?m)(?:^|(?<=[.!?] ))echter\b",'sentence starting with "Echter"'),(r"(?m)^(?:kortom|al met al|samenvattend|concluderend|tot slot|uiteindelijk),?",'neat wrap-up opener'),(r"\b(?:speelt? een (?:cruciale|belangrijke|essentiële|sleutel|grote) ?rol|het is (?:belangrijk|essentieel|cruciaal) (?:om|dat)|in de (?:huidige|hedendaagse) (?:\w+ ){0,2}(?:wereld|samenleving|maatschappij)|een breed scala aan|als het gaat om|of het nu gaat om|aarzel (?:dan )?niet om|ik hoop dat (?:deze e-?mail|dit bericht) (?:je|u|jullie)|een testament (?:van|aan))",'stock phrase'),(r"—",'em dash')]
NAMES_RTL=dict(sent_mean='average sentence length',sent_sd='sentence length variation',short_le7='% sentences of 7 words or fewer',long_ge30='% sentences of 30+ words',comma_1000='commas per 1000 words',comma_before_but='% of "but" words with a comma before',semicolon_1000='semicolons per 1000',colon_1000='colons per 1000',emdash_1000='long dashes per 1000 words',exclam_1000='exclamation marks per 1000',linkers_1000='moreover/therefore type words per 1000',spoken_1000='spoken or dialect words per 1000',ai_words_1000='stock AI words per 1000',halfspace_mi='% of mi- verbs with a half-space',start_wa='% sentences starting with wa-')
TELLS_FA=[(r'نه (?:تنها|فقط)[^.!؟\n]{3,90}?بلکه','"not only X but Y"'),(r'نقش (?:بسیار )?(?:مهمی?|کلیدی|حیاتی|بسزایی|اساسی|محوری)|حائز اهمیت|شایان ذکر|در دنیای امروز|از اهمیت (?:بسزایی|ویژه|بالایی)|امیدوارم (?:این|که این) (?:ایمیل|پیام)','stock phrase'),(r'(?m)^(?:در نهایت|در نتیجه|به طور کلی|در پایان|در مجموع)','neat wrap-up opener'),(r'می\u200c?باشد|می\u200c?گردد|گردید|می\u200c?نماید|نمودم','bureaucratic verb (fine only in formal text)'),(r'—','em dash')]
TELLS_AR=[(r'ليس(?:ت)? (?:فقط|مجرد)[^.!؟\n]{3,90}?بل|لا (?:يقتصر|تقتصر)[^.!؟\n]{3,90}?بل','"not only X but Y"'),(r'(?:يلعب|تلعب|يؤدي|تؤدي) دور[اًا]+|(?:من )?الجدير بالذكر|تجدر الإشارة|في عالمنا اليوم|في عصرنا الحالي|آمل أن تصلك','stock phrase'),(r'(?m)^(?:في الختام|وفي الختام|ختام[اًا]+|بشكل عام|باختصار)','neat wrap-up opener'),(r'(?:تم|يتم|قام|قامت|قمت) (?:ب|ال)?\S+','tamma/qama + noun: a direct verb is often better'),(r'—','em dash')]
def data(*p):
    d=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data',*p)
    return '\\\\?\\'+d if os.name=='nt' and not d.startswith('\\\\') else d  # Windows refuses paths over 260 characters otherwise
def rd(p): return open(p,encoding='utf-8-sig').read()
DIG=str.maketrans('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩٫٬','01234567890123456789.,')
def facts(t):
    t=t.translate(DIG)
    num=set(re.findall(r'\d+(?:[.,:/]\d+)*%?',t)); cite=set(re.findall(r'\([^()]*\d{4}[a-z]?[^()]*\)|\[\d+(?:[,\-–]\s*\d+)*\]',t)); q=set(x.strip() for x in re.findall(r'["“«]([^"”»\n]{4,})["”»]',t)); url=set(re.findall(r'https?://\S+|\S+@\S+\.\w+',t))
    nm=set(re.findall(r"(?<=[a-z,;] )[A-Z][A-Za-z'’-]+",t))-{'Ik','U','Uw','I',"I'm","I've","I'll","I'd",'I’m','I’ve'}
    return dict(numbers=num,citations=cite,quotes=q,links=url,names=nm)
def main():
    a=argparse.ArgumentParser(); a.add_argument('--level',required=True,choices=['super_casual','everyday','academic','super_formal']); a.add_argument('--file',required=True); a.add_argument('--lang',default='en',choices=['en','nl','fa','ar']); a.add_argument('--original'); a.add_argument('--voice'); a=a.parse_args(); nl=a.lang=='nl'; global measure,sents,NAMES,TELLS
    if nl: import measure_nl; measure,sents,NAMES,TELLS=measure_nl.measure,measure_nl.sents,NAMES_NL,TELLS_NL
    rtl=a.lang in('fa','ar')
    if rtl: import measure_fa_ar as mf; measure,sents,NAMES,TELLS=(lambda d:mf.measure(d,a.lang)),mf.sents,NAMES_RTL,TELLS_FA if a.lang=='fa' else TELLS_AR
    P=json.load(open(data('profiles.json' if a.lang=='en' else f'profiles_{a.lang}.json')))[a.level]; t=rd(a.file); m=measure([t]); v=measure([rd(a.voice)]) if a.voice else {}
    n=m['words']; print(f"{n} words, {len(sents(t))} sentences"+(' (under 120 words: too short to judge the numbers, so nothing is marked)' if n<120 else ' (short text: take the numbers loosely)' if n<250 else '')+'\n')
    print(f"{'':48}{'yours':>8}{'people':>17}"+('   your voice' if v else ''))
    few={'comma_before_maar':len(re.findall(r'\w,?\s+maar\b',t,re.I)),'comma_before_omdat':len(re.findall(r'\w,?\s+omdat\b',t,re.I)),'oxford':len(re.findall(r'\w+, \w+,? (?:en|of) ',t))} if nl else {'comma_before_but':len(re.findall(mf.b(mf.BUT[a.lang]),t))} if rtl else {'comma_before_but':len(re.findall(r'\w,?\s+but\b',t,re.I)),'oxford':len(re.findall(r'\w+, \w+,? (?:and|or) ',t)),'comma_and_fullclause':len(re.findall(r'\w,?\s+and\s+(?:i|he|she|it|they|we|you)\b',t,re.I))}
    for k,l in NAMES.items():
        if m.get(k) is None or k not in P: continue
        p=P[k]; x=m[k]; hi=max(p['high'],p['avg']*2 if k.endswith('1000') or k.startswith('start') else p['high']); note=''
        if k in few: rng=f"avg {p['avg']:g}"; note=f"  ({few[k]} in the text)"
        else:
            rng=f"{p['low']:g} - {hi:g}"; note='  <- low' if x<p['low'] else '  <- high' if x>hi else ''
            if n<120: note=''
        print(f"{l:48}{x:>8g}{rng:>17}"+(f"{str(v.get(k)):>13}" if v else '')+note)
    if nl:
        je,u=len(re.findall(r'\b(?:je|jij|jou|jouw|jullie)\b',t,re.I)),len(re.findall(r'\b(?:u|uw)\b',t,re.I))
        if je and u: print(f'\nMIXED je ({je}x) and u ({u}x): pick one')
    elif a.lang=='fa':
        to,sh=len(re.findall(mf.b('تو|تورو|بهت|ازت|برات'),t)),len(re.findall(mf.b('شما|شمارو|بهتون|ازتون|براتون'),t))
        if to and sh: print(f'\nBOTH to ({to}x) and shoma ({sh}x): pick one ("تو" can also mean "in")')
    elif not rtl and n<250 and a.level=='super_casual': print('texting habits: u for you %s%%, dropped apostrophes %s%%, no end punctuation %s%%'%(m['u_for_you'],m['apostrophe_dropped'],m['no_end_punct']))
    print('\nphrasing to look at:'); hit=0
    for r,l in TELLS:
        for x in re.finditer(r,t,re.I): hit+=1; s=t[max(0,x.start()-25):x.end()+25].replace('\n',' '); print(f'  {l}: ...{s}...')
    w=[x.lower() for x in AI_NL.findall(t)] if nl else [x for x in re.findall(r'[a-z]+',t.lower()) if x in AI]
    if w: hit+=1; print(f"  words "+('AI overuses in Dutch' if nl else 'that jumped after ChatGPT')+f" ({len(w)}): {', '.join(sorted(set(w)))}")
    tr=len(re.findall(r'\b\w+, (?:\w+ ){1,3}?\w+, (?:and|or|en|of) \w+|\b\w+, \w+,? (?:and|or|en|of) \w+',t))
    if tr*1000/max(n,1)>8 and tr>2: hit+=1; print(f'  {tr} lists of three')
    ps=[len(x.split()) for x in re.split(r'\n\s*\n',t) if len(x.split())>25]
    if len(ps)>3 and (max(ps)-min(ps))<.35*max(ps): hit+=1; print(f'  paragraphs are all about the same size: {ps}')
    if not hit: print('  nothing')
    if a.original:
        o,nw=facts(rd(a.original)),facts(t); low=t.translate(DIG).lower(); ol=rd(a.original).translate(DIG).lower(); print('\ncompared with the original:'); ok=1
        for k in o:
            lost=[x for x in o[k] if x.lower() not in low]; new=[x for x in nw[k] if x.lower() not in ol]
            if lost: ok=0; print(f'  missing {k}: {sorted(lost)}')
            if new: ok=0; print(f'  NEW {k} not in the original: {sorted(new)}')
        if ok: print('  all numbers, names, quotes, citations and links kept')
if __name__=='__main__': main()
