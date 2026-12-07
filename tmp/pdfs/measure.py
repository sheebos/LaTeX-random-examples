from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text();s=s.replace('\\newcommand{\\colstart}{','\\newsavebox{\\columnbox}\n\\newcommand{\\colstart}{\\begin{lrbox}{\\columnbox}')
s=s.replace('\\newcommand{\\colend}{\\end{minipage}}','\\newcommand{\\colend}{\\end{minipage}\\end{lrbox}\\typeout{COLUMN HEIGHT: \\the\\dimexpr\\ht\\columnbox+\\dp\\columnbox\\relax}\\usebox{\\columnbox}}')
p.write_text(s)
