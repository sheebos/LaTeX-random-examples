from pathlib import Path
import pymupdf
out=Path('output/pdf');texts=[]
for v in ['color','grayscale']:
    d=pymupdf.open(out/f'engr701_statistics_cheat_sheet_{v}.pdf');assert len(d)==2
    assert all(p.rect==pymupdf.Rect(0,0,612,792) for p in d)
    text=''.join(p.get_text() for p in d);assert 'AI disclosure:' in text;texts.append(''.join(text.split()))
    assert 'Overfull' not in Path(f'tmp/pdfs/engr701_statistics_cheat_sheet_{v}.log').read_text(errors='replace')
    colors={s['color'] for p in d for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']}
    assert v!='grayscale' or colors=={0},colors
assert texts[0]==texts[1]
(out/'verification_summary.txt').write_text('Color and grayscale PDFs: two US Letter portrait pages each. Identical text; concise AI disclosure on back, middle column. Both editions rendered and visually inspected; no overfull LaTeX boxes. Grayscale text verified black. Print 100%, duplex, long-edge flip.\n')
p=out/'coverage_audit_and_student_review.txt';s=p.read_text();s=s.replace('Print ONLY engr701_statistics_cheat_sheet.pdf','Print ONLY engr701_statistics_cheat_sheet_color.pdf OR engr701_statistics_cheat_sheet_grayscale.pdf');s+='\nUpdated editions: consistent mathematical symbol colors in the color PDF; all-black text and gray panels in grayscale. A concise AI-origin disclosure now appears on the back, middle column. The longer separate statement remains an optional detailed review record with unconfirmed student actions marked.\n';p.write_text(s)
print('Verified both editions: 2 pages each, matching text, disclosure present, no overflow.')
