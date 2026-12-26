# Where the work stands

1. First read: `read/in/b001..b092` to `read/out/`. `for n in ...; check.py bNNN` must say BAD 0 for every file.
2. Second read, separate: to `read/out2/`, checked with `check.py bNNN 2`. The second reader never opens `out/`.
   Before it starts, add the new city keys from `read/reports.md` to the list in RULES.md, so both reads spell towns alike.
3. `compare.py` writes `read/agree.json` and `read/diff/dNN.txt`. A judge settles each difference from the text, into `read/verdict/dNN.json`. The merge step (`compare.py settle`) is still to be written.
4. Join doubles: readers report many people who appear twice (`same` in their files and `read/reports.md`). Look for more by name, father and year across the whole set before settling.
5. `settle.py` with the rules, then the page.

Cost, measured 26 December: one reader takes two files and about 200,000 tokens, in about 6.5 minutes.
