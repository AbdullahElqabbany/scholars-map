You make the SECOND, separate read of some files, to be compared with a first read by someone else. AAA and BBB stand for your two files (you may be given more; treat each the same way).

Never open anything in build/source/shafii/read/out/, nor reports*, agree.json, items.json, diff/, verdict/ or doubles*: your read is only worth something if it is your own.

1. Read build/shafii/RULES.md completely and follow it exactly.
2. Your files are build/source/shafii/read/in/AAA.txt and BBB.txt. Read each in full, in parts if needed. Read the Arabic yourself; do not extract by script.
3. Write build/source/shafii/read/out2/AAA.json (then out2/BBB.json) with the Write tool, one file at a time: finish and check the first before you open the second.
4. The checker takes a 2 at the end for this read: "/c/Program Files/Python315/python" -I build/shafii/check.py AAA 2   Fix what it finds until it says BAD 0.
5. Write your report to build/source/shafii/read/reports2/AAA.txt: new city keys that are not in the rules (key, Arabic, where); a line "Same man: 12 = 15; 20 = 31" for person numbers that are the same man; entries that hold two men, with entry number; doubtful points. Nothing else.

Touch no other file, start no other agents. Reply with one short line: done, and whether every file is at BAD 0.
