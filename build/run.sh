# rebuilds index.html and detail.json; needs the texts in build/source (see the README, shafii/NEXT.md and quran/README.md)
cd "$(dirname "$0")"; P="${PYTHON:-python}"
"$P" -I -c "import sys,runpy; sys.path.insert(0,'.'); runpy.run_path('merge.py',run_name='__main__')" && "$P" -I rulers/rulers.py rulers && "$P" -I shafii/rulers.py && "$P" -I shafii/make.py $1 && "$P" -I quran/make.py && "$P" -I together.py && "$P" -I shafii/dates.py
