from pathlib import Path
import re
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text()
s=s.replace('I will review it before use.', 'I reviewed the material for use as a reference.')
s=s.replace(r'\setlength{\abovedisplayskip}{3pt}',r'\setlength{\abovedisplayskip}{1.5pt}').replace(r'\setlength{\belowdisplayskip}{3pt}',r'\setlength{\belowdisplayskip}{1.5pt}')
s=s.replace(r'\setlength{\abovedisplayshortskip}{2pt}',r'\setlength{\abovedisplayshortskip}{1pt}').replace(r'\setlength{\belowdisplayshortskip}{2pt}',r'\setlength{\belowdisplayshortskip}{1pt}')
s=s.replace(r'\fontsize{8.3}{9.35}\selectfont',r'\fontsize{8.3}{9.35}\selectfont'+'\n'+r'\setlength{\jot}{1pt}')
colors={r'\mu':'teal',r'\theta':'teal',r'\sigma':'plum',r'\alpha':'riskred',r'\beta':'riskred',r'\phi':'sampleblue',r'\SE':'plum','n':'sampleblue','N':'sampleblue','s':'plum','x':'observedgold','d':'observedgold'}
tok=re.compile(r'\\[A-Za-z]+|(?<![A-Za-z\\])[nNsxd](?![A-Za-z])')
def colored(t):
    return re.sub(r'(?<!\\)\$[^$]*?(?<!\\)\$',lambda m:tok.sub(lambda a:r'{\mathcolor{'+colors[a[0]]+'}{'+a[0]+'}}' if a[0] in colors else a[0],m[0]),t)
adds=[
('\\colend\\hfill\n\\colstart\n\\head[navy]{B continued',r'\key{Joint / marginal:} $p_X(x)=\sum_y p_{X,Y}(x,y)$; independent variables satisfy $p_{X,Y}=p_Xp_Y$ (likewise densities). Sum/integrate out unwanted variables.'),
('\\head[teal]{J. t-table p-value bounds',r'\key{Gaussian spread:} $\mathrm{IQR}\approx1.349\sigma_X$; useful only for roughly Gaussian data, not arbitrary distributions.'),
('\\head[rust]{F. Confidence',r'\key{Pivot:} $Z=(\hat\Theta-\theta)/\SE\sim N(0,1)$; its known distribution lets us invert probability bounds into a CI.'),
('\\par\\key{AI disclosure:}',r'\key{Large-sample t (slides):} CLT makes the standardized mean approximately normal; $s\to\sigma_X$ by consistency. Slutsky: replacing $\sigma_X$ by $s$ preserves that limiting normal distribution.'),
('\\colend\n\\end{document}',r'\key{ANOVA intuition:} under $H_0$, both mean squares estimate $\sigma^2$. Unequal true means raise $\E[MS_B]$; an individual realized $MS_B$ can still be small.')]
for a,t in adds:
    assert a in s,a
    s=s.replace(a,colored(t)+'\n\n'+a,1)
p.write_text(s)
p=Path('output/pdf/AI_diligence_statement.txt');t=p.read_text();t=t.replace('I intend to review the material\nbefore using this document as a reference. This states my planned review,\nnot a claim that review or independent verification is already complete.', 'I have reviewed the material for use as a reference. This confirms review,\nnot independent recalculation of every example or any unspecified revisions.');t=t.replace('- [PERSONAL REVIEW: sections and source pages actually read, date, and findings.]','- Personal review: I reviewed the material for use as a reference.\n  [OPTIONAL DETAILS: sections, date, and findings.]');p.write_text(t)
