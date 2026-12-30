# The Quran list

The men and women in the chains by which the Quran reached us, as they stand in the trees of al-Salasil al-Dhahabiyyah. Their lives are read from Ghayat al-Nihayah fi Tabaqat al-Qurra' by Ibn al-Jazari (d. 833), and cited by volume and page of the Bergstraesser edition: "Ibn al-Jazari 1:7".

## Steps

1. Each name in the trees was matched to its entry in Ghayat al-Nihayah. Several names of one man are one person here. This is done in the project of the trees, and brought in as a file.
2. An entry becomes number 20000 + its number in the book. A man who was already on the map keeps his number and his stops.
3. A reader reads each entry whole and writes the English by the rules in `RULES.md`. A second reader checks every English line against its Arabic. The result is `men.json`.
4. `make.py` places them in time by the map's own rules for estimates, and writes `source/quran/index.json` and `detail.json`. It stops if a quote is not in the entry, letter for letter.
5. `../together.py` puts the three lists on one map.
6. `compare.py` checks that every scholar who was on the map before still has the same name, years and stops.

`bash build/run.sh` does 4 and 5 with the rest of the map.

## Files

- `men.json`: every man on the list, with a quote and an English line for each city.
- `towns.py`: towns the map did not have. Their positions are of the modern places, put in by hand; one marked `~` stands beside the town it is named with.
- `known.json`: the best known, so that search and captions lead with them.
- `left.json`: those left out, each with the reason.
- `later.json`: those who passed away after 840 AH, with their cities and sources. The map ends at 840, so they are not on it yet.
- `../source/quran/` (not in git): the text of the book by entry, and the dates printed in the trees.

## Rules

- Year of passing away: from the entry. Where the digital text differs from the scan of the 2017 edition, the scan is used and the card says so. Where the entry gives no year, the one printed beside the name in the trees is used, and the card says so.
- A nisbah such as al-Basri places a man only when the entry has nothing better, and the card says so.
- A city he visited with no year given is listed under "Also travelled to".
- Misr is al-Fustat before about 570, and Cairo after.
- For a man who was already on the map, a different year in Ghayat al-Nihayah is shown as another date. The year on the map stays.
