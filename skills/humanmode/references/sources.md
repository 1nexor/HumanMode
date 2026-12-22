# Where the human text comes from

Everything was written before ChatGPT's release (30 November 2022). "Bundled" passages are in `data/en`, `data/nl`, `data/fa` and `data/ar`, each with its source and licence. "Measured" texts only fed the statistics in `data/profiles*.json`; none of their text is included.

## English

| Level | Source | Period | Use | Terms |
|---|---|---|---|---|
| Super casual | Public Ubuntu community chat rooms (UK, Ireland, US), irclogs.ubuntu.com | 2009-2021 | bundled (usernames left out) | publicly logged; listed as public domain by the Common Pile |
| Super casual | NUS SMS Corpus, native speakers (Chen & Kan 2013, Language Resources and Evaluation 47(2)) | to 2015 | measured | research corpus |
| Everyday | Personal blogs under CC BY or CC0, found through CommonCrawl-CreativeCommons | to Jan 2020 | bundled (link with each passage) | CC BY / CC0 |
| Everyday | CFPB Consumer Complaint Database | 2015 - Oct 2022 | bundled, measured | CC0 |
| Everyday | Enron email archive; Reddit sample from ConvoKit | 1999-2002; 2018 | measured | not redistributed |
| Academic | PERSUADE 2.0 student essays (Crossley et al. 2024, Assessing Writing 61) | before 2022 | bundled, measured | CC BY 4.0 |
| Academic | Open-access papers from peS2o / Common Pile | 1991-2021 | bundled (link with each passage), measured | CC BY |
| Academic | Charles University Bachelor Theses, Style Features | 2006-2026 | measured (contains no text) | CC BY 4.0 |
| Super formal | UN General Debate Corpus (Baturo, Dasandi, Mikhaylov 2017) | 1970-2015 | bundled, measured | CC0 |
| Super formal | UK Hansard | 2015-2021 | bundled, measured | Open Parliament Licence |
| Super formal | Foreign Relations of the United States | 1961-68 | bundled, measured | public domain |

## Dutch

| Level | Source | Period | Use | Terms |
|---|---|---|---|---|
| Super casual | Public Dutch Ubuntu chat rooms, irclogs.ubuntu.com | 2009-2021 | bundled (usernames left out) | publicly logged; listed as public domain by the Common Pile |
| Super casual, Everyday | Dutch subreddits via ConvoKit | to Oct 2018 | measured | not redistributed |
| Everyday | Personal and book blogs under CC BY or CC0, found through CommonCrawl-CreativeCommons | to Jan 2022 | bundled (link with each passage) | CC BY / CC0 |
| Everyday | Dutch Book Reviews Dataset (Van der Burgh & Verberne 2019) | to 2019 | measured | CC BY-NC-SA, not redistributed |
| Everyday, Academic | CLiPS Stylometry Investigation corpus (Verhoeven & Daelemans 2014) | 2012-2015 | measured | CC BY-NC-SA, not redistributed |
| Academic | Reports of the Planbureau voor de Leefomgeving, via Dutch Dynaword | to 2021 | bundled, measured | CC0 |
| Super formal | Handelingen of the Tweede Kamer | 1994 - Oct 2022 | bundled, measured | CC0 |
| Super formal | Letters from ministers to the Tweede Kamer | to Oct 2022 | bundled, measured | public government documents |
| Comparison | Dutch answers by GPT-4 (ultra_feedback_dutch) | 2023 | measured, as the AI side | Apache 2.0 |

## Persian

| Level | Source | Period | Use | Terms |
|---|---|---|---|---|
| Super casual | Public Iranian Ubuntu chat room, irclogs.ubuntu.com | 2011-2020 | bundled (usernames left out), measured | publicly logged; the archive is listed as public domain by the Common Pile |
| Everyday | Discussion pages of Persian Wikipedia | to 2021 | bundled (link with each passage), measured | CC BY-SA 3.0 |
| Academic | Abstracts from open-access journals, found through DOAJ | 2005-2021 | bundled (link with each passage), measured | CC BY |
| Super formal | Persian texts of treaties and declarations, and parliament debates of 1947-1953, from Persian Wikisource | to 1953; treaties later | bundled (link with each passage), measured | published there as public domain |

## Arabic

| Level | Source | Period | Use | Terms |
|---|---|---|---|---|
| Super casual (Syrian) | Forum, blog and website posts picked by Syrian words from FineWeb2, North Levantine part | crawled to 2022 | measured only, not bundled: the posts belong to their writers | ODC-By for the collection |
| Super casual (Syrian) | Homsi Syrian Dialect Vocabulary Dataset, by usermma, 91 phrases picked by hand | | bundled | Apache 2.0 |
| Super casual (Syrian) | Tatoeba, North Levantine sentences, 16 picked by hand (some writers may be Lebanese) | 2014-2022 | bundled (writer and link with each) | CC BY 2.0 |
| Everyday | Discussion pages of Arabic Wikipedia | to 2021 | bundled (link with each passage), measured | CC BY-SA 3.0 |
| Academic | Abstracts from open-access journals, found through DOAJ | 2005-2021 | bundled (link with each passage), measured | CC BY |
| Super formal | UN Parallel Corpus v1.0 (Ziemski, Junczys-Dowmunt, Pouliquen 2016) | 1990-2014 | bundled, measured | free to use, credit to the United Nations |

## Changes made to the passages
Texts were cut into passages and whitespace was tidied. Usernames were left out of chat messages. Passages with contact details, slurs or sensitive topics were filtered out automatically, which isn't perfect.

## Known limits
- Persian and Arabic rest on far less text than English and Dutch: about 119,000 and 68,000 words, plus 84,000 words of Syrian posts that were only measured. Casual Arabic is Syrian only, and just 107 short example phrases are bundled.
- There are no Persian or Arabic emails in it. The advice on greetings, politeness and AI habits in those two languages is general knowledge, not measurement.
- The formal Persian is legal and partly from around 1950. Much of the formal Arabic was translated by UN staff.
- The Persian and Arabic guides haven't been reviewed by a native-speaking editor yet.
- The chat rooms belong to a computer community, so some messages are about computers. Most of those were filtered out.
- The English texting numbers rest on 30 people and slang from before 2015.
- The Dutch casual numbers rest on Reddit comments, not private chats. There are no Dutch emails in it.
- The Dutch student texts behind the academic numbers are Flemish.
- School essays are from US grades 6 to 12.
- Some UN speeches and letters are official translations into English.
- The AI comparison for Dutch is GPT-4 from 2023. Newer models may have other habits.

Did you write one of these passages and want it removed? Open an issue on the GitHub page and it will be taken out.
