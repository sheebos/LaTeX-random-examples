"""Original vector teaching figures. Standard library + installed PyMuPDF only."""
from pathlib import Path
import math
import pymupdf

OUT=Path('output/pdf/visual_cheatsheet_figures')
OUT.mkdir(exist_ok=True)
BLUE=(.10,.29,.48)
ORANGE=(.65,.26,.05)
LIGHT=(.78,.86,.93)
GRAY=(.55,.55,.55)

def text(p,x,y,s,size=14,align='center',color=(0,0,0)):
    w=pymupdf.get_text_length(s,fontsize=size,fontname='helv')
    if align=='center': x-=w/2
    if align=='right': x-=w
    p.insert_text((x,y),s,fontsize=size,color=color,fontname='helv')

def line(p,a,b,color=(0,0,0),width=1,dashes=None):
    p.draw_line(a,b,color=color,width=width,dashes=dashes)

def arrow(p,a,b,color=(0,0,0)):
    line(p,a,b,color)
    angle=math.atan2(b[1]-a[1],b[0]-a[0])
    for side in [-.45,.45]:
        q=(b[0]-7*math.cos(angle+side),b[1]-7*math.sin(angle+side))
        line(p,b,q,color)

def save(name,height,draw):
    d=pymupdf.open();p=d.new_page(width=360,height=height)
    draw(p);d.save(OUT/(name+'.pdf'));d.close()

def box(p):
    x=lambda v:30+300*v/40
    yy=61
    line(p,(x(4),yy),(x(28),yy))
    for v in [4,28]:line(p,(x(v),yy-10),(x(v),yy+10))
    p.draw_rect(pymupdf.Rect(x(10),yy-16,x(22),yy+16),fill=LIGHT,color=BLUE)
    line(p,(x(16),yy-16),(x(16),yy+16),BLUE,2)
    p.draw_circle((x(37),yy),3,fill=ORANGE,color=ORANGE)
    for v,lab,ty in [(10,'Q1',27),(16,'median',101),(22,'Q3',27)]:
        text(p,x(v),ty,lab)
        arrow(p,(x(v),ty+4 if ty<yy else ty-14),(x(v),yy-18 if ty<yy else yy+18))
    text(p,91,127,'whisker endpoint',14)
    arrow(p,(100,113),(x(4),yy+10))
    text(p,284,127,'potential outlier',14)
    arrow(p,(297,110),(x(37),yy+4))
    line(p,(x(10),149),(x(22),149),BLUE,2)
    for v in [10,22]:line(p,(x(v),145),(x(v),153),BLUE)
    text(p,(x(10)+x(22))/2,172,'box width = IQR = middle 50%',14)
    text(p,180,196,'Schematic; horizontal axis = measured value',13)

def toolbox(p):
    # Equal-width histogram bins. Counts, not a probability density.
    text(p,63,17,'Histogram',15)
    for i,h in enumerate([12,28,47,36,19]):
        p.draw_rect(pymupdf.Rect(14+i*20,92-h,34+i*20,92),color=BLUE,fill=LIGHT)
    text(p,64,111,'value / bins',12)
    text(p,64,129,'height = count',12)
    text(p,180,17,'Scatter plot',15)
    line(p,(132,92),(229,92));line(p,(132,92),(132,32))
    for a,b in [(141,80),(151,77),(157,65),(170,74),(181,51),(188,59),(200,40),(215,36)]:
        p.draw_circle((a,b),2.5,fill=BLUE,color=BLUE)
    text(p,180,111,'one dot = (x, y)',12)
    text(p,180,129,'trend / outliers',12)
    text(p,302,17,'Empirical CDF',15)
    line(p,(253,92),(348,92));line(p,(253,92),(253,27))
    pts=[(253,92),(270,92),(270,78),(282,78),(282,64),(307,64),(307,50),(330,50),(330,36),(348,36)]
    p.draw_polyline(pts,color=BLUE,width=1.7)
    text(p,302,111,'fraction <= x',12)
    text(p,302,129,'read quantiles',12)

def errorbars(p):
    xx=lambda v:70+(v-470)*270/60
    for row,(lab,half) in enumerate([('SD',20),('SE',4),('95% CI',7.84)]):
        y=29+row*36
        text(p,61,y+5,lab,15,'right')
        line(p,(xx(493-half),y),(xx(493+half),y),BLUE,2)
        for v in [493-half,493+half]:line(p,(xx(v),y-7),(xx(v),y+7),BLUE,1.5)
        p.draw_circle((xx(493),y),3,color=(0,0,0),fill=(0,0,0))
    line(p,(70,125),(340,125))
    for v in [470,490,510,530]:
        line(p,(xx(v),125),(xx(v),129));text(p,xx(v),144,str(v),12)
    text(p,205,164,'strength (MPa); same center = 493',14)
    text(p,205,184,'Known SD = 20; n = 25; SE = 4',14)

def ci(p):
    x=lambda v:40+(v-480)*270/30
    line(p,(x(500),10),(x(500),115),GRAY,1,'[3 2] 0')
    for y,mean,half in [(25,497,7),(47,503,7),(69,491,7),(91,505,7)]:
        col=ORANGE if abs(mean-500)>half else BLUE
        line(p,(x(mean-half),y),(x(mean+half),y),col,2)
        p.draw_circle((x(mean),y),2.7,fill=col,color=col)
    text(p,315,128,'fixed mean',13,'right')
    text(p,315,145,'= 500',13,'right')
    text(p,105,128,'one sample per row',13)
    text(p,105,145,'dot = sample mean',13)

def density(p,xfunc,yfunc,pdf,lo,hi,fill=None,color=BLUE):
    pts=[(xfunc(lo+(hi-lo)*i/150),yfunc(pdf(lo+(hi-lo)*i/150))) for i in range(151)]
    if fill:
        p.draw_polyline([(xfunc(lo),yfunc(0))]+pts+[(xfunc(hi),yfunc(0))],
                        color=None,fill=fill,closePath=True)
    else:p.draw_polyline(pts,color=color,width=1.7)

def tails(p):
    pdf=lambda z:math.exp(-z*z/2)/math.sqrt(2*math.pi)
    x=lambda z:180+z*39
    for base,title,cut in [(91,'Critical-value regions: choose alpha first',1.96),
                           (222,'p-value tails: start at observed |z|',2.4)]:
        y=lambda v:base-v*133
        text(p,180,base-66,title,14)
        density(p,x,y,pdf,-3.8,-cut,LIGHT)
        density(p,x,y,pdf,cut,3.8,LIGHT)
        density(p,x,y,pdf,-3.8,3.8)
        line(p,(24,base),(336,base))
        for v in [-cut,cut]:line(p,(x(v),base),(x(v),base+5))
        text(p,180,base+17,'0',12)
        if cut==1.96:
            text(p,x(-cut),base+18,'-1.96',12)
            text(p,x(cut),base+18,'+1.96',12)
            text(p,60,base-29,'alpha/2',13)
            text(p,300,base-29,'alpha/2',13)
            text(p,180,base+38,'For alpha = .05; total shaded area = .05',13)
        else:
            text(p,x(-cut),base+18,'-|z obs|',12)
            text(p,x(cut),base+18,'+|z obs|',12)
            text(p,180,base+38,'total shaded area = two-sided p-value',13)

def power(p):
    x=lambda v:27+v*43
    pdf=lambda z:math.exp(-z*z/2)/math.sqrt(2*math.pi)
    cut=3.645
    for base,mu,title,lo,hi,col in [(83,2,'Null distribution: mean = mu0',cut,7,LIGHT),
                                    (197,5,'Specified alternative: mean = mu1',-1,cut,(.96,.87,.81))]:
        y=lambda v:base-v*130
        text(p,180,base-64,title,14)
        f=lambda v:pdf(v-mu)
        density(p,x,y,f,max(-.1,lo),min(7.3,hi),col)
        density(p,x,y,f,-.1,7.3)
        line(p,(23,base),(347,base))
        line(p,(x(cut),base-55),(x(cut),base+4),GRAY,1,'[3 2] 0')
        text(p,x(mu),base+18,'mu0' if mu==2 else 'mu1',12)
        if mu==2:
            text(p,266,base-20,'alpha',14)
            text(p,181,base+36,'cutoff c; reject to the right',13)
        else:
            text(p,137,base-19,'beta',14,color=ORANGE)
            text(p,277,base-37,'power',14)
            text(p,277,base-20,'= 1 - beta',13)
            text(p,180,base+36,'Same cutoff; evaluate under different means',13)

def anova(p):
    y=lambda v:130-v*4
    line(p,(48,15),(48,137));line(p,(48,137),(340,137))
    grand=15
    line(p,(48,y(grand)),(340,y(grand)),GRAY,1,'[4 2] 0')
    for xx,mean,vals in [(99,10,[8,10,12]),(192,14,[12,14,16]),(286,21,[19,21,23])]:
        for i,v in enumerate(vals):p.draw_circle((xx+(i-1)*7,y(v)),2.8,fill=BLUE,color=BLUE)
        line(p,(xx-20,y(mean)),(xx+20,y(mean)),BLUE,2)
    text(p,99,155,'A',13);text(p,192,155,'B',13);text(p,286,155,'C',13)
    text(p,154,20,'dot = observation',13)
    text(p,154,37,'short line = group mean',13)
    text(p,180,176,'dashed line = weighted grand mean',13)
    line(p,(319,y(21)),(319,y(grand)),ORANGE,1.5)
    for v in [21,grand]:line(p,(315,y(v)),(323,y(v)),ORANGE)
    arrow(p,(278,24),(319,(y(21)+y(grand))/2),ORANGE)
    text(p,278,15,'between',13,color=ORANGE)
    arrow(p,(93,113),(99,y(8)),BLUE)
    text(p,111,129,'within',13,color=BLUE)

def fplot(p):
    # F(2,12): survival (12/(12+2x))^6; density is its negative derivative.
    pdf=lambda v:(1+v/6)**-7
    x=lambda v:30+v*33
    y=lambda d:116-d*87
    density(p,x,y,pdf,3.885,9,LIGHT)
    density(p,x,y,pdf,0,9)
    line(p,(30,116),(338,116))
    line(p,(x(3.885),116),(x(3.885),121))
    text(p,x(3.885),139,'critical F',13)
    text(p,244,62,'reject in upper tail',14)
    arrow(p,(252,71),(x(5.3),y(pdf(5.3))+3))
    text(p,180,161,'F >= 0; no mirrored second tail',14)

if __name__=='__main__':
    for args in [('boxplot',205,box),('toolbox',140,toolbox),('sd_se_ci',193,errorbars),
                 ('repeated_cis',151,ci),('normal_tails',266,tails),('power',240,power),
                 ('anova_parts',182,anova),('f_tail',168,fplot)]:
        save(*args)
    print('Generated eight annotated vector figures without installing libraries.')
