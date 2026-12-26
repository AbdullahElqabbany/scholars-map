# To do

Updated 26 December 2026. The map has 2,908 scholars, 11 to 840 AH. Both readings of the seven Shafi'i books are settled, the undated journeys are in, and doubles are joined. How each step works is in `build/shafii/NEXT.md`.

## Needs a person

- [ ] Decide on rule 5 (the earliest named source wins). It settles 51 dates, and in 11 of them most of the books give another year. For al-Za'farani it gives 249 on Ibn al-Sam'ani's word, who wrote some 300 years later, while six books, al-Dhahabi among them, give 260.
- [ ] Have a scholar read the captions and the one-line descriptions.
- [ ] Have someone who knows the period check the dates of the rulers from 740 to 851 AH. They were checked by AI only.
- [ ] Decide on pull request 2 (paths of tasawwuf). It stays unmerged until it is approved, and has to be rebuilt on top of the joint page.

## Known gaps

- 462 people are left out because the books give no year or no city for them.
- 27 dates are marked "disputed" on the card, since no rule settles them.
- 70 stops from the hadith list have no citation. Every stop from the Shafi'i books has one.
- Only the best-known scholars were compared with an outside biography.

## Do not

- Run `cut.py`, `join.py` or `batch.py` again. They would renumber everyone.
- Delete `build/source/`. The texts of the books and the numbered entries (`build/source/shafii/out/entries3.json`, `people2.json`) are only on the original computer, and the readings point to those entry numbers.
