"""Generate original vector plots and check the test's arithmetic.

Uses Python's standard library and the already-installed PyMuPDF only.
Run from the repository root: python output/pdf/build_homework_style_figures.py
Then compile both corresponding .tex files with pdfLaTeX.
"""
from pathlib import Path
import json
import math
import re
import statistics as st

import pymupdf

OUT = Path('output/pdf')
FIG = OUT / 'stats_test_figures'
FIG.mkdir(exist_ok=True)
CHECK = Path('tmp/pdfs/homework_style_test_review')
CHECK.mkdir(exist_ok=True)


def label(page, x, y, text, size=10, align='center'):
    width = pymupdf.get_text_length(text, fontname='helv', fontsize=size)
    if align == 'center':
        x -= width / 2
    elif align == 'right':
        x -= width
    page.insert_text((x, y), text, fontsize=size, fontname='helv')


def boxplots():
    doc = pymupdf.open()
    p = doc.new_page(width=520, height=207)
    left, right, top, bottom = 60, 500, 12, 162
    x = lambda val: left + (right-left) * val / 45
    for val in range(0, 46, 5):
        p.draw_line((x(val), top), (x(val), bottom), color=(.86, .86, .86), width=.5)
        label(p, x(val), bottom+15, str(val), 9)
    p.draw_line((left, bottom), (right, bottom), width=.8)
    label(p, (left+right)/2, 200, 'Completed steps per task', 11)
    data = [
        ('A', [0]*12, (0, 0, 0)),
        ('B', [2,6,8,8,10,12,12,14,16,16,22,40], (8,12,16)),
        ('C', [6,8,10,10,12,14,14,16,18,18,22,26], (10,14,18)),
        ('D', [18,20,24,24,26,28,28,30,32,32,36,38], (24,28,32)),
    ]
    for row, (name, vals, qs) in enumerate(data):
        yy = 28 + row*36
        label(p, 42, yy+3, name, 11)
        q1, med, q3 = qs
        # Min/max whiskers are deliberately left unspecified in the question caption.
        p.draw_line((x(min(vals)),yy),(x(max(vals)),yy), width=1)
        for v in (min(vals), max(vals)):
            p.draw_line((x(v),yy-8),(x(v),yy+8),width=1)
        if q3 > q1:
            p.draw_rect(pymupdf.Rect(x(q1),yy-10,x(q3),yy+10),
                        color=(.15,.15,.15), fill=(.92,.92,.92),width=1)
        p.draw_line((x(med),yy-10),(x(med),yy+10),width=1.6)
        for i, val in enumerate(vals):
            jitter = [-6,-2,2,6][i % 4]
            p.draw_circle((x(val), yy+jitter), 1.8, color=(.1,.1,.1), fill=(.1,.1,.1))
    doc.save(FIG / 'controller_boxplots.pdf')
    doc.close()


def bars(key=False):
    doc = pymupdf.open()
    p = doc.new_page(width=470, height=228)
    left, right, top, bottom = 70, 450, 12, 185
    y = lambda value: bottom - (bottom-top)*value/140
    for val in range(0, 141, 20):
        p.draw_line((left,y(val)),(right,y(val)),color=(.87,.87,.87),width=.5)
        label(p, left-9, y(val)+3, str(val),9,'right')
    p.draw_line((left,top),(left,bottom),width=.8)
    p.draw_line((left,bottom),(right,bottom),width=.8)
    p.insert_text((17,152), 'Mean lifetime (h)', fontsize=10, rotate=90)
    for xx, name, mean, sd, fill in [(175,'Standard',80,12,.78),(345,'New',92,16,.56)]:
        p.draw_rect(pymupdf.Rect(xx-38,y(mean),xx+38,bottom),
                    color=(.15,.15,.15),fill=(fill,fill,fill),width=1)
        p.draw_line((xx,y(mean-sd)),(xx,y(mean+sd)),width=1.2)
        for endpoint in (mean-sd, mean+sd):
            p.draw_line((xx-12,y(endpoint)),(xx+12,y(endpoint)),width=1.2)
        label(p, xx, 203, name,11)
    label(p, (left+right)/2, 222, 'Coating',10)
    if key:
        p.draw_polyline([(175,y(119)),(175,y(124)),(345,y(124)),(345,y(119))],width=.9)
        label(p,260,y(124)-5,'p = 0.003',10)
    doc.save(FIG / ('coating_means_key.pdf' if key else 'coating_means.pdf'))
    doc.close()


def normal_cdf(z):
    return .5*math.erfc(-z/math.sqrt(2))


def t_two_tail(t, df):
    """Independent numerical quadrature; no compiled statistics libraries."""
    t = abs(t)
    panels = 8000
    step = t / panels
    c = math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi)
    density = lambda value: c*(1+value*value/df)**(-(df+1)/2)
    area = density(0)+density(t)
    area += 4*sum(density(i*step) for i in range(1,panels,2))
    area += 2*sum(density(i*step) for i in range(2,panels,2))
    return 1-2*area*step/3


def verify():
    # Check question allocations and subparts directly against editable exam source.
    source = (OUT/'engr701_homework_style_test.tex').read_text(encoding='utf-8')
    qs = list(re.finditer(r'\\question\{(\d+)\}\{[^}]+\}\{(\d+)\}',source))
    assert len(qs)==12 and sum(int(q[2]) for q in qs)==100
    assert sum(int(q[2]) for q in qs[:-1])==90
    for i,q in enumerate(qs):
        section = source[q.end():qs[i+1].start() if i+1<len(qs) else len(source)]
        pts = sum(map(int,re.findall(r'\\partq\{[a-z]\}\{(\d+)\}',section)))
        assert pts==int(q[2]), (q[1],pts)
    # Check every printed normal/t/F lookup value with numerical distribution calculations.
    for z,p in [(.67,.7486),(.68,.7517),(1.35,.9115),(1.36,.9131),(1.8,.9641),(2,.9772),(3,.9987)]:
        assert abs(normal_cdf(z)-p)<.000051
    for q,z in [(.1,1.282),(.05,1.645),(.025,1.960),(.01,2.326),(.005,2.576)]:
        assert abs(1-normal_cdf(z)-q)<.00011
    tables = {5:[1.476,2.015,2.571,3.365,4.032],
              15:[1.341,1.753,2.131,2.602,2.947],
              18:[1.330,1.734,2.101,2.552,2.878]}
    for df,vals in tables.items():
        for q,t in zip([.1,.05,.025,.01,.005],vals):
            assert abs(t_two_tail(t,df)/2-q)<.00008,(df,q,t)
    f_sf = lambda f: (7/(7+2*f))**3.5
    assert abs(f_sf(4.737)-.05)<.00002
    assert abs(f_sf(9.547)-.01)<.00001
    r={}
    r['Q4']={'SE':12/8,'CIs':[[208-z*1.5,208+z*1.5] for z in [1.645,1.96,2.576]],
             'n12':math.ceil((1.96*12)**2),'n8':math.ceil((1.96*8)**2)}
    assert (r['Q4']['n12'],r['Q4']['n8'])==(554,246)
    n=math.ceil((1.96*2.4/.05)**2)
    r['Q5']={'SE':2.4/30,'CI':[7.6-1.96*.08,7.6+1.96*.08],'runs':n,
             'minutes_total':3*n/900,'minutes_additional':3*n/900-3}
    assert n==8852
    r['Q6']={'z':-1.8,'p':normal_cdf(-1.8),'cutoff05':983.55,'beta05':1-normal_cdf(1.355),
             'power05':normal_cdf(1.355),'cutoff01':976.74,'beta01':1-normal_cdf(.674),'power01':normal_cdf(.674)}
    r['Q7']={'z':2,'p':2*(1-normal_cdf(2)),'CI':[50.8-1.96*.4,50.8+1.96*.4]}
    r['Q8']={'variance':16,'SE':4,'z':3,'p':2*(1-normal_cdf(3)),'CI':[12-1.96*4,12+1.96*4]}
    a,b=16/8,100/12
    se=math.sqrt(a+b)
    df=(a+b)**2/(a*a/7+b*b/11)
    sp2=(7*16+11*100)/18
    sep=math.sqrt(sp2*(1/8+1/12))
    r['Q9']={'SE_W':se,'df_W':df,'t_W':7/se,'p_W':t_two_tail(7/se,df),
             'p_W_df15':t_two_tail(7/se,15),'CI_df15':[7-2.131*se,7+2.131*se],
             'pooled_variance':sp2,'SE_P':sep,'t_P':7/sep,'p_P':t_two_tail(7/sep,18)}
    assert math.floor(df)==15 and r['Q9']['p_W']<.05<r['Q9']['p_P']
    diffs=[x-y for x,y in zip([11,14,10,17,15,18],[10,12,10,14,13,14])]
    se=st.stdev(diffs)/math.sqrt(6)
    r['Q10']={'differences':diffs,'mean':st.mean(diffs),'variance':st.variance(diffs),
              'SE':se,'t':st.mean(diffs)/se,'p':t_two_tail(st.mean(diffs)/se,5),
              'CI':[2-2.571*se,2+2.571*se]}
    assert .01<r['Q10']['p']<.02
    groups=[[8,10,12],[10,12,14,12],[14,16,18]]
    gm=st.mean(sum(groups,[]))
    ssw=sum(sum((value-st.mean(g))**2 for value in g) for g in groups)
    ssb=sum(len(g)*(st.mean(g)-gm)**2 for g in groups)
    f=(ssb/2)/(ssw/7)
    r['Q11']={'means':list(map(st.mean,groups)),'variances':list(map(st.variance,groups)),
              'grand_mean':gm,'SSW':ssw,'SSB':ssb,'MSW':ssw/7,'MSB':ssb/2,'F':f,'p':f_sf(f)}
    assert abs(f-8.225)<1e-10 and abs(ssw+ssb-80.4)<1e-10
    r['Q12']={'marginal_X':.1+.3,'marginal_Y':.1+.3,'conditional':.3/.4,'covariance':.3-.4*.4}
    (CHECK/'numerical_checks.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
    print(json.dumps(r,indent=2))


if __name__=='__main__':
    boxplots()
    bars()
    bars(key=True)
    verify()
    print('Generated three vector figures; checked all point totals, lookup values and numerical solutions.')
