#!/bin/sh
# Rebuild the tables, the chart and report.pdf. Run it in this folder: sh build.sh ROSTERS.csv
# ROSTERS.csv is version 2.1.3 of the roster file (README.md has the address). Needs pandas, matplotlib, pandoc, tectonic, pdfinfo and shasum. Stops at the first check that fails.
set -e
echo "19d284f99ee1417581db5228e8212b3ef2bd8b68da862aa93526a4d17e0bc187  $1" | shasum -a 256 -c -
python3 places.py
python3 count.py "$1"
python3 chart.py
python3 check_report.py
pandoc report.md -o report.pdf --pdf-engine=tectonic -V geometry:margin=0.5in -V fontsize=10pt -V linestretch=0.90 -V colorlinks=true -V urlcolor=NavyBlue \
  -V header-includes='\usepackage{float,etoolbox,titlesec}\titlespacing*{\subsection}{0pt}{7pt plus 2pt}{2pt}\titleformat*{\section}{\Large\bfseries\raggedright}\floatplacement{figure}{H}\newcounter{tables}\AtBeginEnvironment{longtable}{\stepcounter{tables}\ifnum\value{tables}=3\relax\newpage\fi\footnotesize}\AtBeginDocument{\setlength{\parskip}{2.5pt plus 1pt}\setlength{\intextsep}{4pt}\setlength{\abovecaptionskip}{3pt}\setlength{\LTpre}{4pt}\setlength{\LTpost}{3pt}}' -V author-meta="Dharit Shah" \
  -V title-meta="How many 2025-26 NCAA teams would have been over a 20\% cap on international athletes? A count based on hometowns"
[ "$(pdfinfo report.pdf | awk '/^Pages/{print $2}')" = 3 ] || { echo "report.pdf is not three pages"; exit 1; }
