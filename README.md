<p align="center"><img src="assets/banner.png" alt="HumanMode" width="800"></p>

<h3 align="center">Make AI text sound like a person wrote it.</h3>

<p align="center">A free Claude plugin for English, Spanish, French, German, Dutch, Persian and Arabic.</p>

<p align="center">
<img src="https://img.shields.io/badge/version-1.4.0-8a2be2" alt="Version 1.4.0">
<img src="https://img.shields.io/badge/license-MIT-8a2be2" alt="MIT license">
<img src="https://img.shields.io/badge/languages-English%20%7C%20Spanish%20%7C%20French%20%7C%20German%20%7C%20Dutch%20%7C%20Persian%20%7C%20Arabic-8a2be2" alt="English, Spanish, French, German, Dutch, Persian and Arabic">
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

You can usually tell when AI wrote something. The sentences are all about the same length, the words are bigger than they need to be, and nobody you know talks like that.

HumanMode is built on millions of words that people wrote before ChatGPT: texts, emails, essays and speeches. It rewrites your text to read the way theirs do.

## One message, four levels

**What the AI wrote**

> I am writing to express my concern regarding the recent decision to close the city library at 6 p.m. instead of 10 p.m., effective 1 May. This change will significantly impact the many students, myself included, who rely on the library as a quiet place to study in the evening. I would greatly appreciate it if this decision could be reconsidered.

**What HumanMode makes of it**

### 1. Super casual
For friends and family.

> did u see the library's closing at 6 now, not 10<br>
> from 1 may<br>
> so many of us study there at night cuz its quiet<br>
> they need to rethink this

### 2. Everyday use
For emails, your landlord, work.

> Hi, I saw that the city library is going to close at 6 instead of 10 from 1 May. A lot of students study there in the evening because it's quiet, and I'm one of them. This is going to be a real problem for us. Can you please look at it again?

### 3. Academic
For school and university.

> From 1 May the city library will close at 6 p.m. instead of 10 p.m. Many students, including me, rely on it as a quiet place to study in the evening. The shorter hours will affect them a great deal, and for that reason the decision should be reconsidered.

### 4. Super formal
For official letters and speeches.

> I wish to express my concern at the recent decision to close the city library at 6 p.m. instead of 10 p.m. from 1 May. Many students, of whom I am one, depend on it as a quiet place to study in the evening, and the effect on them will be considerable. I would respectfully ask that the decision be reconsidered.

The times, the date and the request are the same in all four.

## Two extras

### Mistakes: off, 1 or 2

People make small slips when they type. Ask for one or two and HumanMode puts them in, then tells you where they are. Here is the everyday text with 2:

> A lot of students study there in the evening because **its** quiet, and **Im** one of them.

It's off until you ask, and it only works for super casual and everyday use. Names, dates and amounts are never touched.

### My voice

Paste a few things you wrote yourself. HumanMode follows your habits instead of the average person's.

> Use HumanMode, everyday use, in my voice. Here are three emails I wrote: ...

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

About 41,000 passages by real people come with the plugin, so Claude has something to compare your text with. At the end a script looks for numbers, names, quotes and links that got lost or changed on the way.

Those scripts don't send your text anywhere. They need Python; without it, Claude works from the written guides only.

## Good to know
- **AI detectors:** no promises. They often get it wrong, in both directions.
- **School work:** it asks whose text it is first. It will help you improve your own writing, but it won't disguise AI work as yours.
- **Newer languages:** Spanish, French and German were just added. Persian and Arabic rest on fewer texts than the others, and casual Arabic is Syrian. If you speak one of these, [tell me what sounds off](https://github.com/1nexor/HumanMode/issues).
- Read the result before you send it.

## Questions or ideas?
[Open an issue](https://github.com/1nexor/HumanMode/issues).

## License
The code and guides are [MIT](LICENSE). The example texts keep their own licences, see [DATA-LICENSES.md](DATA-LICENSES.md).

HumanMode is an independent project and isn't made by Anthropic.
