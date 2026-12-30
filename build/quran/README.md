# The Quran list

The people in the chains by which the Quran reached us, as they stand in the trees of al-Salasil al-Dhahabiyyah. Their lives are read from Ghayat al-Nihayah fi Tabaqat al-Qurra' by Ibn al-Jazari (d. 833), and cited by volume and page of the Bergstraesser edition: "Ibn al-Jazari 1:7".

## Steps

1. Each name in the trees was matched to its entry in Ghayat al-Nihayah. Several names of one man are one person here. This is done in the project of the trees, and brought in as a file.
2. An entry becomes number 20000 + its number in the book, and one of `others.json` 25000 + his number in the trees. A man who was already on the map keeps his number and his stops.
3. A reader reads each entry whole and writes the English by the rules in `RULES.md`. A second reader checks every English line against its Arabic. The result is `men.json`.
4. `make.py` places them in time by the map's own rules for estimates, and writes `source/quran/index.json` and `detail.json`. It stops if a quote is not in the entry, letter for letter.
5. `../together.py` puts the three lists on one map.
6. `compare.py` checks that every scholar who was on the map before still has the same name, years and stops.

`bash build/run.sh` does 4 and 5 with the rest of the map.

## Files

- `men.json`: every man on the list, with a quote and an English line for each city.
- `others.json`: 22 people of the chains whom Ghayat al-Nihayah does not have, read from other books. Their quotes are checked against the passages saved when they were read. What they are in the chains comes from the trees.
- `quotes.json`: lines from other books. Those with `no` add a stop to a man of Ghayat al-Nihayah: `b` is a book in `source/openiti`, `entry` is another entry of Ghayat al-Nihayah, and the build looks up the page of both. Those with `i` stand behind a caption; the lines of al-Nashr were copied from Wikisource, which shows no pages, so the build cannot check them.
- `towns.py`: towns the map did not have. Their positions are of the modern places, put in by hand; one marked `~` stands beside the town it is named with.
- `known.json`: the best known, so that search and captions lead with them.
- `left.json`: those left out, each with the reason.
- `later.json`: those who passed away after 840 AH, with their cities and sources. The map ends at 840, so they are not on it yet. The living are not in it, except id 73: al-Salasil al-Dhahabiyyah gives only his year of birth, 1333, so his year of passing has to be found first.
- `../source/quran/` (not in git): the text of the book by entry, and the dates printed in the trees.

## Rules

- Year of passing away: from the entry. Where the digital text differs from the scan of the 2017 edition, the scan is used and the card says so. Where the entry gives no year, the one printed beside the name in the trees is used, and the card says so.
- A nisbah such as al-Basri places a man only when the entry has nothing better, and the card says so.
- A city he visited with no year given stands in the journey, marked as an estimate, when the entry gives its order. Otherwise it is listed under "Also travelled to".
- Misr is al-Fustat before about 570, and Cairo after.
- For a man who was already on the map, a different year in Ghayat al-Nihayah is shown as another date. The year on the map stays, and a year that only says "about" or "after" and fits it is not repeated.
