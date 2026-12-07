import math,json,statistics as st
from pathlib import Path
# Regularized incomplete beta via continued fraction, for t/F verification only.
def cf(a,b,x):
    qab=a+b; qap=a+1; qam=a-1;c=1.;d=1-qab*x/qap;d=1/d;h=d
    for m in range(1,500):
        aa=m*(b-m)*x/((qam+2*m)*(a+2*m));d=1+aa*d;c=1+aa/c
        d=1/(d or 1e-300);c=c or 1e-300;h*=d*c
        aa=-(a+m)*(qab+m)*x/((a+2*m)*(qap+2*m));d=1+aa*d;c=1+aa/c
        d=1/(d or 1e-300);c=c or 1e-300;delta=d*c;h*=delta
        if abs(delta-1)<1e-14:return h
    raise RuntimeError('no convergence')
def ib(a,b,x):
    if x<=0:return 0.
    if x>=1:return 1.
    v=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log1p(-x))
    return v*cf(a,b,x)/a if x<(a+1)/(a+b+2) else 1-v*cf(b,a,1-x)/b
def tp(t,df):return ib(df/2,.5,df/(df+t*t))
def fp(f,d1,d2):return ib(d2/2,d1/2,d2/(d2+d1*f))
def root_sf(sf,q):
    lo,hi=0,100
    for _ in range(100):
        mid=(lo+hi)/2
        if sf(mid)>q:lo=mid
        else:hi=mid
    return (lo+hi)/2
Phi=lambda x:.5*math.erfc(-x/math.sqrt(2))
res={}
res['hw5']={'SE':15/6,'CI95':[352-1.96*2.5,352+1.96*2.5],'n15':math.ceil((1.96*15/1.5)**2),'n10':math.ceil((1.96*10/1.5)**2)}
res['hw6']={'CI':[12.4-1.96*.1,12.4+1.96*.1],'n':round((1.96*5/.05)**2),'minutes':6*38416/2500}
res['hw8_p']=Phi(-1.8);res['hw9_p']=2*(1-Phi(2.2))
se=math.sqrt((25**2+22**2)/17);res['hw10']={'SE':se,'z':18/se,'p':2*(1-Phi(18/se))}
v=4/math.sqrt(30);res['hw11']=[{'alpha':q,'cutoff':78+z*v,'beta':Phi((78+z*v-80)/v)} for q,z in [(.05,1.645),(.01,2.326)]]
a,b=6.1**2/10,12.3**2/15;se=math.sqrt(a+b);df=(a+b)**2/(a*a/9+b*b/14);crit=root_sf(lambda t:tp(t,df)/2,.025)
res['hw12_welch']={'SE':se,'df':df,'t':6.6/se,'p':tp(6.6/se,df),'critical':crit,'CI':[6.6-crit*se,6.6+crit*se]}
sp2=(9*6.1**2+14*12.3**2)/23;se=math.sqrt(sp2*(1/10+1/15));res['hw12_pool']={'variance':sp2,'SE':se,'t':6.6/se,'p':tp(6.6/se,23)}
d=[1.5,1.3,.9,1.7,.9,1.8];se=st.stdev(d)/math.sqrt(6);crit=root_sf(lambda t:tp(t,5)/2,.025);res['hw13']={'mean':st.mean(d),'s2':st.variance(d),'SE':se,'t':st.mean(d)/se,'p':tp(st.mean(d)/se,5),'CI':[st.mean(d)-crit*se,st.mean(d)+crit*se]}
groups=[[241,229,252,236,247],[259,248,262,255,251,260],[238,244,233,240]];gm=st.mean(sum(groups,[]));ssw=sum(sum((x-st.mean(g))**2 for x in g) for g in groups);ssb=sum(len(g)*(st.mean(g)-gm)**2 for g in groups);f=(ssb/2)/(ssw/12)
res['hw14']={'grand':gm,'SSW':ssw,'SSB':ssb,'MSW':ssw/12,'MSB':ssb/2,'F':f,'p':fp(f,2,12),'critical':root_sf(lambda f:fp(f,2,12),.05)}
Path('tmp/pdfs/numerical_verification.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
