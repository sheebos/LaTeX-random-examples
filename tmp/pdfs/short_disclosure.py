from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text();a=s.index('\\head[rust]{AI disclosure}');b=s.index('\\colend',a);s=s[:a]+r'''\par\key{AI disclosure:} Codex (GPT-6) generated this sheet's explanations, examples and LaTeX from course materials. Student verification unconfirmed. Pre-exam use only; AI prohibited during exam.
'''+s[b:];p.write_text(s)
