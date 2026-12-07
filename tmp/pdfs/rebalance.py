from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex')
s=p.read_text()
s=s.replace('2.4pt','1.8pt')
s=s.replace('One mean; known $\\sigma_X$','1 mean; known SD').replace('One mean; unknown $\\sigma_X$','1 mean; sample SD').replace('Two independent groups; known $\\sigma_1,\\sigma_2$','2 groups; known SDs').replace('Two independent groups; sample SDs only','2 groups; sample SDs').replace('Same, equal population variances justified','2 groups; equal variances justified').replace('Before/after, matched halves, same units','Matched / same units').replace('Three or more independent groups; one factor','3+ groups; one factor').replace('Required precision / runs / time','Precision / run count').replace('False alarm / missed effect','Errors / power').replace('Random process / correlation / proof','Processes / proofs')
a=s.index('$X(\\omega)$ assigns')
b=s.index('\\head{E.',a)
process=s[a:b]
s=s[:a]+s[b:]
a=s.index('\\colend\\hfill')
s=s[:a]+'\\head{D. Random processes [HW 2]}\n'+process+s[a:]
s=s.replace('\\head{D. Probability and processes [HW 2]}','\\head{D continued. Probability foundations}')
# Move t-table guidance to second back column; keep F guidance with ANOVA.
a=s.index('\\head{J.')
b=s.index('\\head{K.',a)
ttable=s[a:b].replace('t / F tables: read headings first','t tables: read headings first')
s=s[:a]+s[b:]
a=s.index('\\colend\\hfill\n\\colstart\n\\head{I continued')
s=s[:a]+ttable+s[a:]
a=s.index('\\key{Multiple tests:}')
b=s.index('\\colend',a)
multiple=s[a:b]
s=s[:a]+s[b:]
a=s.index('\\colend\\hfill\n\\colstart\n\\head{H.')
s=s[:a]+multiple+s[a:]
s=s.replace('\\bar x=\\frac{\\sum_{j=1}^n x_j}{n},\\qquad\ns^2=\\frac{\\sum_j(x_j-\\bar x)^2}{n-1},\\quad s=\\sqrt{s^2}.','\\bar x=\\frac{\\sum_{j=1}^n x_j}{n},\\quad\ns^2=\\frac{\\sum_j(x_j-\\bar x)^2}{n-1}.')
s=s.replace('\\[\\sigma_X^2+\\mu^2+(\\sigma_X^2/n+\\mu^2)\n-2(\\sigma_X^2/n+\\mu^2)=\\sigma_X^2(1-1/n).\\]','\\[\\begin{aligned}\n&\\sigma_X^2+\\mu^2+(\\sigma_X^2/n+\\mu^2)\\\\\n&\\quad-2(\\sigma_X^2/n+\\mu^2)=\\sigma_X^2(1-1/n).\n\\end{aligned}\\]')
p.write_text(s)
