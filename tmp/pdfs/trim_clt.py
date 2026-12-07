from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text();s=s.replace('under the same i.i.d./finite-variance conditions.', '(i.i.d.; finite variance).');p.write_text(s)
