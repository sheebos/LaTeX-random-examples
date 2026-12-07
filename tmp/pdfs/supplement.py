from pathlib import Path
p=Path('output/pdf/engr701_statistics_cheat_sheet.tex');s=p.read_text()
s=s.replace('\\colend\\hfill\n\\colstart\n\\head{B continued', '\\key{LLN vs. CLT:} weak LLN: $P(|M_n-\\mu|<\\epsilon)\\to1$ for every $\\epsilon>0$; strong LLN: $P(\\lim M_n=\\mu)=1$. CLT: $(M_n-\\mu)/(\\sigma_X/\\sqrt n)\\Rightarrow N(0,1)$. LLN gives closeness; CLT gives error shape.\n\\colend\\hfill\n\\colstart\n\\head{B continued')
s=s.replace('\\colend\\hfill\n\\colstart\n\\head{H.', '\\key{Probability / expectation (lecture):} discrete pmf $p_X(x)=P(X=x)$ sums to 1; density $f_X(x)$ integrates to 1. Compute $\\E[g(X)]=\\sum_x g(x)p_X(x)$ (discrete) or $\\int g(x)f_X(x)\\,dx$ (continuous). Take $g(x)=x$ for mean, $x^2$ for second moment.\n\\colend\\hfill\n\\colstart\n\\head{H.')
s=s.replace('\\colend\n\\end{document}', '\\key{Lecture:} for Gaussian samples, $(n-1)s^2/\\sigma_X^2\\sim\\chi^2_{n-1}$ (sum of squared independent standard normals); $M_n$ and $s^2$ independent. This explains $t$, not an extra homework test.\n\\colend\n\\end{document}')
s=s.replace('Confidence $90,95,99\\%\\to z_{\\alpha/2}=1.645,1.960,2.576$.','Critical values: 90\\% $\\to1.645$; 95\\% $\\to1.960$; 99\\% $\\to2.576$.')
p.write_text(s)
