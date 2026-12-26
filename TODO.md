# To do

Stopped on 26 December 2026. The live page is correct as far as it goes: 2,960 scholars, the Hadith and Shafi'i filter, and a set of captions for each. It uses a first reading of all 92 parts of the Shafi'i books and a second reading of parts 1 to 66.

To pick up: check out `feat/shafii-scholars`, read this file, then start at the first open box. How each step works is in `build/shafii/NEXT.md`.

## 1. Missing journeys

Many scholars lived or taught in a city that their card only lists under "Also travelled to", because the books give no year for it. Imam al-Haramayn's four years in Makkah were one of these. His is fixed (pull request 5).

- [ ] Go back to the books for the 278 scholars in `build/shafii/journeys_todo.json`. For each: the order of the cities, how long he stayed, and a dated event before or after. Write it to `build/shafii/journeys.json` with the Arabic, as done for al-Juwayni. If the books give no order, leave the city where it is. About ten readers.
- [ ] Read the short visits of the best-known scholars too (902 scholars have at least one city in that line), and move any that were longer stays.
- [ ] Do the same for the hadith list, where 347 scholars have extra cities.
- [ ] Compare the cards of the 30 best-known scholars with an outside biography, to find what the seven books or the readers left out.

## 2. Second reading of the Shafi'i books

- [ ] Read parts 67 to 92 a second time: 13 readers, two parts each, following `build/source/shafii/read/SECOND.md`. A reader never opens the first reading.
- [ ] Run `check.py bNNN 2` on all 92 until each says BAD 0. Add the new towns from the reports, and a place for `dizmar` and `dirin`.
- [ ] Run `compare.py`, have the differences judged from the text into `read/verdict/`, then `compare.py settle`.

## 3. Mixed-up people

- [ ] Judge the likely doubles in `read/doubles.txt`. The answers go in `read/doubles.json`.
- [ ] Cut the entries that hold two men, and read the people touched twice: 279, 288, 3490, 3931, 3823, 3856, 1471, 3692, 3121, 4735, 1564, 1504 (its end belongs to 1495), 3826 (belongs to 2187), 3020, 4488 and 6397 (to 2171), 2327 (to 927), 1976 (not 615).
- [ ] Look at the entries the second readers named: 394, 10, 260, 4072, 553, 6174, 3612 and 5093, 4087, 150, 132, 2566, 945, 3288, 3328, 4155, 6931, 3338, 2169, 1343, 2000, 358, 65. Also 2392, 2413 and 2609, which are one man.
- [ ] Never run `join.py` or `batch.py` again. They would renumber everyone.

## 4. Finish the page

- [ ] Build without `sofar`. Fix what it prints under CAPTIONS TO FIX, and check the `CAME` list in `make.py` again.
- [ ] Check the five people whose years cannot be right: 119, 410, 1390, 1718, 1967.
- [ ] Run `rely.py` on the settled readings and update the table in `build/shafii/PLAN.md`.
- [ ] Update the About box, which says 66 of 92 parts.
- [ ] Test at 390, 690 and 1280 pixels with dark mode on, then open a pull request that includes the scripts.

## 5. Needs a person

- [ ] Ask a scholar about rule 4 (the earliest named source wins). It gives 249 for al-Za'farani, while five books and al-Dhahabi give 260.
- [ ] Have a scholar read the captions.
- [ ] Check the dates of the rulers from 740 to 851 AH.
- [ ] Decide on pull request 2 (paths of tasawwuf). It stays unmerged until it is approved, and has to be rebuilt on top of the joint page.

## What is on GitHub and what is not

Both readings (`build/source/shafii/read/out/` and `out2/`) and the readers' notes are on this branch, and new ones are added with a normal `git add`. The texts of the books and the numbered entries (`build/source/shafii/out/entries3.json`, `people2.json`) are only on the original computer. The readings point to those entry numbers, so do not delete `build/source/`.
