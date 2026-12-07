from pathlib import Path
import pymupdf
out=Path('output/pdf')
p=out/'coverage_audit_and_student_review.txt';s=p.read_text()
s=s.replace('0.35 in','0.25 in')
s=s.replace('28      | Autocorrelation/autocovariance   | No                  | Lecture-only: R_X(t,s)=E[X(t)X(s)]; K_X=R_X-E[X(t)]E[X(s)]; variance K_X(t,t). Review separately if examined.', '28      | Autocorrelation/autocovariance   | Yes, Back G         | Compact R_X, K_X and time-specific variance formulas added with thinner margins; interpretation compressed.')
s=s.replace('Those three plot descriptions, Anscombe/Datasaurus examples, physical analogies, and IQR~1.349 sigma are omitted from sheet.', 'Compact descriptions of those three plots are now included in Front C. Anscombe/Datasaurus examples, physical analogies, and IQR~1.349 sigma remain omitted.')
s=s.replace('one-sided interval endpoints omitted. For review: lower bound estimate-c_alpha SE; upper bound estimate+c_alpha SE, matching question direction.', 'one-sided lower/upper confidence bounds are now included in Back J, with the corresponding critical-value convention.')
s=s.replace('particularly joint distributions, autocorrelation, and the chi-square/t', 'particularly joint distributions, fuller process-moment theory, and the chi-square/t')
s+='\nThinner-margin revision: geometry margins reduced from 0.35 to 0.25 inches, about 4.6% more usable area. Font size remains 8.3 pt. Added operator reminders (Front D), plot selection (Front C), a normal-table interval example (Front E), process moments (Back G), and one-sided confidence bounds (Back J). Both color and grayscale editions remain exactly two pages; all four pages were rendered and inspected.\n'
p.write_text(s)
texts=[]
for v in ['color','grayscale']:
    d=pymupdf.open(out/f'engr701_statistics_cheat_sheet_{v}.pdf');assert len(d)==2
    txt=''.join(p.get_text() for p in d);assert 'AI disclosure:' in txt;assert 'Process moments' in txt;assert 'One-sided CI:' in txt
    texts.append(''.join(txt.split()))
    if v=='grayscale':assert all(sp['color']==0 for p in d for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for sp in l['spans'])
assert texts[0]==texts[1]
(out/'verification_summary.txt').write_text('Color and grayscale editions: exactly two US Letter portrait pages each. Margins 0.25 inches; body font 8.3 pt unchanged. Matching text, AI disclosure and added reference material verified. All four pages rendered and visually inspected; no overfull LaTeX warnings. Grayscale text verified black. Print actual size / 100%, duplex, long-edge flip.\n')
print('Both editions verified; audit updated.')
