# Scholars map

This map is now part of asaneed.net: https://asaneed.net/map/. Its data is in the database there, and new work is done in that repository.

This repository is kept as it was on 30 December 2026. The last full version of the page is at commit dbd630e. `index.html` now sends old links on, so `build/run.sh` must not be run here again: it would write the old page over it. `dates.html`, on how the dates are chosen, still opens here.

Which cities the scholars of hadith, the Shafi'i scholars and the people in the chains of the Quran lived in, year by year, from 11 to 840 AH.

The people are the memorisers of hadith in Tadhkirat al-Huffaz by Imam al-Dhahabi, and the Shafi'i scholars in seven books of tabaqat (`build/shafii/PLAN.md` names them and gives the rules for dates that conflict), and the people in the chains of the Quran, from Ghayat al-Nihayah by Ibn al-Jazari (`build/quran/README.md`). The entries were read and translated by Claude and have not been checked by a scholar.

## What is stated and what is estimated

A dated stop has its year in the source. A home without years is placed by estimate: a scholar counts from the age of about 20, or for 40 years before passing away when no birth year is known, and two homes share that time equally. The page marks these as undated.

The faint green land is drawn by hand from general history, and is only a rough picture of how far Islam had reached in a year.

The coloured lands are approximate: a whole province takes the colour of the state that held most of it, and small states are left in the plain green. About half of the dates in the table were checked against a source.

## Changing something

| File | What it holds |
| --- | --- |
| `build/scholars.json` | one line per person: names, years, homes, dated stays, each with its Arabic quote |
| `build/share.py` | gives towns that the books date to one year each a part of it |
| `build/journeys.json` | journeys the books give in order without a year, with the quote and how the years were worked out |
| `build/cites.py` | sentences from other books for a city the scholar's own entry does not name; it looks each one up and writes `cites.json` with the page |
| `build/lives.py` | lives settled by hand from the books after a comparison with outside biographies; `lives.json` holds them, and they replace the estimates |
| `build/shafii/` | the same for the Shafi'i scholars: the plan, the readings' rules, `journeys.json`, `hand.json` and the scripts; `NEXT.md` explains the steps |
| `build/quran/` | the same for the chains of the Quran: `men.json`, `others.json`, the readers' rules and the scripts; its `README.md` explains the steps |
| `build/story.py` | the captions that show while the map plays |
| `build/years.json` | years of passing away found in Siyar A'lam al-Nubala' or Tarikh al-Islam, used in place of the first file |
| `build/stays.py` | the stops of five Imams (Malik, al-Shafi'i, Ahmad, al-Bukhari, Muslim), turned into `five.json` by `five.py` |
| `build/cities.py`, `build/extra.py` | city names, extra places, spellings to join |
| `build/rulers/table.py` | who governed each province, by year; `corrections.json` lists what was fixed and the source |
| `build/rulers/shapes.json` | the province shapes, made once by `shapes.py` from al-Thurayya's places and regions |
| `build/rulers/extent.py` | the green land, by year; it needs shapely and writes `extent.json` |
| `build/geo.json` | coastline, lakes and rivers; the coastline is made by `coast.py` from Natural Earth 1:50m |
| `build/template.html` | the page |

Then run `bash build/run.sh`. It writes `index.html` and `detail.json`, and stops on a quote it cannot find in the book.

After a change in `extent.py`, run that file first.

The run needs the texts in `build/source/`, cut into their entries, which are not in this repository. They are from OpenITI.

## Sources

- Arabic texts: OpenITI (Tadhkirat al-Huffaz, Siyar A'lam al-Nubala', Tarikh al-Islam, Tarikh Baghdad, Tarikh Dimashq, Tabaqat Ibn Sa'd, and the seven books of tabaqat)
- City positions: al-Thurayya gazetteer, Apache 2.0, with some added by hand in `build/extra.py`
- Coastlines and rivers: Natural Earth, public domain
