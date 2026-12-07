from pathlib import Path
import re,shutil,pymupdf,json
out=Path('output/pdf');s=(out/'engr701_practice_exam_90min.tex').read_text()
qs=re.findall(r'\\question\{(\d+)\}\{[^}]+\}\{(\d+)\}\{(\d+)\}',s)
assert len(qs)==8 and sum(int(q[1]) for q in qs)==100 and sum(int(q[2]) for q in qs)==82
for i,(q,pts,time) in enumerate(qs):
 section=s[s.index('\\question{'+q+'}'):]
 if i<7:section=section[:section.index('\\question{'+qs[i+1][0]+'}')]
 assert sum(map(int,re.findall(r'\\partq\{[a-z]\}\{(\d+)\}',section)))==int(pts),q
for n,count in [('engr701_practice_exam_90min',10),('engr701_practice_exam_90min_solutions',4)]:
 d=pymupdf.open('tmp/pdfs/'+n+'.pdf');assert len(d)==count
 for p in d:
  assert p.rect==pymupdf.Rect(0,0,612,792)
  for b in p.get_text('blocks'):
   assert b[0]>40 and b[2]<575 and b[1]>10 and b[3]<785,b[:4]
 log=Path('tmp/pdfs/'+n+'.log').read_text(errors='replace');assert 'Overfull' not in log
 shutil.copyfile('tmp/pdfs/'+n+'.pdf',out/(n+'.pdf'))
exam=pymupdf.open(out/'engr701_practice_exam_90min.pdf')
assert 'Lookup values' in exam[-1].get_text()
for i in range(8):assert (str(i+1)+'.') in exam[i+1].get_text()
(out/'practice_exam_verification.txt').write_text('ENGR-701 90-minute practice exam, prepared December 4, 2026.\n8 questions; 100 total points; subpart totals checked; 82-minute working budget plus 8-minute check. Timing is a design estimate, not a student trial.\nExam: 10 US Letter pages (instructions, 8 question/writing pages, lookup page). Key: 4 US Letter pages. All 14 pages rendered and visually inspected; no overfull LaTeX boxes.\nNumerical answers and normal/t/F lookup values independently recalculated by AI. Lecture extensions include joint-pmf/conditional probability/covariance and the conceptual t-distribution/variance-SD distinction.\nSource documents: Statistics Homework--Solutions and Statistics slides (Oct. 15-29, 2026). Unofficial AI-generated practice resource.\nPrint the exam at actual size. Single-sided printing leaves extra reverse-side working space. Keep the key separate until the timed attempt is complete.\n')
print('Validated: 8 questions; 100 points; 82+8 minutes; exam 10 pages; key 4 pages.')
