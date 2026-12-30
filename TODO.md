# To do

Updated 30 December 2026. The map has 3,368 people, 11 to 840 AH, and 580 of them are on the Quran list. Both readings of the seven Shafi'i books are settled, the undated journeys are in, and doubles are joined. How each step works is in `build/shafii/NEXT.md`.

## Needs a person

- [ ] Have a scholar look at the order of the books and the list of dates they differ on, both on `dates.html`.
- [ ] Have a scholar read the captions and the one-line descriptions.
- [ ] Have someone who knows the period check the dates of the rulers from 740 to 851 AH. They were checked by AI only.
- [ ] Decide on the paths of tasawwuf. GitHub marks pull request 2 as merged since 26 December, because pull request 7 was built on top of it. Of its work only the green land (how far Islam had reached) is on the page. The three paths are not, and wait for approval.

- [ ] Have a scholar read the Quran list: the lines on the cards, and the notes marked `flag` in `build/quran/men.json`.

## Known gaps

- Of the people in the chains of the Quran, 146 are left out: no year, no city, or a doubtful match to the book. `build/quran/left.json` gives the reason for each. Another 116 from after 840 wait in `build/quran/later.json`; 32 of them have no year and are placed there by where they stand in the chains.
- 462 people of the other two lists are left out because the books give no year or no city for them.
- About ten stops rest on a name only ("al-Basri", of Basrah). The English line on the card shows it. The weakest is al-Masarjisi (900) in Nishapur after 350: no book here says he went back.
- The 124 best-known scholars were compared with an outside biography, and 86 of them were corrected from the books. The others were not compared.
- Gaps the books here do not fill: Abu Dawud's years in Tarsus, al-Nasa'i as judge of Hims (no year), Ibn Hazm's exile in Almeria and Seville.

## Do not

- Run `cut.py`, `join.py` or `batch.py` again. They would renumber everyone.
- Delete `build/source/`. The texts of the books and the numbered entries (`build/source/shafii/out/entries3.json`, `people2.json`) are only on the original computer, and the readings point to those entry numbers.
