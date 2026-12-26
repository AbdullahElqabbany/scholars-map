# Scholars map

Which cities the scholars of hadith lived in, year by year, from 11 to 742 AH: https://abdullahelqabbany.github.io/scholars-map/

The people are the memorisers of hadith in Tadhkirat al-Huffaz by Imam al-Dhahabi. The entries were read and translated by Claude and have not been checked by a scholar.

## What is stated and what is estimated

A dated stop has its year in the source. A home without years is placed by estimate: a scholar counts from the age of about 20, or for 40 years before passing away when no birth year is known, and two homes share that time equally. The page marks these as undated.

The coloured lands are approximate: a whole province takes the colour of the state that held most of it, and small states are left plain. About half of the dates in the table were checked against a source.

## Changing something

| File | What it holds |
| --- | --- |
| `build/scholars.json` | one line per person: names, years, homes, dated stays, each with its Arabic quote |
| `build/years.json` | years of passing away found in Siyar A'lam al-Nubala' or Tarikh al-Islam, used in place of the first file |
| `build/stays.py` | the stops of five Imams (Malik, al-Shafi'i, Ahmad, al-Bukhari, Muslim), turned into `five.json` by `five.py` |
| `build/cities.py`, `build/extra.py` | city names, extra places, spellings to join |
| `build/rulers/table.py` | who governed each province, by year; `corrections.json` lists what was fixed and the source |
| `build/rulers/shapes.json` | the province shapes, made once by `shapes.py` from al-Thurayya's places and regions |
| `build/geo.json` | coastline, lakes and rivers; the coastline is made by `coast.py` from Natural Earth 1:50m |
| `build/template.html` | the page |

Then run `bash build/run.sh`. It writes `index.html` and `detail.json`, and stops on a quote it cannot find in the book.

The run needs the text of the entries in `build/source/entries.json`, which is not in this repository. It is Tadhkirat al-Huffaz from OpenITI, cut into its numbered entries.

## Sources

- Arabic texts: OpenITI (Tadhkirat al-Huffaz, Siyar A'lam al-Nubala', Tarikh al-Islam, Tarikh Baghdad, Tarikh Dimashq)
- City positions: al-Thurayya gazetteer, Apache 2.0, with some added by hand in `build/extra.py`
- Coastlines and rivers: Natural Earth, public domain
