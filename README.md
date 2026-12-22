<p align="center"><img src="assets/banner.png" alt="HumanMode" width="800"></p>

<p align="center"><b>Make AI text sound like a person wrote it.</b><br>A free Claude plugin for English, Spanish, French, German, Dutch, Persian and Arabic.</p>

<p align="center">
<img src="https://img.shields.io/badge/version-1.4.0-8a2be2" alt="Version 1.4.0">
<img src="https://img.shields.io/badge/license-MIT-8a2be2" alt="MIT license">
<img src="https://img.shields.io/badge/languages-English%20%7C%20Spanish%20%7C%20French%20%7C%20German%20%7C%20Dutch%20%7C%20Persian%20%7C%20Arabic-8a2be2" alt="English, Spanish, French, German, Dutch, Persian and Arabic">
</p>

AI writing is often too neat: every sentence the same length, commas everywhere, big words. HumanMode rewrites it using what real people do, measured on millions of words written before ChatGPT.

## Example

| Before | After (everyday) |
|---|---|
| I am writing to follow up regarding my insurance claim, which was submitted on 3 March. I would greatly appreciate an update on its status, as well as clarity on any additional documentation that may be required. | Hi, I sent in my claim on 3 March and haven't heard anything since. Can you tell me where it's at? If you still need something from me let me know and I'll send it. |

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

## Use it

Just ask:

> Use HumanMode, everyday level: *[paste your text]*

| Level | For | Sounds like |
|---|---|---|
| **Super casual** | friends | "cant come tmr, u free sat?" |
| **Everyday** | emails, landlords, work | "I sent my claim two weeks ago and still haven't heard back." |
| **Academic** | school, university | "The results were mixed, partly because the sample was small." |
| **Super formal** | speeches, official letters | "My government wishes to express its deep concern." |

Extras:
- **Mistakes 1 or 2**: adds one or two small human slips. Off by default, and only for the first two levels.
- **My voice**: paste something you wrote yourself and it follows your style.

## How it works

<p align="center"><img src="assets/how-it-works.png" alt="1. Pick a level. 2. Find real writing on the same topic. 3. Rewrite each paragraph. 4. Check the style and look for lost facts." width="900"></p>

It comes with about 41,000 real human passages. The plugin's own scripts run without sending your text anywhere else. They need Python; without it, Claude uses the written guides only.

## Good to know
- It makes no promises about AI detectors. Those often get it wrong, in both directions.
- For school work it asks whose text it is first. It helps you improve your own writing, and it won't disguise AI work as yours.
- Spanish, French and German are new. Persian and Arabic rest on fewer texts than the others, and casual Arabic is Syrian. Do you speak one of these? [Tell me what sounds off](https://github.com/1nexor/HumanMode/issues).
- Read the result before you send it.

## What's inside

```
HumanMode/
├── .claude-plugin/     plugin name, version and install info
├── assets/             pictures on this page
├── skills/humanmode/
│   ├── SKILL.md        the main instructions
│   ├── references/     a guide for each level and the sources
│   ├── scripts/        tools that search and check texts
│   └── data/           the real human texts
├── CHANGELOG.md
├── DATA-LICENSES.md
└── LICENSE
```

## Questions or ideas?
[Open an issue](https://github.com/1nexor/HumanMode/issues).

## License
The code and guides are [MIT](LICENSE). The example texts keep their own licences, see [DATA-LICENSES.md](DATA-LICENSES.md).

HumanMode is an independent project and isn't made by Anthropic.
