from pathlib import Path
import re
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text()
s=s.replace('\\colorlet{sectionaccent}{navy}',r'''\definecolor{sampleblue}{HTML}{2153AC}
\definecolor{observedgold}{HTML}{936000}
\definecolor{riskred}{HTML}{A52535}
\ifdefined\Monochrome
  \colorlet{navy}{black}\colorlet{teal}{black}\colorlet{plum}{black}
  \colorlet{rust}{black}\colorlet{ritorange}{black}\colorlet{sampleblue}{black}
  \colorlet{observedgold}{black}\colorlet{riskred}{black}
\fi
\colorlet{sectionaccent}{navy}''',1)
s=s.replace('\\begin{document}',r'''% Color key: population means teal; SD/variance purple; sample counts blue;
% observed values gold; alpha/beta red. Equations use navy as their base ink.
\everymath{\color{navy}}
\everydisplay{\color{navy}}
\begin{document}''')
a=s.index('\\key{t:} row = df.');b=s.index('\\colend',a)
s=s[:a]+r'''\key{t:} row = df. One-tail columns: use $\alpha/2$ for two-tail tests / CIs, $\alpha$ for one-tail tests. Two-tail columns: use $\alpha$ for two-tail, $2\alpha$ for one-tail. Lower cutoff = negative upper cutoff. CDF columns: seek $1-q$ for upper-tail area $q$. Welch: round df down to next listed row for conservative criticals (21.65 $\to$ 21).

\head[rust]{AI disclosure}
Codex (GPT-6) generated this sheet from course materials, including explanations, examples and LaTeX. Student verification is unconfirmed. Pre-exam preparation only; AI is prohibited during the exam.
''' +s[b:]
# Apply stable colors to matching mathematical symbols in the document body.
a=s.index('\\begin{document}');pre,body=s[:a],s[a:]
colors={r'\mu':'teal',r'\theta':'teal',r'\sigma':'plum',r'\alpha':'riskred',r'\beta':'riskred',r'\phi':'sampleblue',r'\SE':'plum','n':'sampleblue','N':'sampleblue','s':'plum','x':'observedgold','d':'observedgold'}
tok=re.compile(r'\\[A-Za-z]+|(?<![A-Za-z\\])[nNsxd](?![A-Za-z])')
def color_math(m):
    return tok.sub(lambda t:r'\mathcolor{'+colors[t[0]]+'}{'+t[0]+'}' if t[0] in colors else t[0],m[0])
body=re.sub(r'(?<!\\)\$[^$]*?(?<!\\)\$|\\\[.*?\\\]',color_math,body,flags=re.S)
p.write_text(pre+body)
Path('output/pdf/engr701_statistics_cheat_sheet_grayscale.tex').write_text('% Grayscale edition: keep beside the main standalone source.\n\\def\\Monochrome{1}\n\\input{engr701_statistics_cheat_sheet.tex}\n')
