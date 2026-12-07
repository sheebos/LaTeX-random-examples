from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex')
s=p.read_text()
s=s.replace('\\newcommand{\\head}[1]{\\par\\vspace{3pt}\\noindent\\colorbox{black!12}{\\parbox{\\dimexpr\\linewidth-2\\fboxsep}{\\bfseries #1}}\\par\\vspace{1pt}}\n\\newcommand{\\key}[1]{\\textbf{#1}}',r'''% Edit these palette values to customize the color theme.
\definecolor{navy}{HTML}{173E68}
\definecolor{teal}{HTML}{08685D}
\definecolor{plum}{HTML}{713B83}
\definecolor{rust}{HTML}{9B4218}
\definecolor{ritorange}{HTML}{D65A16}
\colorlet{sectionaccent}{navy}
\newcommand{\head}[2][navy]{\par\vspace{3pt}\colorlet{sectionaccent}{#1}\noindent\colorbox{#1!15}{\parbox{\dimexpr\linewidth-2\fboxsep}{\color{#1}\bfseries #2}}\par\vspace{1pt}}
\newcommand{\key}[1]{\textcolor{sectionaccent}{\textbf{#1}}}''')
s=s.replace('\\newcommand{\\banner}[1]{\\noindent\\textbf{ENGR-701 Statistics \\enspace | \\enspace #1}\\hfill\\textbf{Dec. 10, 2026}\\par\\hrule\\vspace{3pt}}',r'\newcommand{\banner}[1]{\noindent\textcolor{navy}{\textbf{ENGR-701 Statistics \enspace | \enspace #1}}\hfill\textcolor{rust}{\textbf{Dec. 10, 2026}}\par{\color{ritorange}\hrule}\vspace{3pt}}')
for letter,color in {'A':'navy','B':'navy','C':'plum','D':'teal','E':'teal','F':'rust','G':'navy','H':'rust','I':'plum','J':'teal','K':'rust'}.items():
    s=s.replace('\\head{'+letter, '\\head['+color+']{'+letter)
p.write_text(s)
p=Path('output/pdf/coverage_audit_and_student_review.txt');s=p.read_text();s=s.replace('Text size is 8.3 pt with 9.35 pt leading and 0.35 in margins.', 'Text size is 8.3 pt with 9.35 pt leading and 0.35 in margins. Headings\n  and key labels use navy, teal, plum, and rust accents with pale tinted panels;\n  body text and equations remain black for grayscale readability.');p.write_text(s)
