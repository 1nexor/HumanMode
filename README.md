<p align="center"><img src="assets/banner.png" alt="HumanMode" width="800"></p>

<h3 align="center">Make AI text sound like a person wrote it.</h3>

<p align="center">A free Claude plugin that works in 22 languages, with more on the way:<br>English (US), English (UK), Spanish (Spain), Spanish (Latin America), French, German, Italian, Dutch, Swedish, Polish, Ukrainian, Portuguese (Brazil), Portuguese (Portugal), Indonesian, Turkish, Persian, Arabic (Syrian), Arabic (Saudi/Gulf), Arabic (Egyptian), Hindi, Japanese and Korean.<br>Casual Arabic also works in Arabizi (Franco), Arabic typed in Latin letters.</p>

<p align="center">
<img src="https://img.shields.io/badge/version-1.7.0-8a2be2" alt="Version 1.7.0">
<img src="https://img.shields.io/badge/license-MIT-8a2be2" alt="MIT license">
<img src="https://img.shields.io/badge/languages-22-8a2be2" alt="22 languages">
</p>

<p align="center">
<a href="https://github.com/1nexor/HumanMode/releases/latest/download/HumanMode.zip"><img src="https://img.shields.io/badge/Download-HumanMode.zip-8a2be2?style=for-the-badge" alt="Download HumanMode.zip"></a>
</p>

<p align="center">
<a href="#one-message-four-levels">Examples</a> ·
<a href="#two-extras">Extras</a> ·
<a href="#install">Install</a> ·
<a href="#how-it-works">How it works</a>
</p>

Once you've used AI for a while, you can spot its writing almost instantly. The trouble is, so can everyone else: your clients, your landlord, your teachers, even your friends.

That's not what any of us want. So we went back to how people wrote before AI writing became common in late 2022. We studied more than 27 million words by real people, from text messages and emails to student essays and speeches in parliament.

Everything we learned went into one free plugin that rewrites your text the way a real person would. So you can press send, and nobody gives it a second thought. **This is HumanMode.**

## One message, four levels

**What the AI wrote**

> Many of us reach for our phones before bed, telling ourselves it will only be for a few minutes. Before we know it, an hour has passed, and we wake up the next morning feeling tired and unfocused. Keeping your phone out of the bedroom is a simple yet effective way to break this cycle.

**The same message at each level**

### 1. Super casual
For friends and family.

> u gotta stop taking ur phone to bed lol. its always just a few min and then suddenly an hour is gone and ur dead tired the next day. just leave it outside ur room, it actually works

### 2. Everyday use
For emails, your landlord, work.

> A lot of us take our phone to bed and tell ourselves it's only for a few minutes. Then an hour is gone and you're tired and can't focus the next day. Just leave it outside the bedroom, it's a small thing but it really helps.

### 3. Academic
For school and university.

> Many people take their phone to bed and intend to use it for only a few minutes, but often spend an hour on it. As a result, they are tired the next day and find it harder to concentrate. Keeping the phone out of the bedroom is a simple way to prevent this.

### 4. Super formal
For official letters and speeches.

> Many of us take our telephones to bed, intending to look at them for only a few minutes, and find that an hour has gone by. We pay for it the following day in tiredness and lost concentration. I would therefore encourage every family to keep the telephone out of the bedroom, for it is a simple measure and an effective one.

### English: US or UK

Americans and Brits don't text the same way, so HumanMode treats them as two languages, each with its own real examples. Say which one you want, or it asks. This is the super casual text from above, the way someone in the UK might send it:

> mate u need to stop taking ur phone to bed. its always just a few mins then suddenly an hours gone and ur shattered the next day. just leave it outside ur room, sounds daft but it actually works

### Arabic: Syrian, Saudi/Gulf or Egyptian

Arabic works the same way. A message to a friend in Damascus doesn't look like one in Riyadh or Cairo, so there are three to choose from. Here is "can't come tomorrow, but I'm free Saturday if that works for you":

> **Syrian:** ما رح اقدر اجي بكرا بس السبت فاضي اذا بيناسبك
>
> **Saudi/Gulf:** ماقدر اجي بكره بس السبت فاضي اذا يناسبك
>
> **Egyptian:** مش هقدر اجي بكرة بس فاضي السبت لو يناسبك

### Arabizi (Franco)

A lot of Arabic speakers text in Latin letters and use numbers for the sounds English doesn't have, like 3 for ع and 7 for ح. HumanMode can write that too, for all three dialects, at the super casual level. We studied how people really spell it, and they don't all do it the same way: in the Gulf ص is often a 9, while in Cairo it's just an s. Here is that message once more:

> **Syrian:** ma ra7 e2dar eji bukra bas el sabt fadi eza bynasbak
>
> **Saudi/Gulf:** ma agdar aji bukra bs fathi elsabt etha ynasbik
>
> **Egyptian:** msh ha2dar agy bokra bas fady el sabt law ynasbak

### Portuguese: Brazil or Portugal

AI writes Portuguese the Brazilian way unless you stop it, and people in Portugal notice right away. HumanMode keeps the two apart. Here is the same message again:

> **Brazil:** amanhã não vou conseguir ir, mas sábado eu posso, se der pra vc
>
> **Portugal:** afinal amanhã não consigo ir, mas sábado posso se te der jeito

### Spanish: Spain or Latin America

Spanish gets the same treatment. Tell it the country and it follows along, so a text for Buenos Aires says *vos* and one for Mexico City says *tú*. The same message once more:

> **Spain:** al final mañana no puedo ir, pero el sábado sí, si te viene bien
>
> **Latin America:** mañana no voy a poder ir, pero el sábado sí puedo, si te sirve

## Two extras

### Mistakes: off, 1 or 2

People make small slips when they type. Ask for one or two and HumanMode puts them in, then tells you where they are. Here is the everyday text with 2:

> Then an hour is gone and **your** tired and can't focus the next day. Just leave it outside the bedroom, **its** a small thing but it really helps.

It's off until you ask. Names, dates and amounts are never touched.

### OneOfOne

Nobody else writes quite like you. The words you always reach for, the way your sentences run, even the commas you leave out: together they make a pattern, and that pattern is yours.

Paste a few things you've written, and OneOfOne learns that pattern and writes your text the way you would. The more you give it, the closer it gets to you. **It doesn't just sound human. It sounds like you.**

> Use HumanMode, everyday use, with OneOfOne. Here are three emails I wrote: ...

## Install

### Claude app
1. [Download HumanMode.zip](https://github.com/1nexor/HumanMode/releases/latest/download/HumanMode.zip). Don't unzip it.
2. In Claude, open **Plugins → Add → Upload plugin**.
3. Choose the zip.

### Claude Code
Type these two lines, one at a time:

```
/plugin marketplace add 1nexor/HumanMode
```

```
/plugin install humanmode@1nexor
```

### Then just ask

> Use HumanMode, super casual, 1 mistake: *[paste your text]*

## How it works

<p align="center"><img src="assets/how-it-works.png" alt="1. Pick a level. 2. Find real writing on the same topic. 3. Rewrite each paragraph. 4. Check the style and look for lost facts." width="900"></p>

About 118,000 passages by real people come with the plugin, so Claude has something to compare your text with. At the end a script looks for numbers, names, quotes and links that got lost or changed on the way.

Those scripts don't send your text anywhere. They need Python; without it, Claude works from the written guides only.

## Good to know
- **AI detectors:** no promises. They often get it wrong, in both directions.
- **School work:** it asks whose text it is first. It will help you improve your own writing, but it won't disguise AI work as yours.
- **Newer languages:** Italian, Turkish, Hindi, Japanese and Korean are new. They rest on fewer texts than English, and so do Persian and Syrian Arabic. Indonesian, Latin American Spanish, Swedish, Polish, Ukrainian, both kinds of Portuguese, Saudi/Gulf and Egyptian Arabic, and Arabizi are brand new. If you speak one of these, [tell me what sounds off](https://github.com/1nexor/HumanMode/issues).
- Read the result before you send it.

## Questions or ideas?
[Open an issue](https://github.com/1nexor/HumanMode/issues).

## License
The code and guides are [MIT](LICENSE). The example texts keep their own licences, see [DATA-LICENSES.md](DATA-LICENSES.md).

HumanMode is an independent project and isn't made by Anthropic.
