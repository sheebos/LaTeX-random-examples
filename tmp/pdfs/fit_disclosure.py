from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text();a=s.index('$t$ is symmetric');b=s.index('\\key{One mean:}',a);s=s[:a]+r'''$t$ is symmetric with heavier tails than $z$; more df ($\phi$, degrees of freedom) approaches $z$. Use sample SD $s=\hat\sigma$.
\key{Recipe:} compute SE, $t=(\text{estimate}-\text{null})/\SE$, df; use G/J. CI = estimate $\pm t_{\alpha/2,\phi}\SE$.

'''+s[b:]
# Color the newly shortened formulas, using the same token rules.
import re
c={r'\phi':'sampleblue',r'\sigma':'plum',r'\alpha':'riskred',r'\SE':'plum','s':'plum'}
a=s.index('$t$ is symmetric');b=s.index('\\key{One mean:}',a)
tok=re.compile(r'\\[A-Za-z]+|(?<![A-Za-z\\])s(?![A-Za-z])')
x=re.sub(r'(?<!\\)\$[^$]*?(?<!\\)\$',lambda m:tok.sub(lambda t:r'{\mathcolor{'+c[t[0]]+'}{'+t[0]+'}}' if t[0] in c else t[0],m[0]),s[a:b]);s=s[:a]+x+s[b:];p.write_text(s)
