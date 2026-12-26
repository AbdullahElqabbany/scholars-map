# rebuilds index.html and detail.json; needs build/source/entries.json (see the README)
cd "$(dirname "$0")"; P="${PYTHON:-python}"
"$P" -I -c "import sys,runpy; sys.path.insert(0,'.'); runpy.run_path('merge.py',run_name='__main__')" && "$P" -I rulers/rulers.py rulers && "$P" -I page.py
