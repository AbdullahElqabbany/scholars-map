# Scholars map

A map of where five Imams were, year by year, from 93 to 261 AH. Rough version: the stops were read, chosen and translated by Claude and have not been checked by a scholar.

`index.html` is the whole page and needs no server. The rest is how it is made.

## Changing a stop

1. Edit `build/stays.py`. Each stop has a city, from and to years, whether the books state the year, the caption, the English, and the first and last words of the Arabic sentence.
2. Rebuild from this folder:

   ```
   python -I build/build_data.py build/source data.json build/stays.py
   python -I build/build_page.py .
   ```

`build_data.py` copies the Arabic, volume and page out of the books. It reports a quote it cannot find, a scholar in two places at once, a stop outside his lifetime, and a solid dot whose year is missing from its own quote. One report is expected: al-Shafi'i in Makkah from 152, which is his birth in 150 plus the two years in the sentence.

## Sources

- Arabic texts: OpenITI (Siyar A'lam al-Nubala', Tarikh al-Islam, Tadhkirat al-Huffaz, Tarikh Baghdad, Tarikh Dimashq). The build reads the entries of these five Imams from `build/source/`, which is not in this repository.
- City positions: al-Thurayya gazetteer, Apache 2.0
- Coastlines and rivers: Natural Earth, public domain
