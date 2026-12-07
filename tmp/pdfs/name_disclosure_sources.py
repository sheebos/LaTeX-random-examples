from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text();a=s.index('\\par\\key{AI disclosure:}');b=s.index('\\colend',a);s=s[:a]+r'''\par\key{AI disclosure:} Codex (GPT-6) generated this reference from ENGR-701 Statistics slides (Oct. 15--29, 2026) and Statistics Homework--Solutions. I reviewed the material for reference use. No AI will be used during the exam.
'''+s[b:];p.write_text(s)
