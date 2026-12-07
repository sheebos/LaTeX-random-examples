from pathlib import Path
import re
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text()
colors={r'\mu':'teal',r'\theta':'teal',r'\sigma':'plum',r'\alpha':'riskred',r'\beta':'riskred',r'\phi':'sampleblue',r'\SE':'plum','n':'sampleblue','N':'sampleblue','s':'plum','x':'observedgold','d':'observedgold'}
tok=re.compile(r'\\[A-Za-z]+|(?<![A-Za-z\\])[nNsxd](?![A-Za-z])')
def colored(t):
    return re.sub(r'(?<!\\)\$[^$]*?(?<!\\)\$',lambda m:tok.sub(lambda a:r'{\mathcolor{'+colors[a[0]]+'}{'+a[0]+'}}' if a[0] in colors else a[0],m[0]),t)
adds=[
('\\colend\\hfill\n\\colstart\n\\head[navy]{B continued',r'\key{CLT for sums:} $S_n=\sum_jX_j$ has mean $n\mu$, variance $n\sigma_X^2$; $(S_n-n\mu)/(\sigma_X\sqrt n)\approx N(0,1)$ for large $n$ under the same i.i.d./finite-variance conditions.'),
('\\head[teal]{J. t-table p-value bounds',r'\key{Quantile example:} HW13 sorted differences $.9,.9,1.3,1.5,1.7,1.8$: $Q_1$ uses $h=2.25$, so $.9+.25(1.3-.9)=1.00$.'),
('\\colend\n\\newpage',r'\key{Slide Monte Carlo example:} independent $U_1,U_2$ uniform on $[0,1]$; count $m$ points with $U_1^2+U_2^2\le1$ among $n$ runs. Set $\hat p=m/n$, $\hat\pi=4\hat p$, $\SE\approx4\sqrt{\hat p(1-\hat p)/n}$. With $780/1000$: $\hat\pi=3.120$, SE $.0524$, 95\% CI $[3.017,3.223]$. This is simulation uncertainty, not physical measurement error.'),
('\\colend\\hfill\n\\colstart\n\\head[rust]{H.',r'\key{Joint expectation:} $\E[g(X,Y)]=\sum_x\sum_y g(x,y)p_{X,Y}(x,y)$; continuous case: $\iint g(x,y)f_{X,Y}(x,y)\,dx\,dy$. Use $g=xy$ for $\E[XY]$.'),
('\\colend\n\\end{document}',r'\key{Calculator shortcuts (standard):} let $T_i=\sum_jY_{ij}$ and $T=\sum_iT_i$. Then $SS_W=\sum_{i,j}Y_{ij}^2-\sum_i T_i^2/n_i$; $SS_B=\sum_i T_i^2/n_i-T^2/N$. Keep full precision; subtraction can amplify rounding errors.')]
for a,t in adds:
    assert a in s,a
    s=s.replace(a,colored(t)+'\n\n'+a,1)
p.write_text(s)
