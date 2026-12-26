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

# One map for all scholars (decided 26 December)

He does not want the Shafi'i map at its own address. One page at the live address: all scholars by default, a filter for the kind (Hadith, Shafi'i, later Hanafi, Sufis, Quran), and tags on a scholar who is on more than one list. Pull request 3 (the Shafi'i page alone at /shafii/) must not be merged; close it when the joint page has its own.

- `overlap.json`: scholars on both lists. Numbers are those of `scholars.json` / `five.json` and of `people2.json`.
- Builder: treat Tadhkirat al-Huffaz as one more book (`dhahabi`, al-Dhahabi, 748) in `make.py`. Each person of `scholars.json` becomes claims with quotes (years.json for years from his other books), so a scholar on both lists gets one record settled by the same rules, and hadith rows get their book and page as well. Keep from `merge.py`: the Companions (`co`), start at 11 AH, `FOUNDED`, `INSIDE`, the five Imams read by hand. Test: for scholars only on the hadith list the stops must equal those of the live page.
- `p.t`: list of tags, "h" and "s". Filter: one small button by the title, "All scholars", opens a short list with one choice; the card shows the tags in small grey. Counts, circles, search, play and city history follow the filter. Opening someone outside the filter from a link goes back to all.
- A tag means "is in these books", so Imam Ahmad and others are in the Shafi'i books as students of Imam al-Shafi'i. The page says so in About.
- The paths of tasawwuf stay out until he decides on pull request 2.
- He sees it (private artifact c684b5b5-1804-40df-ba78-b96fdb836644, republish) before it goes live.
