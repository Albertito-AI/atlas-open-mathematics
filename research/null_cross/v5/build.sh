set -e
python -B figures.py
for pass in 1 2;do
 pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode Five_Spheres_V.tex >build.log || { tail -24 build.log;exit 1; }
done
tail -3 build.log
grep -E 'Overfull|Warning' build.log|head -30
