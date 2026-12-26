# Where the work stands

1. First read: `read/in/b001..b092` to `read/out/`. `check.py bNNN` must say BAD 0 for every file. What the readers reported is in `read/reports.md` (git-ignored): new towns with where they are, doubles, wrong joins, doubtful points.
2. Second read, separate: to `read/out2/`, checked with `check.py bNNN 2`. The second reader never opens `out/` or `reports.md`.
   Before it starts, add the towns from `read/reports.md` to the list in RULES.md, so both reads spell towns alike.
3. `compare.py` writes `read/agree.json` and `read/diff/dNN.txt`. A judge settles each difference from the text, into `read/verdict/dNN.json`: `{"812.3":"yes"}` when that line is right, `"no"` when it is not, or an object with what to change (`{"y":505}`, null removes a field). `compare.py settle` then writes `read/final.json` and lists what is still open.
4. `doubles.py` lists likely doubles in `read/doubles.txt` (from the readers and by program). Answers go to `read/doubles.json` as `{"a-b":"same"}` or `"different"`. Joining two people is the union of their claims, since every claim carries its entry number.
5. Entries that hold two men (named in `reports.md`: 279, 288, 3490, 3931, 3823, 3856, 1471, 3121, 4735 and others): cut them and append the second man at the end of `entries3.json`, so the numbers stay valid. Do not run `join.py` again after the reading has begun: it would renumber the people. Then read only the people touched, twice, as an extra file.
6. Towns: add key, Arabic, English and position to a table for this map (`extra.py` has the pattern; positions first from `coords.json`, al-Thurayya). One spelling per town in `alias.json` (mayhanah = mihana, takrit = tikrit, jur = firuzabad, shahrastan = shahristan).
7. `make.py` applies the rules and writes `shafii/index.html` and `shafii/detail.json` (`make.py first` tries it on the first read alone; do not commit that page). `rulers.py` carries the table of rulers on to 851 AH. `about.html` is the text behind the "i" button. Then `rely.py` again on the full reading, and its table in PLAN.md.

Cost, measured 26 December: one reader takes two files and about 200,000 tokens, in 6 to 9 minutes.

# One map for all scholars (decided 26 December, built the same day)

One page at the live address: all scholars by default, a filter at the top left for the kind (Hadith, Shafi'i, later Hanafi, Sufis, Quran), and tags on the card of each scholar.

- Order: `merge.py` (hadith, to `source/`), `shafii/compare.py`, `shafii/make.py`, `together.py` (writes `index.html` and `detail.json`). `page.py` is no longer used.
- `overlap.json`: the 136 scholars on both lists, read by eye. Their record is settled with the Shafi'i books, with Tadhkirat al-Huffaz as one more book. The five Imams keep the journeys read by hand. Scholars only on the hadith list have the same cities and years as on the live page (checked).
- `together.py` gives a Shafi'i scholar the number 10000 + his own; one on both lists keeps his hadith number.
- The paths of tasawwuf stay out until he decides on pull request 2. The green land from that pull request is on this page.
- Pull request 3 holds only the two page files, made from `main`. The scripts come with the finished version.
- To raise with him: rule 4 (earliest named source) gives al-Za'farani 249, on al-Sam'ani's word, against 260 in five books and in al-Dhahabi. The live page has 260.

## Captions

`build/story.py` holds one set for each kind. The build prints CAPTIONS TO FIX when a year, a city or an Arabic line no longer fits, so read that after the second reading is settled. `CAME` in `make.py` lists the scholars whose undated home starts in the year they came to it. Check it again after the second reading, since `homes[].from` may cover them by then.

## Undated journeys

He opened Imam al-Haramayn's card and asked whether we had every detail: the four years in Makkah stood only in "Also travelled to" at the bottom. The readers did record it under `seen`, which the card shows as a footnote and the timeline leaves out. His journey is placed by hand in `journeys.json`, which `make.py` adds to the stays.

902 scholars have a city only under `seen`. About 280 of them lived, taught, judged or stayed beside the Sanctuary there (279 by a search for those verbs, before the second reading is in). About 855,000 characters, so roughly ten readers.

After the second reading is compared, give those people to readers with one question: in what order did he live in these cities, for how long, and what dated event stands before or after? Short visits stay under `seen`. Same form as `journeys.json`: the exact quote, `about` true, `sure` false, and a `note` saying what the year is worked out from. If the text gives no order, leave the city under `seen`. The 347 on the hadith list with extra cities come after that.
