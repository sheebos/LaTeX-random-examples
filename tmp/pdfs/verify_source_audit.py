from pathlib import Path
import pymupdf,shutil
out=Path('output/pdf');shutil.copyfile('tmp/pdfs/slide_material_not_on_cheat_sheet.pdf',out/'slide_material_not_on_cheat_sheet.pdf')
texts=[]
for v in ['color','grayscale']:
 p=out/f'engr701_statistics_cheat_sheet_{v}.pdf';d=pymupdf.open(p);assert len(d)==2
 txt=''.join(pg.get_text() for pg in d);assert 'Oct.' in txt and 'Statistics Homework' in txt;texts.append(''.join(txt.split()))
assert texts[0]==texts[1]
a=pymupdf.open(out/'slide_material_not_on_cheat_sheet.pdf');assert len(a)==3
for p in a:
 for b in p.get_text('blocks'):
  assert b[0]>40 and b[2]<575 and b[1]>40 and b[3]<780,b[:4]
assert 'Overfull' not in Path('tmp/pdfs/slide_material_not_on_cheat_sheet.log').read_text(errors='replace')
p=out/'coverage_audit_and_student_review.txt';s=p.read_text();s=s.replace('A26-29  | Transparency, responsibility, thorough personal review | Separate statement | Not placed on notes sheet;', 'A26-29  | Transparency, responsibility, thorough personal review | On-sheet disclosure and separate statement | Concise AI-origin disclosure on back;');s=s.replace('full t-density derivation, Slutsky proof, and chi-square table inference omitted (not homework tasks).', 'Slutsky proof and full construction detail condensed; the deck does not teach a t-density derivation or chi-square variance inference.');s+='\nCurrent slide-gap audit: slide_material_not_on_cheat_sheet.tex and its three-page PDF compare the current sheet against all statistics-slide topics and separately describe AI-Fluency material outside the statistics reference. The on-sheet disclosure now explicitly names Statistics slides (Oct. 15-29, 2026) and Statistics Homework--Solutions.\n';p.write_text(s)
p=out/'verification_summary.txt';s=p.read_text();s+='\nNamed-source disclosure verified in both two-page editions. Separate slide-gap audit compiled to three pages; every audit page visually inspected; no overfull boxes. Audit enumerates seven missing-concept groups, nine condensed-detail groups, omitted example/figure groups, and separate AI-Fluency scope.\n';p.write_text(s)
print('Verified: reference PDFs 2 pages each; separate audit 3 pages; matching reference text and named sources.')
