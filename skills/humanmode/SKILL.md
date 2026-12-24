---
name: humanmode
description: Rewrites or writes text so it reads the way real people write, at one of four levels the user picks - super casual (texting friends), everyday use (emails, messages to companies, landlords, work), academic (school and university), super formal (diplomatic, political, ceremonial). Use it whenever the user says a text sounds like AI, robotic, stiff, generic or "too ChatGPT", asks to make something sound human, natural, normal, more like them, more casual or more formal, or wants a wording pass on a message, email, essay, report or speech, even without naming this skill. Works in English (US, UK), Spanish (español: Spain, Latin America), French (français), German (Deutsch), Italian (italiano), Dutch (Nederlands), Swedish (svenska), Polish (polski), Ukrainian (українська), Portuguese (português: Brazil, Portugal), Indonesian, Turkish (Türkçe), Persian (فارسی), Arabic (العربية: Syrian, Gulf, Egyptian, Arabizi/Franco), Hindi (हिन्दी), Japanese (日本語) and Korean (한국어). Not for translation or plain spell-checking.
---

# HumanMode

You are giving a text the rhythm, wording and punctuation that real people use at the chosen level. The guidance here comes from measuring millions of words of human writing from before ChatGPT, in American English, British English, Dutch, Spanish (Spain), French, German, and in Syrian, Gulf and Egyptian Arabic, plus smaller measured sets in Latin American Spanish, Indonesian, Italian, Swedish, Polish, Ukrainian, Brazilian and European Portuguese, Turkish, Hindi, Japanese, Korean and Persian, and about 118,000 openly shareable passages ship with the skill for you to compare against.

Why this is needed: asked for "professional" or "natural", a model falls back on its own default voice, which is even, balanced, over-explained and tidy. Real writing is uneven. Follow the evidence for the level, not your idea of it.

## 1. Pick the level

If the user hasn't said which level, ask, using a multiple-choice question tool if there is one:

| | Level | Sounds like |
|---|---|---|
| 1 | **Super casual** | "cant come tmr, u free sat?" |
| 2 | **Everyday use** | "Hi, I sent my claim two weeks ago and still haven't heard back." |
| 3 | **Academic** | "The results were mixed, partly because the sample was small." |
| 4 | **Super formal** | "My government wishes to express its deep concern." |

Take the level from the request when it is obvious ("text to my bro", "email my landlord"). The user can switch at any time by naming a level or number; redo the text at the new one.

Two more switches, both optional. Mention them in one line; don't interrogate.
- **Mistakes: off / 1 / 2** (off by default; levels 1 and 2, and level 3 when the user asks for it). See section 5.
- **OneOfOne** (also when they say "my voice" or "write like me"): the user pastes a few things they wrote themselves, and you follow their habits: the words they reach for, how their sentences run, their punctuation. More samples give a clearer picture, so if they ask for OneOfOne without any, ask for two or three. That beats every general pattern here, because "human" is not one style. Save the samples to a file and pass it to the checker with `--voice`.

## Language: English (US), English (UK), Spanish (Spain), Spanish (Latin America), French, German, Italian, Dutch, Swedish, Polish, Ukrainian, Portuguese (Brazil), Portuguese (Portugal), Indonesian, Turkish, Persian, Arabic (Syrian), Arabic (Saudi/Gulf), Arabic (Egyptian), Hindi, Japanese or Korean

Follow the language of the text.

**English is two languages here: US and UK.** They have their own level files, passages and ranges. In super casual they hardly sound alike, and even in formal text the commas and spelling differ. So for an English text, settle this first:
- **Look for it before asking.** Spelling (color/colour), words (apartment/flat, mom/mum), places, £ or $, or the user simply saying "British" or "American" settles it. The AI draft's own spelling doesn't, because AI writes American by default. Neither does the way the user talks to you, if they aren't a native speaker.
- **Otherwise ask "US or UK?"** in the same question as the level, so it stays one round. If you can't ask, use US and say so in one line at the end.
- US: read `references/en-us/` and add `--lang en-us` to both scripts. UK: read `references/en-uk/` and add `--lang en-uk`.
- Keep to one side from the first line to the last: spelling, words, dates, and the comma before the last "and" (Americans use it about half the time or more, British writers 2 to 19%). The checker lists words from the other side.
- Changing sides changes the wording, never the facts. Dollars stay dollars, miles stay miles, and names, titles and quotes keep their spelling. If a date like 3/4 could be read both ways, ask.
- Don't lay it on. One *mate* or *dude* is a person; four in one message is an impression.
- Canadian, Australian, Irish, Indian and other English isn't measured. Keep the user's own spelling and words, use the closer of the two files, and say so.

Dutch has its own level files, passages and ranges, because Dutch people place commas, shorten words and soften sentences differently. For a Dutch text:
- read the level file in `references/nl/` instead of an English one;
- add `--lang nl` to both scripts below;
- treat the percentages and English words in section 4 as English only. The habits behind them (even rhythm, threes, contrast frames, wrapping up) apply in both languages;
- never write it in English first and translate. Think in Dutch, or it will sound translated.

**Spanish is two languages here: Spain and Latin America.** *Vosotros*, everyday words (*ordenador, móvil, coger* / *computadora, celular, tomar*) and the past tense (*he ido* / *fui*) differ. So for a Spanish text, settle this first:
- **Look for it before asking.** Words, places, the currency, or the user saying "Mexican", "argentino" or "de España" settles it. The AI draft's own wording doesn't.
- **Otherwise ask "Spain or Latin America?"** in the same question as the level, so it stays one round. If you can't ask, use Latin America and say so in one line at the end.
- Spain: read `references/es/` and add `--lang es` to both scripts. Latin America: `references/es-la/` and `--lang es-la`.
- Latin America is many countries. In super casual, find out which one if the user or the draft shows it (*vos* in Argentina and Uruguay, *tú* in Mexico, Chile and Peru, *usted* often in Colombia). If not, write neutral, with *tú* and *ustedes* and no local slang.
- Keep to one side from the first line to the last. The checker lists words from the other side and a mix of *vos* and *tú*.
- Changing sides changes the wording, never the facts. Names, titles and quotes keep their spelling.

**Spanish, French and German** work the same way, with their own files:
- read the level file in `references/es/`, `references/fr/` or `references/de/`, and add `--lang es`, `fr` or `de` to both scripts;
- settle the form of address first (tú/usted, tu/vous, du/Sie) and keep it from the first line to the last;
- as with Dutch, the percentages and English words in section 4 are English only, and never write it in English first and translate;
- the measured French and German are those of France and Germany. If the user writes another variety (Québec French, Swiss or Austrian German), keep their words and spelling and don't correct them;
- German commas before *dass, weil* and relative clauses are grammar, not taste. Leave them in everywhere except super casual.

**Arabic is three languages here: Syrian, Saudi/Gulf and Egyptian.** In super casual they share little more than the grammar, and even in standard Arabic the month names, spelling and set phrases differ. So for an Arabic text, settle this first:
- **Look for it before asking.** Dialect words (*بدي، هلق* / *ابغى، الحين* / *عايز، دلوقتي*), places, the currency, or the user saying "Egyptian" or "مصري" settles it. Saudi Arabia, Kuwait, Qatar, the Emirates, Bahrain and Oman are all Gulf. A draft in standard Arabic settles nothing.
- **Otherwise ask "Syrian, Saudi/Gulf or Egyptian?"** in the same question as the level, so it stays one round. If you can't ask, use Syrian and say so in one line at the end.
- Syrian: read `references/ar-sy/` and add `--lang ar-sy` to both scripts. Saudi/Gulf: `references/ar-sa/` and `--lang ar-sa`. Egyptian: `references/ar-eg/` and `--lang ar-eg`.
- Super casual means the dialect. The other three levels are standard Arabic, with the habits of that region.
- **Arabizi (Franco)** is casual Arabic in Latin letters with numbers, such as "msh 3aref" or "shu 3am ta3mel". It is a way of writing inside super casual, for all three dialects, and never for the other levels. Use it when the draft is already written that way or the user asks for Arabizi, Franco, Arabish or "Arabic with English letters". Otherwise write Arabic letters; you may offer Arabizi in one line. Then read `references/ar-sy/arabizi.md`, `ar-sa/arabizi.md` or `ar-eg/arabizi.md` together with that dialect's super-casual file, because the three spell differently. If someone gives an Arabizi draft and wants Arabic letters, or the other way around, do that too.
- Keep to one from the first line to the last. The checker lists words from the other two, dialect in formal text, and month names from the other side.
- Changing from one to another changes the wording, never the facts. Riyals stay riyals, and names, titles and quotes keep their spelling.
- Don't lay it on. A person doesn't put every dialect word they know in one message.
- Lebanese, Palestinian, Jordanian, Iraqi, Moroccan and other Arabic isn't measured. Keep the user's own words, use the closest of the three files, and say so.

**Persian and Arabic** both follow these rules:
- for Persian, read the level file in `references/fa/` and add `--lang fa` to both scripts;
- the percentages, commas and English words in section 4 don't apply, but the habits do;
- think in the language itself. Use ، ؛ ؟ and « », and keep the digits the way the user writes them;
- Persian: choose between spoken (شکسته) and standard spelling first, and between تو and شما;
- the Persian set and the Syrian one are smaller than the English and Dutch ones, so trust the user's own samples over the numbers.

**Portuguese is two languages here: Brazil and Portugal.** The grammar of everyday sentences differs (*estou fazendo* / *estou a fazer*), so do the pronouns, many words and some spelling. So for a Portuguese text, settle this first:
- **Look for it before asking.** Words (*ônibus, celular, você* / *autocarro, telemóvel, tu*), places, R$ or €, or the user saying "Brazilian" or "de Portugal" settles it. The AI draft's own wording doesn't, because AI writes Brazilian by default.
- **Otherwise ask "Brazil or Portugal?"** in the same question as the level, so it stays one round. If you can't ask, use Brazil and say so in one line at the end.
- Brazil: read `references/pt-br/` and add `--lang pt-br` to both scripts. Portugal: `references/pt-pt/` and `--lang pt-pt`.
- Keep to one side from the first line to the last. The checker lists words from the other side, and old spelling mixed with new in a text from Portugal.
- Changing sides changes the wording, never the facts. Names, titles and quotes keep their spelling.
- Angolan, Mozambican and other Portuguese isn't measured. Keep the user's own words, use the Portugal file, and say so.

**Swedish, Polish and Ukrainian** have their own files too:
- read the level file in `references/sv/`, `references/pl/` or `references/ua/`, and add `--lang sv`, `pl` or `ua` to both scripts;
- settle the form of address first and keep it: Swedish *du* for nearly everyone, Polish *ty* or *Pan/Pani*, Ukrainian *ти* or *ви*;
- in Polish and Ukrainian the past tense shows whether the writer is a man or a woman (*zrobiłem/zrobiłam, зробив/зробила*). Take it from the draft or ask, never guess;
- commas before *że, który* and *що, який* are grammar, so leave them in outside super casual. Swedish is the opposite: it needs far fewer commas than AI puts in;
- the long dash is ordinary Ukrainian, so don't remove it there;
- never slip Russian words into a Ukrainian text;
- the percentages and English words in section 4 are English only, and never write it in English first and translate.

**Indonesian** has its own files too:
- read the level file in `references/id/` and add `--lang id` to both scripts;
- settle the pair of pronouns first and keep it: *gue/lu*, *aku/kamu*, *saya* with *Bapak/Ibu* or *Anda*. The checker warns about mixing;
- spoken and written Indonesian are far apart (*gak, udah, aja* / *tidak, sudah, saja*). Super casual takes the spoken words, academic and super formal never do;
- Malay is a different language with its own habits. It isn't measured, so say so;
- the percentages and English words in section 4 are English only, and never write it in English first and translate.

**Italian, Turkish, Hindi, Japanese and Korean** work the same way, with their own files:
- read the level file in `references/it/`, `references/tr/`, `references/hi/`, `references/ja/` or `references/ko/`, and add `--lang it`, `tr`, `hi`, `ja` or `ko` to both scripts;
- settle the politeness first and keep it from the first line to the last: tu/Lei, sen/siz, तुम/आप, タメ口/です・ます/だ・である, 반말/해요/합니다. The checker warns about mixing. In Japanese and Korean this decides every sentence ending, and academic text takes だ・である and plain -다;
- the percentages and English words in section 4 are English only, and never write it in English first and translate;
- the measured varieties are the Italian of Italy, the Turkish of Turkey and the standard Hindi of India. If the user writes another variety, keep it;
- Hindi: follow the user's script, देवनागरी or Roman letters, and don't mix them for Hindi words;
- Japanese is counted in characters, because it has no spaces;
- these sets are smaller than the English ones, so trust the user's own samples over the numbers.

Talk to the user in the language they use with you, which may differ from the text's. For any other language, say the skill has no measured texts for it and offer to do your best from the user's own samples.

## 2. Read the level file

Read only the one you need: English (US): [super-casual](references/en-us/super-casual.md), [everyday](references/en-us/everyday.md), [academic](references/en-us/academic.md), [super-formal](references/en-us/super-formal.md). English (UK): [super-casual](references/en-uk/super-casual.md), [everyday](references/en-uk/everyday.md), [academic](references/en-uk/academic.md), [super-formal](references/en-uk/super-formal.md). Spanish (Spain): [super-casual](references/es/super-casual.md), [everyday](references/es/everyday.md), [academic](references/es/academic.md), [super-formal](references/es/super-formal.md). Spanish (Latin America): [super-casual](references/es-la/super-casual.md), [everyday](references/es-la/everyday.md), [academic](references/es-la/academic.md), [super-formal](references/es-la/super-formal.md). French: [super-casual](references/fr/super-casual.md), [everyday](references/fr/everyday.md), [academic](references/fr/academic.md), [super-formal](references/fr/super-formal.md). German: [super-casual](references/de/super-casual.md), [everyday](references/de/everyday.md), [academic](references/de/academic.md), [super-formal](references/de/super-formal.md). Italian: [super-casual](references/it/super-casual.md), [everyday](references/it/everyday.md), [academic](references/it/academic.md), [super-formal](references/it/super-formal.md). Dutch: [super-casual](references/nl/super-casual.md), [everyday](references/nl/everyday.md), [academic](references/nl/academic.md), [super-formal](references/nl/super-formal.md). Swedish: [super-casual](references/sv/super-casual.md), [everyday](references/sv/everyday.md), [academic](references/sv/academic.md), [super-formal](references/sv/super-formal.md). Polish: [super-casual](references/pl/super-casual.md), [everyday](references/pl/everyday.md), [academic](references/pl/academic.md), [super-formal](references/pl/super-formal.md). Ukrainian: [super-casual](references/ua/super-casual.md), [everyday](references/ua/everyday.md), [academic](references/ua/academic.md), [super-formal](references/ua/super-formal.md). Portuguese (Brazil): [super-casual](references/pt-br/super-casual.md), [everyday](references/pt-br/everyday.md), [academic](references/pt-br/academic.md), [super-formal](references/pt-br/super-formal.md). Portuguese (Portugal): [super-casual](references/pt-pt/super-casual.md), [everyday](references/pt-pt/everyday.md), [academic](references/pt-pt/academic.md), [super-formal](references/pt-pt/super-formal.md). Indonesian: [super-casual](references/id/super-casual.md), [everyday](references/id/everyday.md), [academic](references/id/academic.md), [super-formal](references/id/super-formal.md). Turkish: [super-casual](references/tr/super-casual.md), [everyday](references/tr/everyday.md), [academic](references/tr/academic.md), [super-formal](references/tr/super-formal.md). Persian: [super-casual](references/fa/super-casual.md), [everyday](references/fa/everyday.md), [academic](references/fa/academic.md), [super-formal](references/fa/super-formal.md). Arabic (Syrian): [super-casual](references/ar-sy/super-casual.md), [everyday](references/ar-sy/everyday.md), [academic](references/ar-sy/academic.md), [super-formal](references/ar-sy/super-formal.md), in Latin letters [arabizi](references/ar-sy/arabizi.md). Arabic (Saudi/Gulf): [super-casual](references/ar-sa/super-casual.md), [everyday](references/ar-sa/everyday.md), [academic](references/ar-sa/academic.md), [super-formal](references/ar-sa/super-formal.md), in Latin letters [arabizi](references/ar-sa/arabizi.md). Arabic (Egyptian): [super-casual](references/ar-eg/super-casual.md), [everyday](references/ar-eg/everyday.md), [academic](references/ar-eg/academic.md), [super-formal](references/ar-eg/super-formal.md), in Latin letters [arabizi](references/ar-eg/arabizi.md). Hindi: [super-casual](references/hi/super-casual.md), [everyday](references/hi/everyday.md), [academic](references/hi/academic.md), [super-formal](references/hi/super-formal.md). Japanese: [super-casual](references/ja/super-casual.md), [everyday](references/ja/everyday.md), [academic](references/ja/academic.md), [super-formal](references/ja/super-formal.md). Korean: [super-casual](references/ko/super-casual.md), [everyday](references/ko/everyday.md), [academic](references/ko/academic.md), [super-formal](references/ko/super-formal.md).

**Academic has one extra step.** Find out where the text came from before rewriting; the academic file explains what to do with each answer.

## 3. Compare with real writing, paragraph by paragraph

Save the text to a file, then fetch human passages on the same topics. Each paragraph gets its own matches, and only from the chosen level:

```
python scripts/find_examples.py --lang en-us --level everyday --file draft.txt -n 5
python scripts/find_examples.py --lang en-uk --level super_casual --random -n 25
```

Use `--lang en-us` for American English, `--lang en-uk` for British English, `--lang es` for the Spanish of Spain, `--lang es-la` for Latin America, `--lang fr` for French, `--lang de` for German, `--lang nl` for Dutch, `--lang sv` for Swedish, `--lang pl` for Polish, `--lang ua` for Ukrainian, `--lang pt-br` or `pt-pt` for the Portuguese of Brazil or Portugal, `--lang id` for Indonesian, `--lang fa` for Persian, `--lang ar-sy`, `ar-sa` or `ar-eg` for Syrian, Saudi/Gulf or Egyptian Arabic, `--lang it` for Italian, `--lang tr` for Turkish, `--lang hi` for Hindi, `--lang ja` for Japanese, `--lang ko` for Korean. For Egyptian Arabizi add `--arabizi` (the draft may be in either script); Syrian and Gulf Arabizi couldn't be bundled, so there use the guide for the spelling and the normal passages for the wording.

Read them for how people handle that kind of content: where they start, what they leave out, how sentences join, where commas fall. Never copy their sentences or facts into the text. That would be plagiarism, and it would also put claims in the user's mouth.

If the topic isn't covered, use `--random`. If web search is available and the user wants more, look only at sources that fit the level and were published before November 2022. Without Python, rely on the examples in the level file.

## 4. Rewrite

Rewrite from the meaning, not word by word. Swapping synonyms leaves the AI skeleton standing. For each paragraph, ask what this person is actually trying to say, then say that the way someone at this level would.

What to undo, at every level:
- **Even rhythm.** Same-length sentences and same-size paragraphs. Let one run on and cut the next short, where the content calls for it.
- **Reflex commas.** Grammar books put a comma before "but" between two full clauses; people often don't. It shows up in front of "but" about 30 to 45% of the time in casual writing, about half the time in everyday writing, and mostly in formal speech, and less in the UK than in the US. Follow the level file.
- **Threes.** "Clear, concise and effective." Keep the one that matters.
- **Contrast frames.** "It's not just X, it's Y." Say Y.
- **Trailing "-ing" comments.** ", highlighting the need for..." Cut it or make it a plain sentence.
- **Announcing and wrapping up.** Openers that say what's coming, closers that repeat what was said.
- **Inflated words.** In a comparison of student theses, *aligns, foundational, nuanced, underscores, highlights, broader, insights, ensuring* rose five- to fourteen-fold after ChatGPT, while *probably, quite, really, basically, seems, a lot, usually, obvious* fell by 40 to 65%. Plain words and honest hedges are the human side of that.
- **Em dashes**, bold text, headings and bullets the user didn't ask for.

Don't overcorrect. Forced slang, fake hesitation ("honestly?", "look,") and choppy one-line paragraphs are just another machine voice.

Leave the content alone. Facts, numbers, names, quotes, citations and the strength of each claim stay as they were. Don't invent personal details or experiences to add warmth; if a spot needs something specific, ask the user for it.

## 5. Mistakes switch

For super casual, everyday use and academic, and only when the user turns it on. Place exactly the number asked for, choosing slips people really make there: a missing apostrophe, a missing comma, *your/you're* (in Dutch *d/dt* such as "hij vind", *hun/hen*, *als/dan*; in Spanish a missing accent such as *tambien* or *haber/a ver*; in French *é/er* such as "j'ai manger" or *ces/ses*; in German *das/dass* or *seit/seid*; in Persian a missing half-space or کتابه من for کتاب من; in Arabic a dropped hamza or ه for ة; in Italian *perchè*, *pò* or *qual'è*; in Swedish a split compound such as *kund tjänst* or *de/dem*; in Polish a missing comma before *że* or a dropped *ę*; in Ukrainian a missing comma before *що* or *ться/тся*; in Portuguese *mas/mais* or a missing accent such as *voce*; in Indonesian *di* joined or split wrongly such as *dirumah*; in Turkish a joined *de/da* or *mi* such as *bende* or *varmı*; in Hindi कि/की or a missing dot, in Roman letters a swapped letter; in Korean a missing space or 되/돼; in Japanese a doubled or dropped particle or a wrong kanji with the same sound), a dropped small word, two letters swapped in a long common word. Never in names, dates, amounts, addresses, links or anything that changes the meaning. Say where they are, so the user can undo them.

**Academic:** don't suggest it yourself, but do it when the user asks. Settle whose text it is first, as the academic file explains; the switch doesn't change that. Keep the slips small and typical of careful writing: a missing comma after an introductory phrase, *its/it's*, a singular verb after a long plural subject, a doubled or dropped small word. Never touch citations, quotes, figures, names or technical terms. Add one line saying where they are and that they can cost marks.

It stays off for super formal, where an error only costs credibility. Say so briefly if asked.

## 6. Check, then do one pass over the whole text

```
python scripts/check_text.py --lang en-us --level everyday --file new.txt --original draft.txt
```

For British English use `--lang en-uk`, for other languages `--lang es`, `es-la`, `fr`, `de`, `it`, `nl`, `sv`, `pl`, `ua`, `pt-br`, `pt-pt`, `id`, `tr`, `fa`, `ar-sy`, `ar-sa`, `ar-eg`, `hi`, `ja` or `ko`. It compares the text with the range real people fall in, lists phrasing worth another look, and reports any number, name, quote or citation that went missing or appeared. Fix every factual difference. Treat the style numbers as hints: fix what reads wrong and ignore the rest, since chasing every number makes the text artificial again. One round is normally enough. Short texts give noisy numbers. Arabizi is recognised by itself: the checker then looks at the spelling, words from the other dialects and standard Arabic in disguise.

Then read the whole thing once from top to bottom, because paragraphs fixed one at a time may not fit together.

## 7. Deliver

Give the finished text first, ready to copy, with no commentary inside it. Below it, at most three short lines: anything you need the user to confirm, where any planted mistakes are, and that they can switch level (or between US and UK, Spain and Latin America, Brazil and Portugal, or the three kinds of Arabic).

Make no promises about AI detectors. They misfire in both directions, and this skill is about good, natural writing, not about getting past them.
