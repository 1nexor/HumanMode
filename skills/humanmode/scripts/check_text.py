"""Compare a text with how real people write at a level, and with the original for lost facts.
usage: python check_text.py --level academic --file new.txt [--original old.txt] [--voice my_samples.txt] [--lang en-us|en-uk|nl|es|es-la|fr|de|it|tr|hi|ko|ja|pl|sv|ua|id|pt-br|pt-pt|fa|ar-sy|ar-sa|ar-eg]
Ranges are the middle 80% of real human ~350-word blocks. Being outside one is a hint, not an error."""
import argparse,json,os,re,sys
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from measure import measure,sents
import arabizi
NAMES=dict(sent_mean='average sentence length',sent_sd='sentence length variation',short_le7='% sentences of 7 words or fewer',long_ge30='% sentences of 30+ words',comma_1000='commas per 1000 words',comma_before_but='% of "but" with a comma before',comma_and_fullclause='% of "and I/he/they.." with a comma before',oxford='% lists with a comma before the last "and"',emdash_1000='dashes per 1000 words',semicolon_1000='semicolons per 1000',colon_1000='colons per 1000',exclam_1000='exclamation marks per 1000',contracted='% contracted (dont/don\'t vs do not)',start_I='% sentences starting with I',start_moreover_etc='% starting Moreover/Furthermore/Additionally',start_this='% starting This/These',tail_ing_1000='", ensuring/highlighting..." endings per 1000',ai_words_1000='"crucial/robust/enhance" type words per 1000')
AI="underscoring showcases showcase delves delving fosters navigating leveraging aligned aligns align aligning foundational nuanced underscores underscore reinforcing reinforces highlights highlighting highlighted broader frameworks ensuring ensures insights shaping consistently thereby lens grounded enabling fostering showcasing delve crucial pivotal navigate interplay mitigate emphasizing enhancing enhances enhance robust notably meaningful collectively fundamentally inherently alongside comprehensive multifaceted intricate seamless landscape tapestry testament leverage realm trajectory".split()
TELLS=[(r"\bnot (?:just|only|merely|simply)\b[^.!?\n]{3,90}?(?:\bbut\b|;|—|, it)",'"not just X but Y"'),(r"\b(?:it|this|that)(?:['’]s| is) not [^.!?\n]{2,60}[.;,—] ?(?:it|this|that)(?:['’]s| is)\b",'"it\'s not X, it\'s Y"'),(r",\s+(?:highlighting|ensuring|allowing|emphasi[sz]ing|underscoring|reflecting|showcasing|demonstrating|fostering|enabling|reinforcing|contributing)\b",'sentence ending in ", -ing ..."'),(r"(?m)^(?:in conclusion|overall|ultimately|in summary|in essence),?",'neat wrap-up opener'),(r"\b(?:plays? an? (?:crucial|vital|key|pivotal|important|significant) role|it is (?:important|worth|crucial) (?:to note|noting)|in today['’]s (?:\w+ ){0,2}world|a testament to|when it comes to|at its core|i hope this (?:email|message) finds you well)\b",'stock phrase'),(r"—",'em dash'),(r"\b(?:here['’]s the thing|the best part\?|the result\?|let that sink in)",'fake-casual hook')]
NAMES_NL=dict(sent_mean='average sentence length',sent_sd='sentence length variation',short_le7='% sentences of 7 words or fewer',long_ge30='% sentences of 30+ words',comma_1000='commas per 1000 words',comma_before_maar='% of "maar" with a comma before',comma_before_omdat='% of "omdat" with a comma before',oxford='% lists with a comma before the last "en"',particles_1000='toch/wel/gewoon/eigenlijk.. per 1000',emdash_1000='long dashes per 1000 words',semicolon_1000='semicolons per 1000',colon_1000='colons per 1000',exclam_1000='exclamation marks per 1000',start_ik='% sentences starting with Ik',start_echter='% starting Echter',start_daarnaast_etc='% starting Daarnaast/Bovendien/Kortom..',start_dit='% starting Dit/Deze',waardoor_1000='", waardoor/waarbij/wat zorgt" per 1000',ai_words_1000='"cruciaal/essentieel/inzicht" words per 1000')
AI_NL=re.compile(r"\b(?:essentie(?:el|ële)|cruciaa?l\w*|waardevol\w*|naadlo\w+|robuuste?|diepgaande?|unieke?|toewijding|creëren|verscheidenheid|significante?|potentieel|omvat\w*|dynami\w+|nauwkeurig\w*|optimaliser\w+|benadrukt|baanbrekend\w*|veelzijdig\w*)\b",re.I)
TELLS_NL=[(r"\b(?:is|gaat|draait|zijn) niet (?:alleen|slechts|zomaar|enkel)\b[^.!?\n]{3,90}?(?:\bmaar\b|;|—|, het)",'"niet alleen X, maar Y"'),(r"\b(?:het|dit|dat) is geen [^.!?\n]{2,60}[.;,—] ?(?:het|dit|dat) is\b",'"het is geen X, het is Y"'),(r",\s+(?:wat (?:zorgt|leidt|bijdraagt|resulteert|benadrukt)|waardoor|waarbij)\b",'sentence tail ", waardoor/wat zorgt voor ..."'),(r"(?m)(?:^|(?<=[.!?] ))echter\b",'sentence starting with "Echter"'),(r"(?m)^(?:kortom|al met al|samenvattend|concluderend|tot slot|uiteindelijk),?",'neat wrap-up opener'),(r"\b(?:speelt? een (?:cruciale|belangrijke|essentiële|sleutel|grote) ?rol|het is (?:belangrijk|essentieel|cruciaal) (?:om|dat)|in de (?:huidige|hedendaagse) (?:\w+ ){0,2}(?:wereld|samenleving|maatschappij)|een breed scala aan|als het gaat om|of het nu gaat om|aarzel (?:dan )?niet om|ik hoop dat (?:deze e-?mail|dit bericht) (?:je|u|jullie)|een testament (?:van|aan))",'stock phrase'),(r"—",'em dash')]
NAMES_RTL=dict(sent_mean='average sentence length',sent_sd='sentence length variation',short_le7='% sentences of 7 words or fewer',long_ge30='% sentences of 30+ words',comma_1000='commas per 1000 words',comma_before_but='% of "but" words with a comma before',semicolon_1000='semicolons per 1000',colon_1000='colons per 1000',emdash_1000='long dashes per 1000 words',exclam_1000='exclamation marks per 1000',linkers_1000='moreover/therefore type words per 1000',spoken_1000='spoken or dialect words per 1000',ai_words_1000='stock AI words per 1000',halfspace_mi='% of mi- verbs with a half-space',start_wa='% sentences starting with wa-')
TELLS_FA=[(r'نه (?:تنها|فقط)[^.!؟\n]{3,90}?بلکه','"not only X but Y"'),(r'نقش (?:بسیار )?(?:مهمی?|کلیدی|حیاتی|بسزایی|اساسی|محوری)|حائز اهمیت|شایان ذکر|در دنیای امروز|از اهمیت (?:بسزایی|ویژه|بالایی)|امیدوارم (?:این|که این) (?:ایمیل|پیام)','stock phrase'),(r'(?m)^(?:در نهایت|در نتیجه|به طور کلی|در پایان|در مجموع)','neat wrap-up opener'),(r'می\u200c?باشد|می\u200c?گردد|گردید|می\u200c?نماید|نمودم','bureaucratic verb (fine only in formal text)'),(r'—','em dash')]
TELLS_AR=[(r'ليس(?:ت)? (?:فقط|مجرد)[^.!؟\n]{3,90}?بل|لا (?:يقتصر|تقتصر)[^.!؟\n]{3,90}?بل','"not only X but Y"'),(r'(?:يلعب|تلعب|يؤدي|تؤدي) دور[اًا]+|(?:من )?الجدير بالذكر|تجدر الإشارة|في عالمنا اليوم|في عصرنا الحالي|آمل أن تصلك','stock phrase'),(r'(?m)^(?:في الختام|وفي الختام|ختام[اًا]+|بشكل عام|باختصار)','neat wrap-up opener'),(r'(?:تم|يتم|قام|قامت|قمت) (?:ب|ال)?\S+','tamma/qama + noun: a direct verb is often better'),(r'—','em dash')]
_E=dict(sent_mean='average sentence length',sent_sd='sentence length variation',short_le7='% sentences of 7 words or fewer',long_ge30='% sentences of 30+ words',comma_1000='commas per 1000 words')
_Z=dict(oxford='% lists with a comma before the last "and"',particles_1000='small spoken words per 1000',linkers_1000='moreover/therefore type words per 1000',start_linker='% sentences starting with such a word',start_I='% sentences starting with I',semicolon_1000='semicolons per 1000',colon_1000='colons per 1000',dash_1000='dashes per 1000 words',exclam_1000='exclamation marks per 1000',ai_words_1000='stock AI words per 1000')
NAMES_EU=dict(es=dict(_E,comma_before_but='% of "pero" with a comma before',comma_before_because='% of "porque" with a comma before',**_Z),
 fr=dict(_E,comma_before_but='% of "mais" with a comma before',comma_before_because='% of "parce que/car" with a comma before',ne_kept='% of pas/jamais/rien with "ne"',on_1000='"on" per 1000 words',**_Z),
 de=dict(_E,comma_before_dass='% of "dass" with a comma before',comma_before_weil='% of "weil" with a comma before',passive_1000='wird/wurde/werden per 1000',man_1000='"man" per 1000 words',**_Z))
TELLS_EU=dict(
 es=[(r'\bno (?:solo|sólo|solamente|únicamente)\b[^.!?\n]{3,90}?\bsino\b','"no solo X, sino Y"'),(r'\bno (?:es|se trata de) [^.!?\n]{2,60}[.;,—] ?(?:es|se trata de)\b','"no es X, es Y"'),(r',\s+(?:garantizando|asegurando|permitiendo|destacando|subrayando|fomentando|contribuyendo|reflejando|demostrando|mejorando)\b','sentence tail ", garantizando ..."'),(r'(?m)^(?:en conclusión|en resumen|en definitiva|en última instancia|en general),?','neat wrap-up opener'),(r'\b(?:(?:juega|desempeña)n? un papel|es (?:importante|esencial|fundamental|crucial) (?:tener en cuenta|destacar|recordar|señalar)|en el mundo (?:actual|de hoy)|una amplia (?:gama|variedad) de|una variedad de|no dud(?:es|e) en|espero que (?:este|esta) (?:mensaje|correo|carta)|un testimonio de|agradecería enormemente|me dirijo a (?:usted|ustedes) en relación con|asegúr(?:ate|ese) de)','stock phrase'),(r'—(?=\s)','em dash')],
 fr=[(r"\bnon seulement\b[^.!?\n]{3,90}?\bmais\b",'"non seulement X, mais Y"'),(r"\bce n['’]est pas [^.!?\n]{2,60}[.;,—] ?c['’]est\b",'"ce n\'est pas X, c\'est Y"'),(r',\s+(?:garantissant|assurant|permettant|soulignant|favorisant|contribuant|renforçant|offrant|reflétant|démontrant)\b','sentence tail ", permettant ..."'),(r'(?m)^(?:en conclusion|en résumé|en somme|en définitive|en fin de compte),?','neat wrap-up opener'),(r"\b(?:jou(?:e|ent|er) un rôle|il est (?:important|essentiel|crucial|recommandé) d[e'’]|dans le monde (?:actuel|d['’]aujourd['’]hui)|une (?:large|vaste) gamme de|une variété de|n['’]hésite[zs]? pas|j['’]espère que (?:ce|cette) (?:message|mail|e-mail|lettre)|un témoignage d[e'’]|je vous serais (?:très )?reconnaissante? de bien vouloir|je me permets de vous contacter|assurez-vous|voici quelques)",'stock phrase'),(r'—(?=\s)','em dash')],
 de=[(r'\bnicht nur\b[^.!?\n]{3,90}?\bsondern\b','"nicht nur X, sondern Y"'),(r'\b(?:es|das|dies) ist kein\w* [^.!?\n]{2,60}[.;,—] ?(?:es|das|dies) ist\b','"es ist kein X, es ist Y"'),(r',\s+(?:was (?:zu|dazu|die|den)\b|wodurch\b|um sicherzustellen)','sentence tail ", wodurch / um sicherzustellen ..."'),(r'(?m)^(?:zusammenfassend|insgesamt|abschließend|letztendlich|alles in allem)\b','neat wrap-up opener'),(r'\b(?:spiel(?:t|en) eine (?:\w+ )?rolle|es ist (?:wichtig|entscheidend|essenziell)|in der heutigen (?:\w+ )?(?:welt|zeit|gesellschaft)|eine (?:vielzahl|breite palette) (?:von|an)|zögern sie nicht|ich hoffe,? (?:dass )?diese|ein zeugnis (?:von|für)|ich wäre ihnen sehr verbunden|ich wende mich an sie bezüglich|stellen sie sicher|hier sind einige)','stock phrase'),(r'—','em dash')])
ADDR=dict(es=("tú",r"\b(?:tú|te|ti|contigo|tus?|tuy[oa]s?|puedes|tienes|quieres|podrías|estás|eres)\b","usted",r"\b(?:usted|ustedes|uds?|vds?)\b",'pick one'),
 fr=("tu",r"\b(?:tu|te|toi|ton|ta|tes)\b|\bt['’]","vous",r"\b(?:vous|votre|vos)\b",'pick one, unless "vous" means several people'),
 de=("du",r"\b(?:du|dich|dir|dein\w*)\b","Sie",r"(?-i:(?<=[a-zäöüß,] )(?:Sie|Ihnen|Ihr(?:e|en|em|er|es)?)\b)",'pick one'))
ADDR['es-la']=("tú",r"\b(?:tú|contigo|tienes|puedes|quieres|podrías|eres|sabes)\b","usted",r"\b(?:usted|ud)\b",'pick one ("ustedes" for several people is fine with both)')
LANGNAME={'es':'Spanish','fr':'French','de':'German','es-la':'Spanish'}; NAMES_EU['es-la']=NAMES_EU['es']; TELLS_EU['es-la']=TELLS_EU['es']
ES_ONLY={'es-la':r"vosotr[oa]s|os|vuestr[oa]s?|sois|\w{2,}(?:áis|(?<!is)éis)|ordenador(?:es)?|(?<=el )móvil|(?<=mi )móvil|(?<=un )móvil|(?<=tu )móvil|(?<=su )móvil|móviles(?= de)|coge[rn]?|cojo|cogí|cogió|cogido|cogiendo|zumos?|patatas?|aparcar|aparcad[oa]|aparcamiento|mola|guay|(?<!\w )vale(?=[,.!]| *$)",
 'es':r"vos|tenés|podés|querés|sabés|(?<=el )celular|(?<=mi )celular|(?<=un )celular|(?<=tu )celular|(?<=su )celular|celulares|computadoras?|ahorita|nomás|chévere|laburo|platicar"}
def hispanic(t,l):
    """words from the other side of the Atlantic, and vos next to tú"""
    w=sorted({x.lower() for x in re.findall(r'(?<![\wÀ-ÿ])(?:'+ES_ONLY[l]+r')(?![\wÀ-ÿ])',t,re.I|re.M) if x.lower() not in('dieciséis','veintiséis')})
    if w: print(f"\n{'WORDS FROM SPAIN' if l=='es-la' else 'LATIN AMERICAN WORDS'}: {', '.join(w)} (this text should be from {'Latin America' if l=='es-la' else 'Spain'}; leave names, titles and quotes alone)")
    if l=='es-la':
        x,y=(len(re.findall(r'\b(?:'+p+r')\b',t,re.I)) for p in('vos|sos|tenés|podés|querés|sabés|hacés|decís','tú|contigo|tienes|puedes|quieres|eres|sabes|haces|dices'))
        if x and y: print(f'\nMIXED vos ({x}x) and tú ({y}x): pick the one the user writes (some people in Uruguay really mix them)')
ASNAME=dict(it='Italian',tr='Turkish',hi='Hindi',ko='Korean',ja='Japanese')
E2NAME={'pl':'Polish','sv':'Swedish','ua':'Ukrainian','pt-br':'Portuguese','pt-pt':'Portuguese','id':'Indonesian'}; ASNAME.update(E2NAME)
def mod(l):
    if l in E2NAME: import measure_e2 as m
    else: import measure_as as m
    return m
def names_e2(l):
    from measure_e2 import SHORT,LONG,BUT
    d=dict(sent_mean='average sentence length',sent_sd='sentence length variation',short=f'% sentences of {SHORT[l]} words or fewer',long=f'% sentences of {LONG[l]}+ words',comma_1000='commas per 1000 words',comma_before_but=f'% of "{BUT[l]}" with a comma before')
    bec={'id':'karena/soalnya','pl':'bo/ponieważ','sv':'eftersom','ua':'бо/тому що','pt-br':'porque/pois','pt-pt':'porque/pois'}[l]; d['comma_before_because']=f'% of "{bec}" with a comma before'
    if l in('pl','ua'): d['comma_before_that']='% of "'+{'pl':'że/który/żeby','ua':'що/який/щоб'}[l]+'" with a comma before'
    d.update(spoken_1000='small spoken words per 1000',linkers_1000='moreover/therefore type words per 1000',start_I='% sentences starting with I',semicolon_1000='semicolons per 1000',colon_1000='colons per 1000',dash_1000='dashes per 1000 words',exclam_1000='exclamation marks per 1000',quest_1000='question marks per 1000',ellipsis_1000='... per 1000',ai_words_1000='stock AI words per 1000')
    if l=='sv': d.update(man_1000='"man" per 1000 words')
    if l[:2]=='pt': d.update(gente_1000='"a gente" per 1000 words')
    if l=='id': d.update(gak_share='% gak/nggak/ga of all "not"',shortened_1000='yg/dgn/utk type short forms per 1000')
    d.update(no_end_punct='% messages without end punctuation',lower_start='% messages starting lowercase')
    return d
def names_as(l):
    if l in E2NAME: return names_e2(l)
    from measure_as import SHORT,LONG
    u='characters' if l=='ja' else 'words'; k='1000 '+u
    d=dict(sent_mean='average sentence length'+(' (characters)' if l=='ja' else ''),sent_sd='sentence length variation',short=f'% sentences of {SHORT[l]} {u} or fewer',long=f'% sentences of {LONG[l]}+ {u}',comma_1000='commas per '+k)
    d.update(dict(it=dict(comma_before_but='% of "ma/però" with a comma before',comma_before_because='% of "perché" with a comma before',subj_verbs_1000='sia/abbia/fosse per 1000 words',start_I='% sentences starting with Io'),
     tr=dict(comma_before_but='% of "ama/fakat/ancak" with a comma before',dir_end='% sentences ending in -dir',yor_1000='-yor verbs per 1000 words',start_I='% sentences starting with ben'),
     hi=dict(danda='% of full stops written as ।',passive_1000='gaya/jata forms per 1000 words'),
     ko=dict(yo_end='% sentences ending in -yo',nida_end='% sentences ending in -nida/-nikka',plain_end='% sentences ending in plain -da',laugh_1000='ㅋㅋ ㅎㅎ ㅠㅠ per 1000 words',i_1000='"I" words per 1000'),
     ja=dict(desumasu='% sentences ending in desu/masu',dearu='% sentences ending in de aru',noun_end='% sentences ending in a noun',i_1000='"I" words per 1000 characters'))[l])
    d.update(spoken_1000='small spoken words per 1000',linkers_1000='moreover/therefore type words per 1000',semicolon_1000='semicolons per 1000',colon_1000='colons per 1000',emdash_1000='long dashes per 1000',exclam_1000='exclamation marks per 1000',quest_1000='question marks per 1000',ellipsis_1000='... per 1000',ai_words_1000='stock AI words per 1000')
    return d
TELLS_AS=dict(
 it=[(r'\bnon (?:solo|soltanto|è solo)\b[^.!?\n]{3,90}?\bma\b','"non solo X, ma Y"'),(r',\s+(?:garantendo|assicurando|permettendo|consentendo|sottolineando|evidenziando|contribuendo|favorendo|offrendo|riflettendo)\b','sentence tail ", garantendo ..."'),(r'(?m)^(?:in conclusione|in sintesi|in definitiva|in ultima analisi|in generale),?','neat wrap-up opener'),(r"\b(?:(?:svolg|gioc)\w+ un ruolo|è (?:importante|fondamentale|essenziale|cruciale) (?:notare|ricordare|sottolineare|tenere|considerare)|nel mondo (?:di oggi|odierno)|un['’]?a? ?(?:vasta |ampia )?(?:gamma|varietà) di|non esit(?:are|i|ate) a|spero che quest[ao] (?:mail|e-?mail|messaggio|lettera)|assicura(?:ti|tevi|rsi) (?:di|che)|una testimonianza di|ecco alcuni)",'stock phrase'),(r'—','em dash')],
 tr=[(r'\b(?:sadece|yalnızca)\b[^.!?\n]{3,90}?\bdeğil,? (?:aynı zamanda|ayrıca)','"sadece X değil, aynı zamanda Y"'),(r'(?m)^(?:sonuç olarak|özetle|özetlemek gerekirse|genel olarak|kısacası)\b','neat wrap-up opener'),(r'\b(?:önemli bir rol oyna\w*|günümüz dünyasında|unutmamak (?:gerekir|önemlidir)|geniş bir yelpaze\w*|umarım bu (?:e-?posta|mesaj|mail)\w*|çekinmeyin|tereddüt etmeyin|etkili bir şekilde|yardımcı ol(?:ur|acaktır)|olduğunu belirtmek önemlidir)','stock phrase'),(r'—','em dash')],
 hi=[(r'(?:न केवल|न सिर्फ|न सिर्फ़|केवल|सिर्फ)[^।.!?\n]{3,90}?बल्कि','"not only X but Y"'),(r'(?m)^(?:निष्कर्षतः|निष्कर्ष के तौर पर|अंततः|संक्षेप में|कुल मिलाकर)','neat wrap-up opener'),(r'(?:महत्वपूर्ण|अहम) भूमिका निभा\S*|आज के (?:\S+ )?(?:युग|दौर|समय) में|ध्यान (?:रखना|देना) (?:महत्वपूर्ण|आवश्यक|ज़रूरी)|(?:आशा|उम्मीद) है कि (?:यह|आप) (?:ईमेल|संदेश|पत्र|कुशल)|विस्तृत श्रृंखला|संकोच न करें','stock phrase'),(r'—','em dash')],
 ko=[(r'뿐(?:만)? 아니라','"not only X but Y"'),(r'(?m)^(?:결론적으로|요약하자면|요약하면|종합적으로|종합하면|마지막으로)','neat wrap-up opener'),(r'중요한 역할을|중 하나(?:입니다|이다)|(?:이|가|것이) 중요합니다|도움이 되(?:기를|길|었기를|셨기를) 바랍니다|오늘날의? |주저하지 (?:말고|마시고|마세요)|효과적으로|다양한 [가-힣]+(?:을|를) 제공','stock phrase'),(r'(?<=\S)(?:을|를) 통해','translated-sounding "through": often a plain verb is better'),(r'—','em dash')],
 ja=[(r'だけで(?:は)?なく','"not only X but Y"'),(r'(?m)^(?:結論として|まとめると|総じて|要約すると)','neat wrap-up opener'),(r'重要な役割を(?:果た|担)\S{0,3}|現代社会において|と言えるでしょう|ではないでしょうか|幅広い|多種多様な|お気軽に|ことが重要です|をサポートします','stock phrase'),(r'することができ','"suru koto ga dekiru": dekiru alone is usually enough'),(r'—','em dash')])
TELLS_AS['id']=[(r'\b(?:tidak|bukan) (?:hanya|sekadar|sekedar|cuma)\b[^.!?\n]{3,90}?\b(?:tetapi|tapi|namun|melainkan)(?: juga)?\b','"tidak hanya X, tetapi juga Y"'),(r'\b(?:ini|itu) bukan [^.!?\n]{2,60}[.;,—] ?(?:ini|itu|tapi|tetapi) adalah\b','"bukan X, ini adalah Y"'),(r',\s+(?:memastikan|menciptakan|memungkinkan|menjadikan(?:nya)?|menunjukkan|mencerminkan|memberikan|menawarkan|menyoroti)\b','sentence tail ", memastikan ..."'),(r'(?m)^(?:kesimpulannya|sebagai kesimpulan|secara keseluruhan|pada akhirnya|singkatnya|dengan demikian),?','neat wrap-up opener'),(r'\b(?:(?:me(?:mainkan|megang)|ber)peran (?:yang )?(?:sangat )?(?:penting|krusial|kunci)|memainkan peran\w*|penting untuk (?:diingat|dicatat|diperhatikan|memastikan|memahami)|di dunia (?:yang serba|modern|saat ini)|jangan ragu untuk|semoga (?:email|pesan|surat) ini|berikut (?:adalah|ini) beberapa|dengan senang hati|secara (?:efektif|signifikan|efisien)|pastikan untuk)','stock phrase'),(r'—','em dash')]
_PTT=[(r'\bnão (?:só|apenas|somente|é apenas|é só|se trata apenas)\b[^.!?\n]{3,90}?\b(?:mas|como)\b','"não só X, mas Y"'),(r',\s+(?:garantindo|permitindo|proporcionando|promovendo|contribuindo|destacando|ressaltando|refletindo|oferecendo|tornando)\b','sentence tail ", garantindo ..."'),(r'(?m)^(?:em resumo|em suma|em conclusão|em síntese|em última análise|concluindo|no geral),?','neat wrap-up opener'),(r'\b(?:desempenha\w* um papel|é (?:importante|fundamental|essencial|crucial) (?:lembrar|notar|ressaltar|destacar|considerar|salientar)|no mundo (?:de hoje|atual|moderno)|uma (?:ampla |vasta )?(?:gama|variedade) de|não hesite|espero que (?:este|esta|esse|essa) (?:e-?mail|mensagem)|lembre-se de que|esteja à vontade)','stock phrase'),(r'—','em dash')]
TELLS_AS.update({
 'pl':[(r'\bnie tylko\b[^.!?\n]{3,90}?\b(?:ale (?:także|również|też|i)|lecz)\b','"nie tylko X, ale także Y"'),(r',\s+(?:zapewniając|umożliwiając|podkreślając|przyczyniając|wspierając|pozwalając|oferując|gwarantując)\b','sentence tail ", zapewniając ..."'),(r'(?m)^(?:podsumowując|w podsumowaniu|reasumując|ogólnie rzecz biorąc|ostatecznie),?','neat wrap-up opener'),(r'\b(?:odgrywa\w* (?:\w+ )?rolę|ważne jest,? (?:aby|żeby|by)|warto (?:zauważyć|pamiętać|podkreślić)|w dzisiejszym świecie|w dzisiejszych czasach|szeroką gamę|szeroki zakres|mam nadzieję, że (?:ten|ta|to) (?:mail|e-?mail|wiadomość)|nie wahaj się|prosimy nie wahać|upewnij się)','stock phrase'),(r'—','em dash (Polish uses – with spaces, and rarely)')],
 'sv':[(r'\binte (?:bara|enbart|endast)\b[^.!?\n]{3,90}?\b(?:utan|men) (?:också|även)','"inte bara X, utan också Y"'),(r',\s+vilket (?:gör|bidrar|leder|säkerställer|möjliggör|skapar)\b','sentence tail ", vilket gör ..."'),(r'(?m)^(?:sammanfattningsvis|avslutningsvis|slutligen|i slutändan),?','neat wrap-up opener'),(r'\b(?:spelar en (?:viktig|avgörande|central|nyckel)\w*\s?roll|det är viktigt att (?:komma ihåg|notera|tänka på)|i dagens (?:samhälle|värld)|ett brett utbud|en mängd olika|jag hoppas att detta (?:mejl|meddelande)|tveka inte|se till att)','stock phrase'),(r'—','em dash (Swedish uses –, and rarely)')],
 'ua':[(r'(?<!\w)не (?:тільки|лише)(?!\w)[^.!?\n]{3,90}?(?<!\w)(?:а й|але й|а також|але і|а і)(?!\w)','"не лише X, а й Y"'),(r',\s+(?:забезпечуючи|сприяючи|підкреслюючи|дозволяючи|створюючи|роблячи)(?!\w)','sentence tail ", забезпечуючи ..."'),(r'(?m)^(?:отже|таким чином|підсумовуючи|на завершення|загалом|у підсумку)(?!\w)','neat wrap-up opener'),(r'(?<!\w)(?:відігра\w+ (?:\w+ )?роль|важливо (?:зазначити|пам[’\'ʼ]ятати|розуміти|враховувати)|у сучасному світі|широкий спектр|може призвести до|сподіваюс[ья],? що цей лист|не вагайтеся|варто зазначити)','stock phrase')],
 'pt-br':_PTT,'pt-pt':_PTT})
HI_ADDR=(('तू/tu',r'तू|तुझे|तुझको|तेर[ाेी]|(?:tujhe|tujhko|ter[aei])'),('तुम/tum',r'तुम|तुम्हें|तुमको|तुमने|तुम्हार[ाेी]|(?:tum|tumhe|tumko|tumne|tumhar[aei])'),('आप/aap',r'(?<!अपने )(?:आप|आपको|आपने|आपसे|आपक[ाेी])|(?:aap|aapko|aapne|aapse|aapk[aei])'))
PT_ONLY={  # words that give one country away; words both sides use in another sense are left out
 'br':r"você|ônibus|trem|trens|celular(?:es)?|banheiros?|café da manhã|usuári[oa]s?|time|equipes?|registros?|contatos?|de fato|o fato de|planejamento|planejar|gerenciar|geladeira|aluguel|sorvetes?|açougue|xícaras?|esportes?|bilhões|bilhão|né|a gente|tô|que legal|muito legal|galera|valeu|blz|vc|vcs|aterriss\w+|carteira de identidade|carteira de motorista|conosco|\w*[êô][nm][aeiou]\w*|est(?:á|ou|ão|ava|avam|amos|ive|eve) \w+(?:ando|endo|indo)",
 'pt':r"autocarros?|comboios?|telemóve(?:l|is)|ecrãs?|casas? de banho|pequeno-almoço|utilizador(?:es|a|as)?|ficheiros?|factos?|equipas?|registos?|contactos?|connosco|desportos?|talho|chávenas?|fixe|malta|se calhar|epá|tás|tou|planeamento|planear|mil milhões|cartão de cidadão|\w*[éó][nm][aeiou]\w*(?<!s)|est(?:á|ou|ão|ava|avam|amos|ás|ive|eve) a (?!par\b|mar\b|bar\b|lugar\b)\w+[aei]r"}
def lusophone(t,l,level):
    """words from the other side of the Atlantic, and old next to new spelling"""
    ma=mod(l); o='pt' if l=='pt-br' else 'br'; keep='né|a gente' if l=='pt-pt' and level=='super_casual' else '$^'
    w=sorted({x.lower() for x in re.findall(ma.b(PT_ONLY[o],l),t,re.I) if not re.fullmatch(keep+r'|sóni\w*|móni\w*|antóni\w*|mónic\w*|antôni\w*|mônic\w*|jerónim\w*|jerônim\w*|também|ném|\w+ém',x.lower())})
    if w: print(f"\n{'PORTUGAL' if o=='pt' else 'BRAZILIAN'} WORDS: {', '.join(w)} (this text should be from {'Brazil' if o=='pt' else 'Portugal'}; leave names, titles and quotes alone)")
    if l=='pt-pt':
        a={x.lower() for x in re.findall(r'\b(?:actua\w+|acç\w+|direcç\w+|projecto\w*|objecto\w*|óptim\w+|activ\w+|efectiv\w+|respectiv\w+|objectiv\w+)',t,re.I)}; z={x.lower() for x in re.findall(r'\b(?:atual\w*|aç(?:ão|ões)|direç\w+|projeto\w*|objeto\w*|ótim\w+|ativ\w+|efetiv\w+|respetiv\w+|objetiv\w+)',t,re.I)}
        if a and z: print(f"\nMIXED old spelling ({', '.join(sorted(a)[:4])}) and new ({', '.join(sorted(z)[:4])}): pick one")
def address_as(t,l,level):
    ma=mod(l); c=lambda p,f=re.I:len(re.findall(ma.b(p,l),t,f))
    if l=='id':
        x,y=c('kamu|lu|loe|elo|elu'),c('anda')
        if x and y: print(f'\nMIXED kamu/lu ({x}x) and Anda ({y}x): pick one')
        x,y=c('gue|gw|gua'),c('saya')
        if x and y: print(f'\nMIXED gue/gw ({x}x) and saya ({y}x): pick one')
        w=sorted({x.lower() for x in re.findall(ma.b('gak|nggak|enggak|ngga|ga|gk|udah|udh|aja|kalo|banget|bgt|sih|deh|dong|gue|gw|kayak|gimana|bikin|cuma|yg|dgn|utk|tdk|krn',l),t,re.I)}) if level in('academic','super_formal') else []
        if w: print(f"\nSPOKEN WORDS: {', '.join(w)} (too casual for this level, unless quoted)")
    if l=='pl':
        x,y=c('ty|cię|ciebie|tobie|twój|twoj[aeią]|twojej|twojego|masz|możesz|chcesz|jesteś|wiesz|robisz|będziesz'),c('pan|pani|panu|pana|panią|panem|państwo|państwa|państwu')
        if x and y: print(f'\nMIXED ty ({x}x) and Pan/Pani/Państwo ({y}x): pick one, unless you mention a gentleman or lady')
    if l=='sv':
        x,y=c('du|dig|dej|din|ditt|dina'),c('ni|er|ert|era')
        if x and y: print(f'\nMIXED du ({x}x) and ni ({y}x): fine if "ni" means several people, otherwise du')
    if l=='ua':
        x,y=c('ти|тебе|тобі|тобою|твій|твоя|твоє|твої|твого|твою|твоїх'),c('ви|вас|вам|вами|ваш|ваша|ваше|ваші|вашого|вашу|вашої|ваших')
        if x and y: print(f'\nMIXED ти ({x}x) and ви ({y}x): pick one, unless "ви" means several people')
        if len(re.findall('[ыэъё]',t,re.I)): print('\nRUSSIAN LETTERS (ы э ъ ё) in the text: check those words')
    if l=='pt-br' and level!='super_casual':
        x,y,z=c('você|vocês'),c('tu|contigo|teu|tua|teus|tuas'),c('(?:o|a|ao|à|do|da|pelo|pela) senhora?')
        if x and y: print(f'\nMIXED você ({x}x) and tu/teu ({y}x): common in speech, but pick one here')
        if x and z: print(f'\nMIXED você ({x}x) and o senhor/a senhora ({z}x): pick one')
    if l=='pt-pt':
        x,y=c('tu|te|ti|contigo|teu|tua|teus|tuas|podes|tens|queres|sabes|estás|vais|deves'),c('você|(?:o|a|ao|à|do|da|pelo|pela) senhora?|consigo|poderia|queira')
        if x and y: print(f'\nMIXED tu ({x}x) and the polite form ({y}x): pick one')
    if l[:2]=='pt': lusophone(t,l,level)
    if l=='it':
        x,y=c("tu|ti|te|tuo|tua|tuoi|tue|puoi|vuoi|devi"),len(re.findall(r'(?<=[a-zà-ù,;] )(?:Lei|Le|Suo|Sua|Suoi|Sue|La (?:prego|ringrazio|saluto|informo|contatto))\b',t))
        if x and y: print(f'\nMIXED tu ({x}x) and Lei ({y}x): pick one')
    if l=='tr':
        x,y=c('sen|sana|seni|senin|sende|senden|seninle'),c('siz|size|sizi|sizin|sizde|sizden|sizinle')
        if x and y: print(f'\nMIXED sen ({x}x) and siz ({y}x): pick one, unless "siz" means several people')
    if l=='hi':
        f=[(n,c(p)) for n,p in HI_ADDR]; f=[z for z in f if z[1]]
        if len(f)>1: print('\nMIXED '+' and '.join(f'{n} ({k}x)' for n,k in f)+': pick one, and match the verb to it')
    if l in('ko','ja'):
        S=[re.sub(r'[\s.!?…。！？~～ㅋㅎㅠㅜ^)\]」』"”wｗ笑]+$','',s) for s in ma.sents(t,l)]
        if l=='ko': pol=[s for s in S if re.search('(?:요|니다|니까|시오|죠|네|예)$',s)]; pl=[s for s in S if re.search('(?<!니)다$|(?:[었았했]어|이야|거야|해|줘|봐|할게|갈게|자|냐|지)$',s)]; n=('polite (-yo/-nida)','plain (-da or banmal)')
        else: pol=[s for s in S if re.search('(?:です|ます|ました|ません|でした|でしょう|ください|下さい|ましょう|ございます)(?:よね|ね|よ|か|が|けど|ので|から)?$',s)]; pl=[s for s in S if re.search('(?:である|だった|だ|のだ|(?<!まし)(?<!でし)た|(?<!い)る|ない)$',s)]; n=('desu/masu','da/de aru')
        if pol and pl: print(f'\nMIXED {n[0]} ({len(pol)} sentences) and {n[1]} ({len(pl)}): '+('fine between close friends, otherwise pick one' if level=='super_casual' else 'pick one')+f'. First plain one: {pl[0][-30:]}')
# American and British pairs: (British, American). Words with a second everyday meaning on the other side are left out or marked "check".
SPELL=[('colour','color'),('favour','favor'),('behaviour','behavior'),('neighbour','neighbor'),('honour','honor'),('labour','labor'),('humour','humor'),('flavour','flavor'),('rumour','rumor'),('centre','center'),('theatre','theater'),('litre','liter'),('fibre','fiber'),('defence','defense'),('offence','offense'),('travell(?=ed|ing|er)','travel(?=ed|ing|er)'),('cancell(?=ed|ing)','cancel(?=ed|ing)'),('labell(?=ed|ing)','label(?=ed|ing)'),('modell(?=ed|ing)','model(?=ed|ing)'),('jewellery','jewelry'),('grey','gray'),('mum','mom'),('aluminium','aluminum'),('maths','math'),('cheque','_'),('programme','_'),('tyre','_'),('sceptical','skeptical'),('moustache','mustache'),('pyjamas','pajamas'),('catalogue','catalog(?!u)'),('paediatric','pediatric'),
 (r'(?:real|organ|recogn|apolog|emphas|critic|summar|util|minim|maxim|prior|special|general|final|memor|character)is(?=e|ing|ation)',r'(?:real|organ|recogn|apolog|emphas|critic|summar|util|minim|maxim|prior|special|general|final|memor|character)iz(?=e|ing|ation)'),('analys(?=ed|ing)','analyz(?=e|ing)')]
VOCAB=dict(uk=r"\b(?:cheers|mates?|quid|reckon|bloody|knackered|gutted|dodgy|telly|whilst|fortnight|postcode|car park|motorway|estate agents?|at the weekend|have you got|loads of)\b",us=r"\b(?:y'all|gotten|dude|sucks|vacations?|apartments?|cell ?phones?|zip code|sidewalk|freeway|parking lot|trash|garbage|movie theater|grocery store|on the weekend|realtor|freshm[ae]n|sophomore)\b")
def variety(t,lang):
    """words from the other side of the Atlantic, and how lists are written"""
    other='us' if lang=='en-uk' else 'uk'; side='American' if other=='us' else 'British'; low=t.replace('’',"'"); H=set()
    for b,u in SPELL:
        w=u if other=='us' else b
        if w!='_': H|={x[0].lower() for x in re.finditer(r'\b(?:'+w+r')[a-z]*',low,re.I)}
    if lang=='en-uk': H-={x for x in H if re.match('model(?:er|led|ling)|labour|mathem|colorado|colorect|honora',x)}
    else: H-={x for x in H if re.match('mumb|mathem|realis[mt]|specialis[mt]|minimalis|maximalis|finalis[mt]|generalis[mt]|criticis[mt]|organis[mt]|greyh',x)}
    V={x.lower() for x in re.findall(VOCAB[other],low,re.I)}
    if H: print(f"\n{side} SPELLING: {', '.join(sorted(H))} (leave names, titles and quotes alone)")
    if V: print(f"\n{side} WORDS: {', '.join(sorted(V))} (fine if the user talks like that or it is a quote)")
    ox=len(re.findall(r'\w+, [\w ]{2,30}, (?:and|or) \w+',low))
    if lang=='en-uk' and ox: print(f'\n{ox} list(s) with a comma before the last "and/or": British writers rarely put one there')
ARNAME=dict(sy='Syrian',sa='Saudi/Gulf',eg='Egyptian')
AR_ONLY=dict(  # words that give one dialect away; shared ones such as اللي or بس are left out
 sy=r'هلق|هل[أ]|هلأ|بد[يو]|بدّي|بدك|بدنا|بدها|بدهم|بدكم|بدكن|هيك|كتير|منيح[ةه]?|مشان|منشان|هاد|لأنو|نحنا|حدا|مصاري|مبارح|لسا|هنن|عم (?=[بنتي][\u0621-\u064a]{2})',
 sa=r'وش|وشو|وشلون|شلون(?:ك|كم|ه)?|[إا]يش|شنو|[أا]بغ[ىاي]|[يتن]بغ[ىا]|[يتن]بي|ابي(?= [\u0621-\u064a])|ال?لحين|الحين|دحين|مب|ماني|مدري|وايد|زين|محد|كذا|تكفى|[اأ]سوي|[يتن]سوي|ياخي|هالحين|جوالي?|الجوال',
 eg=r'عا[يو]ز(?:ة|ه|ين)?|[إا]زا[يى]|دلوقت[يى]?|كد[هاة]|د[هة]|بتاع(?:ي|ى|ك|ه|ها|نا|هم|ة|ت|تي|تك)?|م[ا]?فيش|محدش|برض[هو]|[أا]و[يى]|النهارد[ةه]|[إا]مبارح|[إا]يه|ليه|فين|عشا?ن كده|معلش|حاج[ةه]|كويس(?:ة|ه|ين)?|مش ه[يتن]\w+|ه[يتن]بقى|بقى')
AR_SHARED=dict(sy=r'[إا]مبارح|[إا]يه|معلش|فين|بقى|برض[هو]|ليه|حاج[ةه]|كويس\w*|زين|كذا|ماني|[اأيتن]سوي',sa=r'ليه|بقى|برضو|هل[أ]|حاج[ةه]|كويس\w*|معلش|فين|[إا]يه',eg=r'كذا|كتير|زين|محد|جوالي?|الجوال|لسا|حدا|بدو')
def dialect(t,g,level,b):
    """words from the other Arabic dialects, and dialect in text that should be standard Arabic"""
    find=lambda p:sorted(set(x.strip() for x in re.findall(b(p),re.sub(r'(?<![\u0621-\u06ff])و(?=(?:ابغ|[أا]بي |بدي |بدك |عا[يو]ز|مش |الحين|هلق|دلوقت|هيك|كده |وش |ليش |شو ))','',t))))
    if level=='super_casual':
        for o in ARNAME:
            w=[x for x in find(AR_ONLY[o]) if not re.fullmatch(AR_SHARED[g],x)] if o!=g else []
            if g=='sa' and o=='sy': w=[x for x in w if x!='شو']
            if w: print(f"\n{ARNAME[o]} WORDS: {'، '.join(w)} (this text should be {ARNAME[g]} only)")
    else:
        w=[x for o in ARNAME for x in find(AR_ONLY[o]) if x not in('كذا','زين','جوال','الجوال','جوالي','بقى','حاجة','الحين','ليه','حدا','بدو','تكفى','وش')]
        if w: print(f"\nDIALECT WORDS: {'، '.join(sorted(set(w)))} (this level is standard Arabic; fine in a quote)")
    west=find('يناير|فبراير|مارس|[أإا]بريل|مايو|يونيو|يونيه|يوليو|يوليه|[أا]غسطس|سبتمبر|[أا]كتوبر|نوفمبر|ديسمبر'); lev=find('كانون الثاني|كانون الأول|شباط|آذار|نيسان|أيار|حزيران|تموز|أيلول|تشرين الأول|تشرين الثاني')
    if level!='super_formal' and (west if g=='sy' else lev): print(f"\nMONTHS: {'، '.join(west if g=='sy' else lev)} ({'Syrians mostly write شباط، آذار، نيسان' if g=='sy' else 'writers here mostly use يناير، فبراير، مارس'}; change the name, never the date)")
    y1,y2=len(re.findall(b('فى|اللى|التى|الذى|ازاى|دلوقتى'),t)),len(re.findall(b('في|اللي|التي|الذي|ازاي|دلوقتي'),t))
    if y1 and y2: print(f'\nMIXED final ى ({y1}x) and ي ({y2}x) in words like في: pick one')
    elif y1 and g!='eg': print(f'\nفى/اللى with ى ({y1}x) is an Egyptian spelling')
def data(*p):
    d=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data',*p)
    return '\\\\?\\'+d if os.name=='nt' and not d.startswith('\\\\') else d  # Windows refuses paths over 260 characters otherwise
def rd(p): return open(p,encoding='utf-8-sig').read()
DIG=str.maketrans('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩٫٬','01234567890123456789.,')|str.maketrans('०१२३४५६७८९０１２３４５６７８９（）：％','01234567890123456789():%')
_ART=r"(?:der|die|das|den|dem|des|eine?[nmrs]?|kein\w*|mein\w*|dein\w*|sein\w*|ihr\w*|unser\w*|euer|eure\w*|dies\w*|jede\w*|alle\w*|viele\w*|zum|zur|im|am|vom|beim|ins|ans|\d+|\w+(?:e|en|er|es|em))"
_SUF=re.compile(r'(?:ung|ungen|heit|heiten|keit|keiten|schaft|schaften|tion|tionen|tät|täten|ismus|nis|nisse|ment|mente|chen|lein|tag|woche|jahr|uhr)$')
def names_de(t):
    """German writes every noun with a capital, so keep only likely names: after Herr/Frau/Dr., two capitals in a row, or a word never used as a noun."""
    U=r"[A-ZÄÖÜÀ-Þ][\wÀ-ÿ'’-]+"; sure=set(re.findall(r"(?:Herrn?|Frau|Familie|Dr\.|Prof\.|Hallo|Liebe[r]?|Hey|Hi)\s+("+U+")",t))-{'Herr','Frau','Dr','Prof','Sie','Zusammen','Familie','Kollegen','Kolleginnen','Damen'}
    txt=''
    for d,_,fs in os.walk(data('de')):
        for f in fs: txt+=open(os.path.join(d,f),encoding='utf8').read()
    noun=set(re.findall(r"\b"+_ART+r" ("+U+")",txt))|set(re.findall(r"\b"+_ART+r" ("+U+")",t))
    return sure|{x for x in re.findall(r"(?<=[a-zäöüß,;] )("+U+")",t) if x not in noun and not _SUF.search(x) and x not in{'Sie','Ihnen','Ihr','Ihre','Ihren','Ihrem','Ihrer','Ihres','Du','Dir','Dich'}}
def facts(t,lang='en'):
    t=t.translate(DIG)
    num=set(re.findall(r'\d+(?:[.,:/]\d+)*%?',t)); cite=set(re.findall(r'\([^()]*\d{4}[a-z]?[^()]*\)|\[\d+(?:[,\-–]\s*\d+)*\]',t)); q=set(x.strip() for x in re.findall(r'„([^“”"\n]{4,})[“”"]' if '„' in t else r'["“«]([^"”»\n]{4,})["”»]',t)); url=set(re.findall(r'https?://\S+|\S+@\S+\.\w+',t))
    nm=set(re.findall(r"(?<=[a-z,;] )[A-Z][A-Za-z'’-]+",t))-{'Ik','U','Uw','I',"I'm","I've","I'll","I'd",'I’m','I’ve'}
    if lang in('es','fr','es-la'): nm=set(re.findall(r"(?:(?<=[a-zà-ÿ,;] )|(?<=\b[ldLD]['’]))[A-ZÀ-Þ][\wÀ-ÿ-]+",t))-{'Ud','Uds','Je'}
    if lang=='de': nm=names_de(t)
    if lang=='it': nm=set(re.findall(r"(?:(?<=[a-zà-ÿ,;] )|(?<=\b[ldLD]['’])|(?<=ll['’]))[A-ZÀ-Þ][\wÀ-ÿ-]+",t))-{'Lei','La','Le','Suo','Sua','Suoi','Sue','Voi','Vi','Vostro','Vostra','Ella'}
    if lang=='tr': nm=set(re.findall(r"(?<=[a-zçğıöşü,;] )[A-ZÇĞİÖŞÜ][\wçğıöşüâîû-]+",t))-{'Siz','Sizin','Size'}
    if lang in E2NAME:
        L,U,no=dict(id=('a-z','A-Z',r'Anda|Bapak|Bpk|Ibu|Pak|Bu|Saudara|Kak|Kakak|Mas|Mbak|Bang|Yth|Saya|Aku|Beliau|Tuhan|Allah'),pl=('a-ząćęłńóśźż','A-ZĄĆĘŁŃÓŚŹŻ',r'(?:Pan|Pani|Pań|Ty|Ci|Cię|Ciebie|Tob|Tw|Wy|Was|Wam|Wasz)\w*'),sv=('a-zà-ÿ','A-ZÀ-Þ','Ni|Er|Ert|Era|Du|Dig|Din|Jag'),ua=("а-яєіїґ'’ʼ",'А-ЯЄІЇҐA-Z',r'(?:Ви|Вас|Вам|Ваш|Ти)\w{0,3}'),pt=('a-zà-ÿ','A-ZÀ-Þ',r'Srs?|Sras?|Dr|Dra|Exmos?|Exmas?|Senhor\w*|Vossas?|Excelências?|Exas?|Eu')).get(lang[:2])
        nm={x for x in re.findall(r'(?<=['+L+r',;] )['+U+r"][\wÀ-ÿ'’ʼ-]+",t) if not re.fullmatch(no,x)}
    if lang in('hi','ko','ja'):
        nm=set(re.findall(r'(?<![A-Za-z])[A-Z][A-Za-z0-9]+',t)) if lang=='hi' else set(re.findall(r'(?<![A-Za-z0-9])[A-Za-z][A-Za-z0-9]{2,}',re.sub(r'https?://[!-~]+|[!-~]+@[!-~]+','',t)))
        url=set(re.findall(r'https?://[!-~]+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.\w+',t))
        if lang=='hi': nm|=set(x or y for x,y in re.findall(r'(?:श्री(?:मती)?|डॉ\.?|प्रो\.?)\s+([\u0900-\u0963\u0971-\u097f]+)|([\u0900-\u0963\u0971-\u097f]+)\s+जी(?![\u0900-\u097f])',t))-{'माता','पिता','गुरु','भाई','दीदी','सर','मैडम','हाँ','हां'}
        if lang=='ko': nm|=set(re.findall(r'(?<![가-힣])([가-힣]{2,4})\s?(?:님|씨)(?![가-힣]{3})',t))-{'선생','교수','고객','부장','과장','팀장','사장','대표','담당자','여러분','손','부모','형','누','대리','차장','의원','장관','위원장','의장','총리','대통령'}
        if lang=='ja': nm|=set(re.findall(r'([\u4e00-\u9fff々]{1,4}|[ァ-ヴー]{2,8})(?:さん|様|氏|先生|くん|ちゃん)',t))-{'皆','お客','客','神','仕','同','奥','王','各位','有','模','多','異'}; q|=set(re.findall(r'[「『]([^」』\n]{4,})[」』]',t))
    return dict(numbers=num,citations=cite,quotes=q,links=url,names=nm)
def main():
    a=argparse.ArgumentParser(); a.add_argument('--level',required=True,choices=['super_casual','everyday','academic','super_formal']); a.add_argument('--file',required=True); a.add_argument('--lang',default='en-us',choices=['en-us','en-uk','en','nl','es','es-la','es-es','fr','de','it','tr','hi','ko','ja','pl','sv','ua','id','pt-br','pt-pt','pt','fa','ar-sy','ar-sa','ar-eg','ar']); a.add_argument('--original'); a.add_argument('--voice'); a=a.parse_args(); a.lang={'en':'en-us','ar':'ar-sy','pt':'pt-br','es-es':'es'}.get(a.lang,a.lang); nl=a.lang=='nl'; global measure,sents,NAMES,TELLS
    if nl: import measure_nl; measure,sents,NAMES,TELLS=measure_nl.measure,measure_nl.sents,NAMES_NL,TELLS_NL
    rtl=a.lang=='fa' or a.lang.startswith('ar')
    if rtl: import measure_fa_ar as mf; measure,sents,NAMES,TELLS=(lambda d:mf.measure(d,a.lang)),mf.sents,NAMES_RTL,TELLS_FA if a.lang=='fa' else TELLS_AR
    eu=a.lang in LANGNAME
    if eu: import measure_eu as me; measure,sents,NAMES,TELLS=(lambda d:me.measure(d,a.lang)),me.sents,NAMES_EU[a.lang],TELLS_EU[a.lang]
    asi=a.lang in ASNAME; unit='characters' if a.lang=='ja' else 'words'; short1,short2=(350,700) if a.lang=='ja' else (120,250)
    ma=mod(a.lang) if asi else None
    if asi: measure,sents,NAMES,TELLS=(lambda d:ma.measure(d,a.lang)),(lambda x:ma.sents(x,a.lang)),names_as(a.lang),TELLS_AS[a.lang]
    if a.lang.startswith('ar-') and arabizi.is_arabizi(rd(a.file)):
        t=rd(a.file)
        if a.level!='super_casual': print('ARABIZI IS FOR SUPER CASUAL ONLY: at this level write Arabic letters\n')
        arabizi.check(t,a.lang[3:])
        if a.original:
            o=rd(a.original); az=arabizi.is_arabizi(o); nl=lambda x:re.sub(r'https?://\S+|\S+@\S+\.\w+',' ',x); f=lambda x,z:arabizi.numbers(nl(x).translate(DIG)) if z else facts(nl(x))['numbers']; A,B=f(o,az),f(t,True); u=lambda x:set(re.findall(r'https?://\S+|\S+@\S+\.\w+',x)); print('\ncompared with the original:')
            for k,x,y in(('numbers',A,B),('links',u(o),u(t))):
                if x-y: print(f'  missing {k}: {sorted(x-y)}')
                if y-x: print(f'  NEW {k} not in the original: {sorted(y-x)}')
            if A==B and u(o)==u(t): print('  all numbers and links kept')
            print('  names change their letters here, so compare those yourself')
        return
    P=json.load(open(data(f'profiles_{a.lang}.json')))[a.level]; t=rd(a.file); m=measure([t]); v=measure([rd(a.voice)]) if a.voice else {}
    n=m['words']; print(f"{n} {unit}, {len(sents(t))} sentences"+(f' (under {short1} {unit}: too short to judge the numbers, so nothing is marked)' if n<short1 else ' (short text: take the numbers loosely)' if n<short2 else '')+'\n')
    print(f"{'':48}{'yours':>8}{'people':>17}"+('   your voice' if v else ''))
    few={'comma_before_maar':len(re.findall(r'\w,?\s+maar\b',t,re.I)),'comma_before_omdat':len(re.findall(r'\w,?\s+omdat\b',t,re.I)),'oxford':len(re.findall(r'\w+, \w+,? (?:en|of) ',t))} if nl else {'comma_before_but':len(re.findall(mf.b(mf.BUT[a.lang[:2]]),t))} if rtl else ({k:len(re.findall(r'(?<!\w)(?:'+w+r')(?!\w)',t,re.I)) for k,w in dict(it=dict(comma_before_but='ma|però',comma_before_because='perché|perchè'),tr=dict(comma_before_but='ama|fakat|ancak')).get(a.lang,{}).items()} if a.lang not in E2NAME else {k:len(re.findall(ma.b(d[a.lang],a.lang),t,re.I)) for k,d in dict(comma_before_but=ma.BUT,comma_before_because=ma.BECAUSE,comma_before_that=ma.THAT).items() if a.lang in d}) if asi else {k:len(re.findall(r'[\w)],?\s+(?:'+w+r')(?!\w)',t,re.I)) for k,w in dict(comma_before_but=me.BUT[a.lang],comma_before_because=me.BECAUSE[a.lang],comma_before_dass='dass',comma_before_weil='weil',ne_kept='pas|jamais|rien',oxford=r'\w+, \w+,? (?:'+me.AND[a.lang]+')').items()} if eu else {'comma_before_but':len(re.findall(r'\w,?\s+but\b',t,re.I)),'oxford':len(re.findall(r'\w+, \w+,? (?:and|or) ',t)),'comma_and_fullclause':len(re.findall(r'\w,?\s+and\s+(?:i|he|she|it|they|we|you)\b',t,re.I))}
    for k,l in NAMES.items():
        if m.get(k) is None or k not in P: continue
        p=P[k]; x=m[k]; hi=max(p['high'],p['avg']*2 if k.endswith('1000') or k.startswith('start') else p['high']); note=''
        if k in few: rng=f"avg {p['avg']:g}"; note=f"  ({few[k]} in the text)"
        else:
            rng=f"{p['low']:g} - {hi:g}"; note='  <- low' if x<p['low'] else '  <- high' if x>hi else ''
            if n<short1: note=''
        print(f"{l:48}{x:>8g}{rng:>17}"+(f"{str(v.get(k)):>13}" if v else '')+note)
    if nl:
        je,u=len(re.findall(r'\b(?:je|jij|jou|jouw|jullie)\b',t,re.I)),len(re.findall(r'\b(?:u|uw)\b',t,re.I))
        if je and u: print(f'\nMIXED je ({je}x) and u ({u}x): pick one')
    elif a.lang=='fa':
        to,sh=len(re.findall(mf.b('تو|تورو|بهت|ازت|برات'),t)),len(re.findall(mf.b('شما|شمارو|بهتون|ازتون|براتون'),t))
        if to and sh: print(f'\nBOTH to ({to}x) and shoma ({sh}x): pick one ("تو" can also mean "in")')
    elif eu:
        x1,r1,x2,r2,h=ADDR[a.lang]; c1,c2=len(re.findall(r1,t,re.I)),len(re.findall(r2,t,re.I))
        if c1 and c2: print(f'\nMIXED {x1} ({c1}x) and {x2} ({c2}x): {h}')
        if a.lang[:2]=='es' and a.level!='super_casual':
            for c,o,w in(('?','¿','question'),('!','¡','exclamation')):
                miss=len(re.findall(re.escape(c)+'+',t))-t.count(o)
                if miss>0: print(f'\n{miss} {w}(s) without the opening {o}')
    elif asi: address_as(t,a.lang,a.level)
    elif not rtl and n<250 and a.level=='super_casual': print('texting habits: u for you %s%%, dropped apostrophes %s%%, no end punctuation %s%%'%(m['u_for_you'],m['apostrophe_dropped'],m['no_end_punct']))
    if a.lang.startswith('en-'): variety(t,a.lang)
    if a.lang in ES_ONLY: hispanic(t,a.lang)
    if a.lang.startswith('ar-'): dialect(t,a.lang[3:],a.level,mf.b)
    print('\nphrasing to look at:'); hit=0
    for r,l in TELLS:
        for x in re.finditer(r,t,re.I): hit+=1; s=t[max(0,x.start()-25):x.end()+25].replace('\n',' '); print(f'  {l}: ...{s}...')
    w=[x.lower() for x in re.findall(ma.b(ma.AI[a.lang],a.lang),ma.norm(t,a.lang),re.I)] if asi else [x.lower() for x in re.findall(me.b(me.AI[a.lang]),t,re.I)] if eu else [x.lower() for x in AI_NL.findall(t)] if nl else [x for x in re.findall(r'[a-z]+',t.lower()) if x in AI]
    if w: hit+=1; print(f"  words "+('typical of stock Hindi AI text' if a.lang=='hi' else 'AI overuses in '+{**LANGNAME,**ASNAME}.get(a.lang,'Dutch') if nl or eu or asi else 'that jumped after ChatGPT')+f" ({len(w)}): {', '.join(sorted(set(w)))}")
    tr=len(re.findall(r'\b\w+, (?:\w+ ){1,3}?\w+, (?:and|or|en|of'+('|'+me.AND[a.lang] if eu else '|e|ed|o' if a.lang=='it' else '|ve|veya' if a.lang=='tr' else {'id':'|dan|atau|serta|maupun','pl':'|i|oraz|lub','sv':'|och|eller','ua':'|і|й|та|або','pt':'|e|ou'}.get(a.lang[:2],''))+r') \w+|\b\w+, \w+,? (?:and|or|en|of'+('|'+me.AND[a.lang] if eu else '|e|ed|o' if a.lang=='it' else '|ve|veya' if a.lang=='tr' else {'id':'|dan|atau|serta|maupun','pl':'|i|oraz|lub','sv':'|och|eller','ua':'|і|й|та|або','pt':'|e|ou'}.get(a.lang[:2],''))+r') \w+',t))
    if tr*1000/max(n,1)>8 and tr>2: hit+=1; print(f'  {tr} lists of three')
    ps=[len(x) for x in re.split(r'\n\s*\n',t) if len(x)>60] if a.lang=='ja' else [len(x.split()) for x in re.split(r'\n\s*\n',t) if len(x.split())>25]
    if len(ps)>3 and (max(ps)-min(ps))<.35*max(ps): hit+=1; print(f'  paragraphs are all about the same size: {ps}')
    if not hit: print('  nothing')
    if a.original:
        o,nw=facts(rd(a.original),a.lang),facts(t,a.lang); low=t.translate(DIG).lower(); ol=rd(a.original).translate(DIG).lower(); print('\ncompared with the original:'); ok=1; lab=lambda k:'names (or nouns, check)' if k=='names' and a.lang=='de' else k
        for k in o:
            st=lambda x:x.lower()[:max(2,len(x)-(3 if len(x)>6 else 2 if len(x)>4 else 1))] if k=='names' and a.lang in('pl','ua') else x.lower().rstrip('s') if k=='names' and a.lang=='sv' else x.lower()  # names change their ending in Polish and Ukrainian
            lost=[x for x in o[k] if st(x) not in low]; new=[x for x in nw[k] if st(x) not in ol]
            if lost: ok=0; print(f'  missing {lab(k)}: {sorted(lost)}')
            if new: ok=0; print(f'  NEW {lab(k)} not in the original: {sorted(new)}')
        if ok: print('  all numbers, names, quotes, citations and links kept')
if __name__=='__main__': main()
