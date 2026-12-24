"""Find real human passages on the same topic and level as a piece of text.
usage: python find_examples.py --level academic --text "paragraph" [-n 6] [--source essays] [--lang en-us|en-uk|nl|es|es-la|fr|de|it|tr|hi|ko|ja|pl|sv|ua|id|pt-br|pt-pt|fa|ar-sy|ar-sa|ar-eg]
       python find_examples.py --level everyday --file draft.txt      (runs once per paragraph)
       python find_examples.py --level super_casual --random -n 25
       python find_examples.py --lang ar-eg --level super_casual --arabizi --file draft.txt      (Arabic in Latin letters; the draft may be in either script)"""
import argparse,json,math,os,random,re,sys,unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
LV=['super_casual','everyday','academic','super_formal']
STOP=set("the a an and or but of to in on for with at by from as is are was were be been it its this that these those i you he she we they my your our their me him her us them not no do does did have has had will would can could should may might so if then than there here what which who when how all any some more most very just also about into over out up".split())
STOPNL=set("de het een en of maar want dat die dit deze van in op te ten ter met voor aan bij uit over om door naar tot als dan er is zijn was waren wordt worden werd heeft hebben had ben bent ik je jij u hij ze zij we wij jullie mijn jouw uw haar hun hen hem mij me ons onze niet geen ook nog al wel toch zo heel erg meer veel wat wie waar hoe kan kunnen zou zouden moet moeten gaat gaan zal zullen".split())
NL=RTL=False; EU=AS=''
STOPEU=dict(es="que los las una unos unas por para con sin sobre entre pero porque como mas muy esta este esto esa ese eso estos estas son fue era ser hay han has hemos habia tiene tengo sus les nos mis tus todo toda todos todas otro otra cuando donde quien cual tambien asi solo hasta desde bien aqui ahora puede puedo hacer hace algo nada cada".split(),
 fr="les des une est sont dans par pour sur avec sans mais que qui quoi dont pas plus tres cette ces cet son ses leur leurs notre nos votre vos mon mes ton tes nous vous ils elles elle lui moi toi soi ont ete etre avoir fait faire aussi comme tout tous toute toutes bien peut meme alors donc car quand comment ici cela rien etait avait suis".split(),
 de="der die das den dem des ein eine einen einem einer eines und oder aber wenn weil dass als wie auch nicht noch nur schon sehr mit von vor bei aus nach zum zur fur auf uber unter durch gegen ohne ich wir ihr sie man mich mir dir dich uns euch ihm ihn ihnen sein seine ihre mein dein ist sind war waren wird werden wurde wurden hat habe haben hatte kann konnen muss mussen soll sollte will diese dieser dieses hier dort dann doch mal was wer mehr".split())
STOPE2=dict(id="yang dan di ke dari ini itu untuk dengan pada tidak ada adalah akan atau juga saya aku kamu anda dia kita kami mereka bisa dapat sudah belum telah oleh karena seperti jika kalau tapi tetapi namun dalam sebagai lebih sangat hanya saja lagi masih harus lalu kemudian agar supaya bahwa para kalo gak nggak enggak udah aja sih kok lah kan yah iya mau jadi buat sama banget apa siapa kapan mana bagaimana gimana kenapa mengapa tersebut merupakan secara antara satu setiap semua gue".split(),
 pl="nie sie jest ale jak czy tak tym ten tego tej ktory ktora ktore ktorych zeby aby juz tez dla przez przy pod nad bez jego jej ich moj moja nas nam wam was byl byla bylo byc sa mam masz moze tylko jeszcze bardzo gdy kiedy gdzie kto cos ktos bedzie oraz lub wiec bo".split(),
 sv="och att det som den ett for med var har jag inte till pa av om han hon men sig fran sa kan nar vara vad ska skulle hade man mig dig min din sin mitt ditt vi oss de dem du ni er eller bara ocksa mycket mer nu dar har har vill nagon nagot alla allt mot efter under over blir bli blev finns".split(),
 ua="не що як але або для від при про під над без його її їх мій моя нас нам вам вас був була було бути є це цей ця ці той та так вже ще тільки дуже коли де хто який яка яке які щоб якщо може мене мені тебе тобі все всі він вона вони".split(),
 pt="que nao para com uma por mais dos das como mas foi ele ela tem ser sao seu sua seus suas quando muito nos esta este isso isto ate pela pelo entre era depois sem mesmo aos ter eles elas voce essa esse num numa nem meu minha tambem estou aqui onde quem porque tudo todos ainda pode fazer cada qual sobre".split())
STOPAS=dict(it="che non per con una uno gli del della dei delle dal dalla nel nella sul sulla sono come piu anche questo questa questi quello quella mio mia suo sua loro noi voi lui lei era erano essere avere hai abbiamo hanno perche quando dove chi cosa molto tutto tutti ogni poi gia solo ancora fra tra cui alla alle agli dopo prima cosi".split(),
 tr="bir icin ile ama cok daha gibi kadar olarak olan oldu olur var yok degil ben sen biz siz onlar bunu buna bunun sonra once hem veya diye cunku her hic nasil neden zaman sey mi mu ise ancak de da ki".split(),
 hi="है हैं था थी थे में की का के को से और पर यह वह ये वे ने कि जो तो भी ही नहीं एक इस उस इन उन हो होता होती होते कर करने किया गया गई लिए साथ बहुत कुछ अपने अपनी मैं हम आप तुम मुझे क्या या hai hain hein mein main kya aur nahi nahin mujhe muje bhi tha the thi yeh woh wo ka ki ke ko se me to toh tho par ho kar kiya".split())
STOPRTL=set('و در به از که را رو این آن با برای یک هم تا است بود شد می من ما شما او ها های یا هر اما ولی اگر في من على إلى الى أن ان عن مع هذا هذه التي الذي ما لا هو هي كان كانت قد كل أو او ثم إن لم بين بعد كما ذلك'.split())
def data(*p):
    d=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data',*p)
    return '\\\\?\\'+d if os.name=='nt' and not d.startswith('\\\\') else d  # Windows refuses paths over 260 characters otherwise
ARABIZI=False
_AZ=dict(zip('بتثجحخدذرزسشصضطظعغفقكلمنهةگچپ',['b','t','t','j','7','5','d','d','r','z','s','$','s','d','t','z','3','8','f','2','k','l','m','n','h','','j','$','b']))
STOPAZ=set('l el al il w we wa f fe fi b bl bel m mn men mn ma m$ d da dh hw h hd kd kda n ana nt bs 3l 3n lw lma kl y ya 7 s3'.split())
def skel(w):
    """sound skeleton of a word in Arabic or Latin letters, so that khalas, 5alas and خلاص all meet"""
    if re.search('[\u0600-\u06ff]',w):
        w=re.sub('^(?:وال|بال|لل|ال)(?=.{2})','',w); w=re.sub('(?<=.)[ءئؤأ](?=.)','ق',w); w=''.join(_AZ.get(c,'') for c in w)
    else:
        w=re.sub("^(?:el|al|il)-?(?=[a-z0-9]{3})",'',w.lower().replace('’',"'"))
        for a,b in(("7'",'5'),("'7",'5'),("3'",'8'),("'3",'8'),("9'",'d'),("'9",'d'),("6'",'z'),("'6",'z'),('kh','5'),('gh','8'),('sh','$'),('ch','$'),('dh','d'),('th','t'),('9','s'),('6','t'),('q','2'),('g','j'),('4','$'),('v','f'),('p','b')): w=w.replace(a,b)
        w=re.sub("^2|2$|[aeiouyw']",'',w)
    return re.sub(r'(.)\1+',r'\1',w)
def tok(t):
    if ARABIZI: return [s for s in(skel(w) for w in re.findall("[\u0621-\u064a]+|['’]?[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)*['’]?",t) if not w.isdigit()) if len(s)>1 and s not in STOPAZ]
    if AS[:2] in STOPE2:
        l=AS[:2]; t=t.lower().replace('ł','l'); out=[]
        t=t if l=='ua' else ''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
        for w in re.findall("[а-яєіїґ]+" if l=='ua' else '[a-z]+',re.sub("['’ʼ]",'',t)):
            if w in STOPE2[l] or len(w)<3: continue
            if l=='id':
                w=re.sub('(?:nya|lah|kah|ku|mu)$','',w) if len(w)>5 else w; w=re.sub('^(?:meng|meny|mem|men|me|di|ber|ter|peng|peny|pem|pen|per|pe|se|ke)(?=.{4})','',w); out.append(re.sub('(?<=....)(?:kan|an|i)$','',w)); continue
            out.append(w[:6] if l in('pl','ua') else re.sub('(?<=....)(?:arna|erna|orna|ens|ets|en|et|ar|er|or|na|a|e|s)$' if l=='sv' else '(?<=....)(?:mente|es|as|os|[aeosm])$','',w))
        return out
    if AS in('ko','ja'):  # pairs of characters work without a word splitter
        runs=re.findall('[가-힣]+',t) if AS=='ko' else re.findall('[\u30a1-\u30faー\u3400-\u9fff々]+',t); out=[w.lower() for w in re.findall('[A-Za-z]{3,}',t)]
        for r in runs: out+=[r[i:i+2] for i in range(len(r)-1)] if len(r)>1 else [r] if AS=='ja' else []
        return [x for x in out if x not in('니다','습니','합니','입니','있는','하는','있습','에서','으로','것이','그런','그리','하고')]
    if AS=='hi':
        out=[]
        for w in re.findall('[\u0900-\u0963\u0971-\u097f]+|[a-z]+',t.lower()):
            if w in STOPAS['hi'] or len(w)<3: continue
            out.append(re.sub('(?<=...)(?:ों|ें|ीं|ां|ाओं|ियों|ियाँ|[ािीेोु])$','',w))
        return out
    if AS:
        out=[]
        for w in re.findall('[a-z]+',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('ı','i')) if not unicodedata.combining(c))):
            if w in STOPAS[AS] or len(w)<3: continue
            out.append(w[:5] if AS=='tr' else re.sub('(?<=....)(?:mente|[aeio])$','',w))
        return out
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
    a=argparse.ArgumentParser(); a.add_argument('--level',required=True,choices=LV); a.add_argument('--lang',default='en-us',choices=['en-us','en-uk','en','nl','es','es-la','es-es','fr','de','it','tr','hi','ko','ja','pl','sv','ua','id','pt-br','pt-pt','pt','fa','ar-sy','ar-sa','ar-eg','ar']); a.add_argument('--text'); a.add_argument('--file'); a.add_argument('-n',type=int,default=6); a.add_argument('--source',default=''); a.add_argument('--random',action='store_true'); a.add_argument('--arabizi',action='store_true'); a=a.parse_args()
    a.lang={'en':'en-us','ar':'ar-sy','pt':'pt-br','es-es':'es'}.get(a.lang,a.lang)
    global ARABIZI; ARABIZI=a.arabizi
    if a.arabizi:
        if not a.lang.startswith('ar-') or a.level!='super_casual': sys.exit('--arabizi is for casual Arabic: use it with --lang ar-sy, ar-sa or ar-eg and --level super_casual')
        if not os.path.exists(os.path.join(data(a.lang),'arabizi-1.jsonl')): sys.exit(f'No Arabizi from this region may be shared, so none is bundled. The measured spellings are in references/{a.lang}/arabizi.md. For wording, run this again without --arabizi.')
        a.level='arabizi'
    global NL,RTL,EU,AS; AS=a.lang if a.lang in('it','tr','hi','ko','ja','pl','sv','ua','id','pt-br','pt-pt') else ''; EU=a.lang[:2] if a.lang in('es','es-la','fr','de') else ''; NL=a.lang=='nl'; RTL=a.lang=='fa' or a.lang.startswith('ar')
    def load(l):
        d=data(l); R=[]
        for p in sorted(os.listdir(d)):
            if not(p.startswith(a.level+'-') and p.endswith('.jsonl')): continue
            with open(os.path.join(d,p),encoding='utf8') as f: R+=[json.loads(l) for l in f]
        return R
    B=load(a.lang); own=len(B)
    if a.lang.startswith('ar-') and a.level not in('super_casual','arabizi') and own<500: B+=load('ar')  # a small set is topped up with standard Arabic from other countries
    mine={id(b) for b in B[:own]}; B=[b for b in B if a.source.lower() in b['source'].lower()]
    if not B: sys.exit('no passages match that source')
    show=lambda b:print(f"[{b['source']}; {b['cite']}] {b['text']}\n")
    if a.random:
        first=[b for b in B if id(b) in mine] or B
        for b in random.sample(first,min(a.n,len(first))): show(b)
        return
    t=a.text or (open(a.file,encoding='utf-8-sig').read() if a.file else sys.stdin.read())
    docs=[Counter(tok(b['text'])) for b in B]; L=[sum(d.values()) for d in docs]; av=sum(L)/len(L); df=Counter(w for d in docs for w in d); N=len(B); used=set()
    paras=[x for x in re.split(r'\n\s*\n',t) if len(x.split())>=4 or AS=='ja' and len(x)>=12] or [t]
    for i,q in enumerate(paras):
        qs=set(tok(q)); sc=[]
        for j,d in enumerate(docs):
            s=sum(math.log(1+(N-df[w]+.5)/(df[w]+.5))*d[w]*2.2/(d[w]+1.2*(.25+.75*L[j]/av)) for w in qs if w in d)
            if s and j not in used: sc.append((s*(1 if id(B[j]) in mine else .75),j))
        sc.sort(reverse=True); pick=[]; per=Counter(); cap=max(2,math.ceil(a.n*.6)) if not a.source else a.n
        for s,j in sc:
            if per[B[j]['source']]>=cap: continue
            per[B[j]['source']]+=1; pick.append(j)
            if len(pick)>=a.n: break
        if len(paras)>1: print(f"=== paragraph {i+1}: {q.strip()[:24] if AS=='ja' else ' '.join(q.split()[:9])}...")
        if not pick: print('(nothing close; use --random for general examples)\n')
        for j in pick: used.add(j); show(B[j])
if __name__=='__main__': main()
