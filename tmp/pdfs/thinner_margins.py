from pathlib import Path
import re
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text()
colors={r'\mu':'teal',r'\theta':'teal',r'\sigma':'plum',r'\alpha':'riskred',r'\beta':'riskred',r'\phi':'sampleblue',r'\SE':'plum','n':'sampleblue','N':'sampleblue','s':'plum','x':'observedgold','d':'observedgold'}
tok=re.compile(r'\\[A-Za-z]+|(?<![A-Za-z\\])[nNsxd](?![A-Za-z])')
def colored(t):
    return re.sub(r'(?<!\\)\$[^$]*?(?<!\\)\$',lambda m:tok.sub(lambda a:r'{\mathcolor{'+colors[a[0]]+'}{'+a[0]+'}}' if a[0] in colors else a[0],m[0]),t)
# Keep additions near their related concepts; font size is unchanged.
adds=[
('\\colend\\hfill\n\\colstart\n\\head[navy]{B continued',r'\key{Operators:} $\sum$ means add; $|u|$ absolute value; $\lfloor h\rfloor$ rounds down.'),
('\\head[teal]{J. t-table p-value bounds',r'\key{Plot choice:} histogram: distribution shape (bin-dependent); scatter: relationship; empirical CDF: cumulative fractions/quantiles; box: compare groups.'),
('\\head[rust]{F. Confidence',r'\key{Table example:} $P(-1.75<Z<1.75)=.9599-.0401=.9198$; subtract left areas.'),
('\\colend\\hfill\n\\colstart\n\\head[rust]{H.',r'\key{Process moments (lecture):} $R_X(t,s)=\E[X(t)X(s)]$; $K_X(t,s)=R_X(t,s)-\E[X(t)]\E[X(s)]$; $\Var(X(t))=K_X(t,t)$. These measure dependence across times.'),
('\\par\\key{AI disclosure:}',r'\key{One-sided CI:} lower bound $L=\text{estimate}-c_\alpha\SE$ gives $[L,\infty)$; upper bound $U=\text{estimate}+c_\alpha\SE$ gives $(-\infty,U]$. Use $c_\alpha=z_\alpha$ or $t_{\alpha,\phi}$ for level $1-\alpha$.')]
for anchor,addition in adds:
    assert anchor in s,anchor
    s=s.replace(anchor,colored(addition)+'\n\n'+anchor,1)
p.write_text(s)
