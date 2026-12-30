# To do

Updated 27 December 2026. The map has 2,881 scholars, 11 to 840 AH. Both readings of the seven Shafi'i books are settled, the undated journeys are in, and doubles are joined. How each step works is in `build/shafii/NEXT.md`.

## Needs a person

- [ ] Have a scholar look at the order of the books and the list of dates they differ on, both on `dates.html`.
- [ ] Have a scholar read the captions and the one-line descriptions.
- [ ] Have someone who knows the period check the dates of the rulers from 740 to 851 AH. They were checked by AI only.
- [ ] Decide on the paths of tasawwuf. GitHub marks pull request 2 as merged since 26 December, because pull request 7 was built on top of it. Of its work only the green land (how far Islam had reached) is on the page. The three paths are not, and wait for approval.
- [ ] Read through `build/known.json`: whom the search puts first for a shared name.

## Later

- The Quran list, with Ibn al-Jazari (833). Then take his line out of the missing in `build/known.json` and give it his number.

## Known gaps

- 462 people are left out because the books give no year or no city for them.
- About ten stops rest on a name only ("al-Basri", of Basrah). The English line on the card shows it. The weakest is al-Masarjisi (900) in Nishapur after 350: no book here says he went back.
- The 124 best-known scholars were compared with an outside biography, and 86 of them were corrected from the books. The other 2,757 were not compared.
- Gaps the books here do not fill: Abu Dawud's years in Tarsus, al-Nasa'i as judge of Hims (no year), Ibn Hazm's exile in Almeria and Seville.

## Do not

- Run `cut.py`, `join.py` or `batch.py` again. They would renumber everyone.
- Delete `build/source/`. The texts of the books and the numbered entries (`build/source/shafii/out/entries3.json`, `people2.json`) are only on the original computer, and the readings point to those entry numbers.
