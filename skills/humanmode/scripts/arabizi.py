"""Checks for casual Arabic in Latin letters (Arabizi, Franco). Used by check_text.py when an Arabic text is written that way.
Shares come from real messages from before November 2022; see references/sources.md."""
import re
WORD=re.compile(r"['’]?[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)*['’]?")
NAME={'sy':'Syrian','sa':'Saudi/Gulf','eg':'Egyptian'}
PEOPLE=dict(eg=dict(words=8,nostop=70,nocomma=82),sy=dict(words=8,nostop=66,nocomma=81),sa=dict(words=8,nostop=89,nocomma=91))
ONLY=dict(
 eg=r"3a[iy]?[ey]?z(?:a|een|in)?|3aw?[ei]?z(?:a|een|in)?|ez+ay\w*|iz+ay\w*|de?lwa?2t[iy]|delwa2ty|keda|kda|kida|eih|leih|feen|fein|a[wv][iy]|awe|ma?f[ei]+sh|7aga|7agat|be?ta3(?:t?[iy]|t?ak|t?ik|t?o|t?ha|et\w+)?|bardo|brdo|embare7|kwa?ye?s\w*|geh|gay|g[ei]dan|gedd?an|ma3le+sh|begad|bgd|di|dol|aho|enaharda|elnaharda",
 sy=r"b[aei]?dd?(?:i|e|ak|ek|ik|o|a|na|kon|on|kun|un)|hal+a2|hal2|hl2|hl+a2|he[iy]?k|hayk|kte+r|ktii?r|ktr|mni+7a?|mne+7a?|mnih|yall?i|m[ae]?s[ao]ri|mba?re+7|mberi7|hon|honik|7ada|3am|shu|sho|shou|lak|lek|halla2|la2anno|mshan|hayda|haydi|hayde|chou|chu",
 sa=r"a[bB]gh?a|a[b]3'a|a'3a|ab[iy]|tab[iy]|tabgh?a|yab[iy]|w[ei]?sh|al7ee?n|el7ee?n|al7in|alheen|elheen|hal7een|way[ei]?d|waa+yid|shlon(?:ik|ich|ak|k|kum|ek)|[ckh]+eth[iy]|kitha|hatha|hathi|hathy|hadha|ma?dri|madry|zain|zainah?|sh[ei]?no|shnu|9ij|etha|laish|wain\w*|ba[ck]h?[ei]r|floos|a[gq]dar|agool")
LEB=r"hayda|haydi|hayde|heda|heyda|ch[io]u?|chu|mech|mch|mich"
SHARED=dict(sy=r"mbare7|7ada|lak|lek|shlon\w*|floos",sa=r"7ada|hon|shu|sho|3am|lak|lek",eg=r"7ada|3am|lak|lek|kte*r|floos")  # words two regions share, or that mean something else there
STD=r"sawfa|sa?wfa|ureedu?|u?ridu?|3?'?indama|3ndma|lakin+a?n[iy]|lakinnani|alladhi|allathi|allati|ay[dt]h?an|ghadan|ghadann|la'?3?al+[ai]|la2asaf|lil-?a?2?saf|yumkin(?:u|uni)?|astatee?3u?|astati'?u?|uhibbu|hunaka|limadha|limatha|madha|matha|kayfa|na7nu|nahnu|laysa|laisa|bi(?:sabab|idhn)i?|yawm|sayakoon|mumtann?|u3limuk\w*"
def is_arabizi(t):
    l=len(re.findall('[A-Za-z]',t)); return l>3 and l>2*len(re.findall('[\u0621-\u064a]',t))
def words(t): return [w.replace('’',"'") for w in WORD.findall(re.sub(r'https?://\S+|\S+@\S+\.\w+',' ',t))]
def numbers(t):
    """figures that stand alone; the 3 in 3ashan is a letter"""
    return set(re.findall(r"(?<![\w'’.,:/])\d+(?:[.,:/]\d+)*%?(?![\w'’]|[.,:/]\d)",t))
def check(t,g):
    W=words(t); low=[w.lower() for w in W if not w.isdigit()]; n=len(low); P=PEOPLE[g]
    L=[x.strip() for x in t.split('\n') if x.strip()]; per=sorted(len(words(x)) for x in L) or [0]
    print(f"Arabic in Latin letters (Arabizi), {NAME[g]}: {n} words in {len(L)} message(s)\n")
    print(f"{'':40}{'yours':>8}{'people':>10}")
    print(f"{'words per message, middle one':40}{per[len(per)//2]:>8}{P['words']:>10}")
    print(f"{'% ending without a full stop':40}{100*sum(not x.endswith('.') for x in L)//max(1,len(L)):>8}{P['nostop']:>10}")
    print(f"{'% without any comma':40}{100*sum(',' not in x and '،' not in x for x in L)//max(1,len(L)):>8}{P['nocomma']:>10}")
    hits=0
    def say(*a):
        nonlocal hits; hits+=1; print(*a)
    find=lambda r:sorted({w for w in low if re.fullmatch(r,w)})
    print()
    for o in ONLY:
        w=[] if o==g else [x for x in find(ONLY[o]) if not re.fullmatch(ONLY[g]+'|'+SHARED[g],x)]
        if w: say(f"{NAME[o]} WORDS: {', '.join(w)} (this text should be {NAME[g]} only)")
    if g=='sy' and find(LEB): say(f"LEBANESE: {', '.join(find(LEB))} (Syrians write shu, shi, had/hay, mo or mish)")
    if find(STD): say(f"STANDARD ARABIC in Latin letters: {', '.join(find(STD))} (nobody texts this; use the dialect word)")
    if re.search('[āēīōūḥṣḍṭẓġšžʿʾḏṯḫ]',t,re.I): say('DICTIONARY SIGNS such as ā, ḥ, ʿ: use 3, 7, 2 and plain letters')
    if re.search('[\u0621-\u064a]',t): say('BOTH SCRIPTS: Arabic and Latin letters in one text; pick one, unless the user mixes them')
    # one sound, one spelling
    s=dict(kh=[w for w in low if 'kh' in w],five=[w for w in low if re.search(r"5",w) and re.search('[a-z]',w)],k7=[w for w in low if re.search("7'|'7",w)])
    if sum(bool(x) for x in s.values())>1: say('خ SPELLED TWO WAYS:',', '.join(sorted({w for x in s.values() for w in x})),'(pick kh or 5)')
    s=[[w for w in low if 'gh' in w],[w for w in low if re.search("3'|'3",w)],[w for w in low if '8' in w and 'q8' not in w and re.search('[a-z]',w)]]
    if sum(bool(x) for x in s)>1: say('غ SPELLED TWO WAYS:',', '.join(sorted({w for x in s for w in x})),"(pick one of gh, 8 and 3')")
    if g!='sa':
        w=[x for x in low if re.search('[a-z]',x) and re.search('[96]',x) and not re.fullmatch(r'\d+[a-z]{1,2}',x)]
        if w: say(f"9 or 6 AS A LETTER: {', '.join(sorted(set(w)))} (a Gulf habit; {'Egyptians' if g=='eg' else 'most people in the Levant'} write s and t)")
    if g=='eg' and find(r'\w*j\w*'): say(f"j FOR ج: {', '.join(find(r'\w*j\w*'))} (9 in 10 Egyptians write g; fine in names and English words)")
    if n>=10 and not any(re.search('[a-z]',w) and re.search('[235679]',w) for w in low): say('NO NUMBERS AS LETTERS: nine messages in ten have at least one (3 for ع, 7 for ح, 2 for ء)')
    nv=[w for w in low if len(w)>2 and not re.search('[aeiouy]',w)]
    if n>=12 and len(nv)>.35*n: say(f'MOST VOWELS DROPPED ({len(nv)} of {n} words): hard to read, put some back')
    if not hits: print('nothing to fix in the spelling or the dialect')
