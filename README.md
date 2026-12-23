<p align="center"><img src="assets/banner.png" alt="HumanMode" width="800"></p>

<h3 align="center">Make AI text sound like a person wrote it.</h3>

<p align="center">A free Claude plugin that works in 12 languages:<br>English, Spanish, French, German, Italian, Dutch, Turkish, Persian, Arabic, Hindi, Japanese and Korean.</p>

<p align="center">
<img src="https://img.shields.io/badge/version-1.5.0-8a2be2" alt="Version 1.5.0">
<img src="https://img.shields.io/badge/license-MIT-8a2be2" alt="MIT license">
<img src="https://img.shields.io/badge/languages-12-8a2be2" alt="12 languages">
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

> Working from home has a lot of benefits, but it also comes with its own challenges. You save time on commuting and enjoy more flexibility, but it can be hard to stay focused, and you might miss the social side of the office. Ultimately, it's all about finding the right balance between the two.

**What HumanMode makes of it**

### 1. Super casual
For friends and family.

> wfh is so good ngl<br>
> no commute and i can do stuff whenever<br>
> but omg i get distracted by everything lol<br>
> kinda miss seeing ppl too<br>
> need a mix of both tbh

### 2. Everyday use
For emails, your landlord, work.

> I like working from home, mostly because I don't lose time travelling and I can plan my own day. It's harder to stay focused though and I do miss having people around. A bit of both would be best I think.

### 3. Academic
For school and university.

> Working from home saves commuting time and gives people more freedom to plan their day. It also has drawbacks: it can be harder to concentrate, and some of the everyday contact with colleagues is lost. A mix of home and office work is probably the best solution.

### 4. Super formal
For official letters and speeches.

> Working from home has brought real benefits, sparing people the daily journey to work and giving them greater freedom in arranging their day. We must also recognise that it can be harder to concentrate at home, and that the company of colleagues may be missed. It is our view that a balance should be found between the two.

Same message every time. Only the voice changes.

## Two extras

### Mistakes: off, 1 or 2

People make small slips when they type. Ask for one or two and HumanMode puts them in, then tells you where they are. Here is the everyday text with 2:

> I like working from home, mostly because I **dont** lose time travelling and I can plan my own day. **Its** harder to stay focused though and I do miss having people around.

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

About 64,000 passages by real people come with the plugin, so Claude has something to compare your text with. At the end a script looks for numbers, names, quotes and links that got lost or changed on the way.

Those scripts don't send your text anywhere. They need Python; without it, Claude works from the written guides only.

## Good to know
- **AI detectors:** no promises. They often get it wrong, in both directions.
- **School work:** it asks whose text it is first. It will help you improve your own writing, but it won't disguise AI work as yours.
- **Newer languages:** Italian, Turkish, Hindi, Japanese and Korean were just added. They rest on fewer texts than English, and so do Persian and Arabic. Casual Arabic is Syrian. If you speak one of these, [tell me what sounds off](https://github.com/1nexor/HumanMode/issues).
- Read the result before you send it.

## Questions or ideas?
[Open an issue](https://github.com/1nexor/HumanMode/issues).

## License
The code and guides are [MIT](LICENSE). The example texts keep their own licences, see [DATA-LICENSES.md](DATA-LICENSES.md).

HumanMode is an independent project and isn't made by Anthropic.
