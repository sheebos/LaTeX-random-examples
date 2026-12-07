from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text()
a=s.index('\\key{Bound p:}');b=s.index('\\colend',a); block=s[a:b];s=s[:a]+s[b:]
a=s.index('\\colend\\hfill\n\\colstart\n\\head{D continued');s=s[:a]+'\\head{J. t-table p-value bounds (see back J)}\n'+block+s[a:]
a=s.index('\\key{Short proof:}');b=s.index('Dividing by $n$',a);s=s[:a]+s[b:]
a=s.index('Other tables:');b=s.index('\\head{F.',a)
s=s[:a]+'Other conventions: read heading / shading. A left CDF increases from $.5$ at 0; upper-tail area decreases from $.5$; area $0$ to $z$ starts at 0 (add $.5$ for positive $z$).\n\n'+s[b:]
a=s.index('\\key{Translate to context:}');b=s.index('\\key{Calculate power',a)
s=s[:a]+'\\key{Context:} contaminant $H_1:\\mu>10$: Type I = act on compliant water; Type II = overlook excess. Diameter $H_1:\\mu\\ne25$: Type I = reject correct-mean batch; Type II = miss mean mismatch.\n\n'+s[b:]
p.write_text(s)
