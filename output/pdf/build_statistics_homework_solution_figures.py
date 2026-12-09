"""Actual ENGR-701 homework calculations and vector figures.

Run from the repository root. Uses the standard library and existing PyMuPDF.
No new packages or external data are downloaded.
"""
from pathlib import Path
import math
import statistics as st
import json
import pymupdf

OUT=Path('output/pdf/statistics_homework_solution_figures')
OUT.mkdir(exist_ok=True)
BLUE=(.10,.30,.52)
TEAL=(.00,.40,.36)
PURPLE=(.43,.24,.60)
ORANGE=(.77,.31,.05)
GRAY=(.52,.52,.52)
PALE_BLUE=(.80,.88,.95)
PALE_PURPLE=(.88,.81,.94)
PALE_ORANGE=(.98,.83,.68)

def label(p,x,y,s,size=11,align='center',color=(0,0,0)):
    w=pymupdf.get_text_length(s,fontsize=size,fontname='helv')
    if align=='center':x-=w/2
    if align=='right':x-=w
    p.insert_text((x,y),s,fontsize=size,color=color,fontname='helv')

def line(p,a,b,color=(0,0,0),width=1,dashed=False):
    p.draw_line(a,b,color=color,width=width,dashes='[3 2] 0' if dashed else None)

def dot(p,x,y,color=BLUE,r=3):
    p.draw_circle((x,y),r,fill=color,color=color)

def save(name,height,draw):
    d=pymupdf.open();p=d.new_page(width=560,height=height);draw(p)
    d.save(OUT/(name+'.pdf'));d.close()

def curve(p,x,y,pdf,lo,hi,color=BLUE,fill=None):
    pts=[(x(lo+(hi-lo)*i/240),y(pdf(lo+(hi-lo)*i/240))) for i in range(241)]
    if fill is not None:
        p.draw_polyline([(x(lo),y(0))]+pts+[(x(hi),y(0))],color=None,fill=fill,closePath=True)
    else:p.draw_polyline(pts,color=color,width=1.6)

Phi=lambda z:.5*math.erfc(-z/math.sqrt(2))
normal=lambda z:math.exp(-z*z/2)/math.sqrt(2*math.pi)

def beta_cf(a,b,x):
    c=1.;d=1-(a+b)*x/(a+1);d=1/d;h=d
    for m in range(1,600):
        v=m*(b-m)*x/((a-1+2*m)*(a+2*m));d=1+v*d;c=1+v/c
        d=1/(d or 1e-300);c=c or 1e-300;h*=d*c
        v=-(a+m)*(a+b+m)*x/((a+2*m)*(a+1+2*m));d=1+v*d;c=1+v/c
        d=1/(d or 1e-300);c=c or 1e-300;delta=d*c;h*=delta
        if abs(delta-1)<1e-14:return h
    raise ArithmeticError('Incomplete beta did not converge')

def ibeta(a,b,x):
    if x<=0:return 0.
    if x>=1:return 1.
    v=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log1p(-x))
    return v*beta_cf(a,b,x)/a if x<(a+1)/(a+b+2) else 1-v*beta_cf(b,a,1-x)/b

def t_two_tail(t,df):return ibeta(df/2,.5,df/(df+t*t))
def f_upper(f,d1,d2):return ibeta(d2/2,d1/2,d2/(d2+d1*f))
def critical(sf,q):
    lo,hi=0.,100.
    for _ in range(90):
        mid=(lo+hi)/2
        if sf(mid)>q:lo=mid
        else:hi=mid
    return (lo+hi)/2

def t_quad(t,df):
    """Independent Simpson quadrature check for t probabilities."""
    panels=16000;step=abs(t)/panels
    c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi)
    f=lambda u:c*(1+u*u/df)**(-(df+1)/2)
    area=f(0)+f(abs(t))+4*sum(f(i*step) for i in range(1,panels,2))+2*sum(f(i*step) for i in range(2,panels,2))
    return 1-2*area*step/3

def calculate():
    r={}
    r['Q5']={'SE':2.5,'intervals':{str(c):[352-z*2.5,352+z*2.5] for c,z in [(90,1.645),(95,1.96),(99,2.576)]},
             'n15':math.ceil((1.96*15/1.5)**2),'n10':math.ceil((1.96*10/1.5)**2)}
    r['Q6']={'SE':.1,'CI':[12.204,12.596],'runs':38416,'minutes':6*38416/2500}
    r['Q8']={'SE':10,'z':-1.8,'p':Phi(-1.8)}
    r['Q9']={'SE':.5,'z':2.2,'p':2*(1-Phi(2.2))}
    se=math.sqrt((22**2+25**2)/17);z=18/se
    r['Q10']={'SE':se,'variance':se*se,'z':z,'p':2*(1-Phi(z)),'CI':[18-1.96*se,18+1.96*se]}
    se=4/math.sqrt(30)
    r['Q11']={str(a):{'SE':se,'cutoff':78+z*se,'beta':Phi(z-2/se),'power':1-Phi(z-2/se)} for a,z in [(.05,1.645),(.01,2.326)]}
    se50=4/math.sqrt(50)
    r['Q11']['n50']={'SE':se50,'cutoff':78+1.645*se50,'beta':Phi(1.645-2/se50),'power':1-Phi(1.645-2/se50)}
    a,b=6.1**2/10,12.3**2/15;se=math.sqrt(a+b);df=(a+b)**2/(a*a/9+b*b/14)
    t=6.6/se;cv=critical(lambda u:t_two_tail(u,df)/2,.025)
    cv21=critical(lambda u:t_two_tail(u,21)/2,.025)
    sp2=(9*6.1**2+14*12.3**2)/23;sep=math.sqrt(sp2*(1/10+1/15))
    cvp=critical(lambda u:t_two_tail(u,23)/2,.025)
    r['Q12']={'a':a,'b':b,'Welch':{'SE':se,'t':t,'df':df,'critical':cv,'p':t_two_tail(t,df),
              'CI':[6.6-cv*se,6.6+cv*se],'CI_df21':[6.6-cv21*se,6.6+cv21*se]},
              'pooled':{'variance':sp2,'SD':math.sqrt(sp2),'SE':sep,'t':6.6/sep,'df':23,'critical':cvp,
                        'p':t_two_tail(6.6/sep,23),'CI':[6.6-cvp*sep,6.6+cvp*sep]}}
    aa=[12.1,15.4,9.8,18.2,13.5,16.0];bb=[10.6,14.1,8.9,16.5,12.6,14.2]
    ds=[a-b for a,b in zip(aa,bb)];mean=st.mean(ds);var=st.variance(ds);se=math.sqrt(var/6);t=mean/se
    cv=critical(lambda u:t_two_tail(u,5)/2,.025)
    r['Q13']={'differences':ds,'mean':mean,'SS':sum((v-mean)**2 for v in ds),'variance':var,'SD':math.sqrt(var),
              'SE':se,'t':t,'critical':cv,'p':t_two_tail(t,5),'CI':[mean-cv*se,mean+cv*se]}
    gs=[[241,229,252,236,247],[259,248,262,255,251,260],[238,244,233,240]]
    gm=st.mean(sum(gs,[]));means=list(map(st.mean,gs));vars_=list(map(st.variance,gs))
    within=[sum((u-st.mean(g))**2 for u in g) for g in gs]
    between=[len(g)*(st.mean(g)-gm)**2 for g in gs]
    ssw=sum(within);ssb=sum(between);f=(ssb/2)/(ssw/12)
    r['Q14']={'means':means,'variances':vars_,'within':within,'between':between,'grand':gm,'SSW':ssw,'SSB':ssb,
              'SST':sum((v-gm)**2 for v in sum(gs,[])),'MSW':ssw/12,'MSB':ssb/2,'F':f,
              'critical':critical(lambda u:f_upper(u,2,12),.05),'p':f_upper(f,2,12)}
    # Independent numeric checks, direct raw-data recomputation, and final decisions.
    for item in [r['Q12']['Welch'],r['Q12']['pooled'],dict(r['Q13'],df=5)]:
        assert abs(item['p']-t_quad(item['t'],item['df']))<1e-10
    assert abs(r['Q14']['p']-(12/(12+2*f))**6)<1e-12
    assert abs(ssw+ssb-r['Q14']['SST'])<1e-8
    assert r['Q5']['n15']==385 and r['Q5']['n10']==171
    assert r['Q8']['p']>.01 and r['Q8']['p']<.05
    assert r['Q12']['Welch']['p']>.05 and r['Q12']['pooled']['p']>.05
    assert r['Q13']['p']<.001 and r['Q14']['p']<.01
    Path('tmp/pdfs/statistics_homework_solution_checks.json').write_text(json.dumps(r,indent=2))
    return r

def correlation(p):
    x=lambda u:65+u*44;y=lambda v:131-v*9
    line(p,(65,131),(520,131));line(p,(65,131),(65,20))
    line(p,(x(0),y(10)),(x(5),y(0)),PURPLE,2)
    for u in range(6):dot(p,x(u),y(10-2*u),PURPLE)
    label(p,355,52,'Illustration: Y = 10 - 2X',13,color=PURPLE)
    label(p,355,76,'Every point is on a decreasing line',12)
    label(p,285,155,'X',12);label(p,43,21,'Y',12)

def processes(p):
    x=lambda t:65+t*68;y=lambda u:115-u*20
    line(p,(65,154),(522,154));line(p,(65,154),(65,20))
    fs=[lambda t:2+.8*math.sin(t),lambda t:1.5+.5*math.cos(1.3*t),lambda t:3+.4*math.sin(.8*t+1)]
    for f,col in zip(fs,[BLUE,TEAL,PURPLE]):
        pts=[(x(t/20),y(f(t/20))) for t in range(131)]
        p.draw_polyline(pts,color=col,width=1.6)
    line(p,(x(2),25),(x(2),154),GRAY,1,True)
    dot(p,x(2),y(fs[0](2)),ORANGE,4)
    label(p,x(2),174,'fixed t',11)
    label(p,370,36,'Each curve: one possible run',12)
    label(p,400,175,'time t',12)
    label(p,30,15,'X(t)',12)

def cis(p):
    x=lambda v:115+(v-344)*24
    for yy,cl,z,col in [(36,90,1.645,BLUE),(80,95,1.96,TEAL),(124,99,2.576,PURPLE)]:
        half=z*2.5
        line(p,(x(352-half),yy),(x(352+half),yy),col,2)
        for v in [352-half,352+half]:line(p,(x(v),yy-6),(x(v),yy+6),col)
        dot(p,x(352),yy,col)
        label(p,90,yy+4,str(cl)+'% CI',12,'right',col)
    line(p,(x(344),150),(x(360),150))
    for v in [344,348,352,356,360]:
        line(p,(x(v),150),(x(v),155));label(p,x(v),171,str(v),11)
    label(p,310,193,'Mean strength (MPa); same data, different confidence',12)

def precision(p):
    x=lambda n:65+n/40000*450;y=lambda e:157-e/.22*127
    line(p,(65,157),(515,157));line(p,(65,157),(65,22))
    pts=[(x(n),y(1.96*5/math.sqrt(n))) for n in range(2200,40001,100)]
    p.draw_polyline(pts,color=TEAL,width=2)
    for n in [0,10000,20000,30000,40000]:
        label(p,x(n),176,str(n//1000)+'k',11)
    for e in [.05,.1,.15,.2]:label(p,55,y(e)+4,f'{e:.2f}',10,'right')
    line(p,(65,y(.05)),(515,y(.05)),ORANGE,1,True)
    dot(p,x(2500),y(.196),BLUE,4);dot(p,x(38416),y(.05),ORANGE,4)
    label(p,230,38,'2500 runs: margin = 0.196 mm',12,color=BLUE)
    label(p,335,106,'38,416 runs: margin = 0.05 mm',12,color=ORANGE)
    label(p,290,198,'Total independent runs (k = 1000)',12)
    label(p,290,15,'95% margin of error (mm); pilot output SD = 5 mm',12)

def zgraph(p,two=False):
    x=lambda z:280+z*59;y=lambda v:130-v*226
    if two:
        for lo,hi in [(-4,-2.2),(2.2,4)]:curve(p,x,y,normal,lo,hi,fill=PALE_PURPLE)
        for z in [-1.96,1.96]:line(p,(x(z),y(normal(z))),(x(z),130),GRAY,1,True)
        for z in [-2.2,2.2]:line(p,(x(z),130),(x(z),136),PURPLE)
        label(p,x(-2.2),154,'-2.20',11);label(p,x(2.2),154,'+2.20',11)
        label(p,280,183,'Shaded tails start at observed magnitude: p = 0.0278',12,color=PURPLE)
        label(p,280,202,'Dashed cutoffs: +/-1.96 for the planned two-sided .05 test',11)
    else:
        curve(p,x,y,normal,-4,-2.326,fill=PALE_ORANGE)
        line(p,(x(-2.326),130),(x(-2.326),136),ORANGE)
        line(p,(x(-1.8),y(normal(-1.8))),(x(-1.8),130),TEAL,1.5)
        label(p,x(-2.326)-10,154,'-2.326',11)
        label(p,x(-1.8)+14,172,'observed -1.80',11,color=TEAL)
        label(p,330,184,'Shaded rejection area = .01',12,color=ORANGE)
        label(p,330,203,'Observed value lies outside this rejection region',11)
    curve(p,x,y,normal,-4,4)
    line(p,(35,130),(525,130));label(p,280,153,'0',11)
    label(p,280,20,'Standard normal null distribution; horizontal axis = z',12)

def coatings(p):
    y=lambda v:196-v/190*157
    for val in range(0,181,30):
        line(p,(75,y(val)),(525,y(val)),(.87,.87,.87),.5)
        label(p,65,y(val)+4,str(val),10,'right')
    line(p,(75,25),(75,196));line(p,(75,196),(525,196))
    for xx,m,sd,lab,col,fill in [(205,120,22,'Standard',BLUE,PALE_BLUE),(400,138,25,'New',TEAL,(.78,.91,.87))]:
        p.draw_rect(pymupdf.Rect(xx-48,y(m),xx+48,196),color=col,fill=fill)
        line(p,(xx,y(m-sd)),(xx,y(m+sd)),col,1.6)
        for v in [m-sd,m+sd]:line(p,(xx-14,y(v)),(xx+14,y(v)),col,1.5)
        label(p,xx,214,lab,12)
    p.draw_polyline([(205,y(172)),(205,y(178)),(400,y(178)),(400,y(172))],color=PURPLE,width=1)
    label(p,302,y(178)-6,'p = 0.03',13,color=PURPLE)
    p.insert_text((22,164),'Time to failure (h)',rotate=90,fontsize=12)
    label(p,300,235,'Coating; n = 17 per group; whiskers = +/-1 known SD',12)

def power(p):
    se=4/math.sqrt(30);x=lambda v:45+(v-75.5)*64
    for base,crit,alpha,beta in [(132,79.2013381428,.05,.13706),(284,79.698670225,.01,.33995)]:
        y=lambda d:base-d*150
        f0=lambda v:normal((v-78)/se)/se
        f1=lambda v:normal((v-80)/se)/se
        curve(p,x,y,f0,crit,83,fill=PALE_ORANGE)
        curve(p,x,y,f1,75.5,crit,fill=PALE_PURPLE)
        curve(p,x,y,f0,75.5,83,BLUE);curve(p,x,y,f1,75.5,83,PURPLE)
        line(p,(45,base),(525,base))
        line(p,(x(crit),base-89),(x(crit),base),ORANGE,1,True)
        label(p,x(78),base+18,'null mean 78',11,color=BLUE)
        label(p,x(80),base+18,'true mean 80',11,color=PURPLE)
        label(p,290,base-99,f'alpha = {alpha:.2f}: cutoff = {crit:.2f}',13)
        label(p,480,base-33,'alpha',11,color=ORANGE)
        label(p,x(crit)-30,base-27,'beta',11,color=PURPLE)
        label(p,470,base-72,f'power = {1-beta:.3f}',11,color=PURPLE)
    label(p,285,330,'Sampling distributions of the sample mean yield (%)',12)

def interval_compare(p,r):
    x=lambda d:100+(d+3)*22
    line(p,(x(0),20),(x(0),126),GRAY,1,True)
    for yy,lab,item,col in [(43,'Welch',r['Q12']['Welch'],TEAL),(91,'Pooled',r['Q12']['pooled'],PURPLE)]:
        lo,hi=item['CI'];line(p,(x(lo),yy),(x(hi),yy),col,2)
        for v in [lo,hi]:line(p,(x(v),yy-7),(x(v),yy+7),col)
        dot(p,x(6.6),yy,col)
        label(p,85,yy+4,lab,12,'right',col)
    line(p,(100,132),(525,132))
    for v in [0,5,10,15]:label(p,x(v),151,str(v),11)
    label(p,295,177,'Supplier 1 minus supplier 2 mean strength (MPa)',12)
    label(p,295,198,'Both 95% confidence intervals include zero',12)

def paired(p):
    aa=[12.1,15.4,9.8,18.2,13.5,16.0];bb=[10.6,14.1,8.9,16.5,12.6,14.2]
    y=lambda v:185-(v-8)*13
    line(p,(75,24),(75,185));line(p,(75,185),(520,185))
    for v in [8,10,12,14,16,18,20]:label(p,65,y(v)+4,str(v),10,'right')
    for i,(a,b) in enumerate(zip(aa,bb)):
        col=[BLUE,TEAL,PURPLE,ORANGE,(.46,.42,.12),(.25,.45,.60)][i]
        line(p,(195,y(a)),(400,y(b)),col,1.4);dot(p,195,y(a),col);dot(p,400,y(b),col)
    label(p,195,208,'Left: coating A',12);label(p,400,208,'Right: coating B',12)
    p.insert_text((25,166),'Corrosion depth (micrometers)',fontsize=11,rotate=90)
    label(p,300,232,'Each connecting line is one bar; lower depth is better',12)

def raw_anova(p):
    gs=[[241,229,252,236,247],[259,248,262,255,251,260],[238,244,233,240]]
    y=lambda v:181-(v-220)*3
    line(p,(70,23),(70,181));line(p,(70,181),(525,181))
    for v in [220,230,240,250,260,270]:label(p,60,y(v)+4,str(v),10,'right')
    gm=st.mean(sum(gs,[]));line(p,(70,y(gm)),(525,y(gm)),GRAY,1,True)
    for xx,g,lab,col in zip([165,300,435],gs,['A','B','C'],[BLUE,TEAL,PURPLE]):
        for j,v in enumerate(g):dot(p,xx+(j-(len(g)-1)/2)*8,y(v),col,3.4)
        line(p,(xx-28,y(st.mean(g))),(xx+28,y(st.mean(g))),col,2)
        label(p,xx,203,lab,12)
    p.insert_text((22,150),'Vickers hardness (HV)',fontsize=12,rotate=90)
    label(p,299,225,'Dots = actual observations; solid lines = group means',12)
    label(p,299,244,'Dashed line = weighted grand mean, 246.33 HV',12)

def source_crops():
    s=pymupdf.open('Stats_Cheat_sheet/Solutions_Statistics_Homework.pdf')
    for page,name in [(2,'q4_original_tokens'),(3,'q4_original_throughput')]:
        src=s[page];xref=src.get_images()[0][0];rect=src.get_image_rects(xref)[0]
        d=pymupdf.open();p=d.new_page(width=rect.width,height=rect.height)
        p.show_pdf_page(p.rect,s,page,clip=rect);d.save(OUT/(name+'.pdf'));d.close()

if __name__=='__main__':
    r=calculate();source_crops()
    for name,height,draw in [('q1_correlation',165,correlation),('q2_processes',185,processes),
          ('q5_confidence_intervals',205,cis),('q6_precision',210,precision),('q8_lower_tail',212,lambda p:zgraph(p,False)),
          ('q9_two_tails',212,lambda p:zgraph(p,True)),('q10_coatings',245,coatings),('q11_power',339,power),
          ('q12_intervals',205,lambda p:interval_compare(p,r)),('q13_paired',242,paired),('q14_raw_data',254,raw_anova)]:
        save(name,height,draw)
    print(json.dumps(r,indent=2))
    print('Generated figures for the actual homework; numerical t and F results independently cross-checked.')
