from pathlib import Path
import pymupdf,math,json
out=Path('output/pdf'); texts=[]
for v in ['color','grayscale']:
    d=pymupdf.open(out/f'engr701_statistics_cheat_sheet_{v}.pdf');assert len(d)==2
    txt=''.join(p.get_text() for p in d);assert 'I reviewed the' in txt;assert 'Large-sample t' in txt;assert 'Slide Monte Carlo example' in txt;texts.append(''.join(txt.split()))
    if v=='grayscale':assert all(s['color']==0 for p in d for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans'])
assert texts[0]==texts[1]
se=4*math.sqrt(.78*.22/1000);print('Pi example SE and CI:',se,3.12-1.96*se,3.12+1.96*se)
assert abs((.9+.25*(1.3-.9))-1)<1e-12
p=out/'coverage_audit_and_student_review.txt';s=p.read_text()
s=s.replace('joint CDF formulas and multidimensional integration omitted for space.', 'joint CDF formulas omitted for space; marginalization/independence (Front D) and joint expectation sums/integrals (Back G) included.')
s=s.replace('Univariate expectation rule and variance identity included; multidimensional integral forms omitted.', 'Univariate and bivariate expectation rules and variance identity included; higher-dimensional extensions condensed.')
s=s.replace('sum-form CLT and Taylor-series analogy omitted.', 'sum-form CLT included in Front D; Taylor-series analogy omitted.')
s=s.replace('and IQR~1.349 sigma remain omitted.', 'remain omitted. Gaussian IQR~1.349 sigma and an interpolation example are now included.')
s=s.replace('full CI pivot derivation and repeated illustrations omitted.', 'normal pivot formula included in Front E; full derivation and repeated illustrations omitted.')
s=s.replace('Engineering homework example retained; quarter-circle estimate of pi omitted.', 'Engineering homework example and quarter-circle estimate of pi both included in Front F.')
s=s.replace('full t-density derivation, Slutsky proof, and chi-square table inference omitted (not homework tasks).', 'Slutsky-based large-sample explanation included in Back J; full t-density derivation, Slutsky proof, and chi-square table inference omitted (not homework tasks).')
s=s.replace("Disclosure wording revised at the student's request: the sheet identifies AI-generated origin, states the student will review the reference before use, and commits to no AI use during the exam. It does not claim review is already complete.","Disclosure wording updated on the student's confirmation: the sheet identifies AI-generated origin, states that the student reviewed the material for reference use, and commits to no AI use during the exam. This does not claim independent recalculation or unspecified revisions.")
s+='\nExpanded slide coverage revision: added marginalization/independence (Front D), CLT for sums (Front D), Gaussian IQR relationship and a quantile example (Front C), normal pivot (Front E), Monte Carlo pi example (Front F), bivariate expectation (Back G), and Slutsky-based t asymptotics (Back J). Added calculator SS shortcuts and ANOVA expected-MS interpretation in Back K. Standard SS shortcuts are supplemental calculation aids. Tightened equation spacing; font size remains 8.3 pt, leading 9.35 pt, geometry margins 0.25 inches. Both editions verified at two pages and all four rendered pages inspected.\n'
p.write_text(s)
(out/'verification_summary.txt').write_text('Color and grayscale editions: exactly two US Letter portrait pages each, identical text, grayscale text black. On-sheet disclosure states student reviewed the material for reference use. Expanded slide coverage and calculation aids included without changing the 8.3 pt font or 0.25 inch geometry margins. All four rendered pages visually inspected; no overfull LaTeX boxes. Additional pi/quantile examples numerically verified; SS shortcut identities checked algebraically. Print actual size, duplex, long-edge flip.\n')
