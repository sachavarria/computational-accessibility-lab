set -eu
sed 's/<!-- page -->/\\newpage/' paper.md | pandoc -f markdown -o paper.pdf --pdf-engine=xelatex -H style.tex -V mainfont="P052" -V sansfont="Nimbus Sans" -V geometry:margin=0.95in -V papersize=a4 -V fontsize=11pt -V colorlinks=true -V urlcolor=sea -M title-meta="The Computational Accessibility of Preference Formation"
pdftotext -layout paper.pdf /tmp/read.txt
python3 -c 'print([(len(p),p.strip().splitlines()[1][:45]) for p in open("/tmp/read.txt").read().split("\f") if p.strip()])'
