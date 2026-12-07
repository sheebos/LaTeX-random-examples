from pathlib import Path
import re
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text();s=re.sub(r'\\mathcolor\{([^{}]+)\}\{([^{}]+)\}',r'{\\mathcolor{\1}{\2}}',s);p.write_text(s)
p=Path('output/pdf/engr701_statistics_cheat_sheet_grayscale.tex');p.write_text('% Grayscale: keep beside the main source.\n\\def\\Monochrome{1}\n\\IfFileExists{engr701_statistics_cheat_sheet.tex}{\\input{engr701_statistics_cheat_sheet.tex}}{\\input{output/pdf/engr701_statistics_cheat_sheet.tex}}\n')
