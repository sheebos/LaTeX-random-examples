from pathlib import Path
import pymupdf,shutil
for v in ['color','grayscale']:
    name=f'engr701_statistics_cheat_sheet_{v}'
    shutil.copyfile(f'tmp/pdfs/{name}.pdf',f'output/pdf/{name}.pdf')
    d=pymupdf.open(f'output/pdf/{name}.pdf'); assert len(d)==2
    for i,p in enumerate(d):
        assert p.rect==pymupdf.Rect(0,0,612,792)
        spans=[s for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']]
        bottom=max(s['bbox'][3] for s in spans);print(v,i+1,'bottom',bottom,'margin',(792-bottom)/72)
        assert bottom<776
        p.get_pixmap(matrix=pymupdf.Matrix(1.5,1.5)).save(f'tmp/pdfs/{v}-thin-{i}.png')
    assert 'Overfull' not in Path(f'tmp/pdfs/{name}.log').read_text(errors='replace')
