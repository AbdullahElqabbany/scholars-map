# How the Shafi'i readings are settled

What is left, in order: `TODO.md` at the top of the repository.

1. First read: `read/in/b001..b092` to `read/out/`. `check.py bNNN` must say BAD 0 for every file. What the readers reported is in `read/reports.md` (git-ignored): new towns with where they are, doubles, wrong joins, doubtful points.
2. Second read, separate: to `read/out2/`, checked with `check.py bNNN 2`. The second reader never opens `out/` or `reports.md`.
   Before it starts, add the towns from `read/reports.md` to the list in RULES.md, so both reads spell towns alike.
3. `compare.py` writes `read/agree.json` and `read/diff/dNN.txt`. A judge settles each difference from the text, into `read/verdict/dNN.json`: `{"812.3":"yes"}` when that line is right, `"no"` when it is not, or an object with what to change (`{"y":505}`, null removes a field). `compare.py settle` then writes `read/final.json` and lists what is still open.
4. `doubles.py` lists likely doubles in `read/doubles.txt` (from the readers and by program). Answers go to `read/doubles.json` as `{"a-b":"same"}` or `"different"`. Joining two people is the union of their claims, since every claim carries its entry number.
5. Entries that hold two men (named in `reports.md`: 279, 288, 3490, 3931, 3823, 3856, 1471, 3121, 4735 and others): cut them and append the second man at the end of `entries3.json`, so the numbers stay valid. Do not run `join.py` again after the reading has begun: it would renumber the people. Then read only the people touched, twice, as an extra file.
6. Towns: add key, Arabic, English and position to a table for this map (`extra.py` has the pattern; positions first from `coords.json`, al-Thurayya). One spelling per town in `alias.json` (mayhanah = mihana, takrit = tikrit, jur = firuzabad, shahrastan = shahristan).
7. `run.sh` builds the whole page. With `sofar` it uses the readings as they stand, without it the settled `read/final.json`. `rulers.py` carries the table of rulers on to 851 AH. `about.html` is the text behind the "i" button.

Cost, measured 26 December: one reader takes two files and about 200,000 tokens, in 6 to 9 minutes.

# One map for all scholars (decided 26 December, built the same day)

One page at the live address: all scholars by default, a filter at the top left for the kind (Hadith, Shafi'i, later Hanafi, Sufis, Quran), and tags on the card of each scholar.

- Order: `merge.py` (hadith, to `source/`), `shafii/compare.py`, `shafii/make.py`, `together.py` (writes `index.html` and `detail.json`). `page.py` is no longer used.
- `overlap.json`: the 136 scholars on both lists, read by eye. Their record is settled with the Shafi'i books, with Tadhkirat al-Huffaz as one more book. The five Imams keep the journeys read by hand. Scholars only on the hadith list have the same cities and years as on the live page (checked).
- `together.py` gives a Shafi'i scholar the number 10000 + his own; one on both lists keeps his hadith number.
- The paths of tasawwuf stay out until they are approved. GitHub marks pull request 2 as merged, because pull request 7 was built on top of it, but only the green land from it is on this page.

## Captions

`build/story.py` holds one set for each kind. The build prints CAPTIONS TO FIX when a year, a city or an Arabic line no longer fits, so read that after the second reading is settled. `CAME` in `make.py` lists the scholars whose undated home starts in the year they came to it. Check it again after the second reading, since `homes[].from` may cover them by then.

## Undated journeys

A city without a year used to sit only in "Also travelled to". Readers went back to the books and put those cities in order. `journeys.json` holds 228 Shafi'i scholars and `../journeys.json` 194 hadith scholars. Each stay has the quote, `about` true, `sure` false, and a `note` saying what its years are worked out from. Where a man has a journey on both lists, each fills the years the other leaves open, and a dated year always wins.

`hand.json` holds the few men corrected by eye after comparing the best-known scholars with outside biographies: what to leave out, what to add, and why. `MEANT` in `make.py` has the two men whose only printed year cannot be right.

`../lives.json` holds 86 whole lives settled by hand in December 2026 for the best-known scholars of both lists. Each stop has the Arabic words, copied by script from the book, with the page. `together.py` calls `lives.put`, which puts them over the estimates. To add more: write a file as the top of `../lives.py` shows, run `lives.py check FILE`, have a second reader go over it, then run `lives.py add FILE` before the next build. The comparisons and the readers' sheets are in `build/source/outside/`. The books used are the four big texts in `build/source/openiti/` (Siyar, Tarikh Baghdad, Tarikh al-Islam, Tabaqat Ibn Sa'd), the Tadhkirah and the Shafi'i books.

The map keeps one city a year. Where the books date several towns to one year, `../share.py` gives each its part of that year, in the order the books name them; `order` in `hand.json` is for the few named in another order. `together.py` prints TOWNS LOST IN THE JOIN if a town on the hadith list's card is missing from the joint one.

An estimate no longer sends a man back to a city he had left, once the books date him in a later home. Four men who did go back are in `hand.json`.

## State of the readings

Both readings of all 98 parts are settled (`read/final.json`, 537 people had at least one difference). Never run `cut.py`, `join.py` or `batch.py` again. `compare.py settle` is safe to run.
