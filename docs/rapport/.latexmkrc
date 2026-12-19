# .latexmkrc — configuration latexmk pour le rapport
# Compilation : latexmk -pdf main.tex

$pdf_mode = 1;               # pdflatex
$pdflatex = 'pdflatex -interaction=nonstopmode -synctex=1 -file-line-error %O %S';
$out_dir = 'build';          # dossier de sortie
$aux_dir = 'build';          # fichiers auxiliaires

# Nettoyage étendu
$clean_ext = 'synctex.gz synctex.gz(busy) run.xml bbl bcf blg fdb_latexmk fls lof lot lol toc out aux log nav snm vrb';

@default_files = ('main.tex');
