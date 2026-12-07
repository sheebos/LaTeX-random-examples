from pathlib import Path
ns={};exec(Path('tmp/pdfs/verify_numbers.py').read_text().split('res={}')[0],ns)
import math,json,statistics as st
r={}
r['t_table']={str(df):{str(q):ns['root_sf'](lambda t:ns['tp'](t,df)/2,q) for q in [.1,.05,.025,.01,.005]} for df in [4,11]}
r['F_table']={str(q):ns['root_sf'](lambda f:ns['fp'](f,2,9),q) for q in [.05,.01]}
r['Q4']={'SE':3/20,'CI':[8.2-1.96*.15,8.2+1.96*.15],'n_unrounded':(1.96*3/.1)**2,'n':math.ceil((1.96*3/.1)**2),'minutes':2*3458/400}
r['Q5']={'z':2,'p':1-ns['Phi'](2),'cutoff':100+1.645,'beta':ns['Phi'](101.645-103),'power':1-ns['Phi'](101.645-103)}
se=math.sqrt(36/9+9/9);df=25/(16/8+1/8);r['Q6']={'SE':se,'df':df,'t':3/se,'CI_df11':[3-2.201*se,3+2.201*se],'p_df11':ns['tp'](3/se,11),'p_exact_df':ns['tp'](3/se,df)}
d=[1,2,1,3,3];se=st.stdev(d)/math.sqrt(5);r['Q7']={'mean':st.mean(d),'variance':st.variance(d),'SE':se,'t':2/se,'CI':[2-2.776*se,2+2.776*se],'p':ns['tp'](2/se,4)}
gm=37/3;ssb=4*sum((x-gm)**2 for x in [10,12,15]);f=(ssb/2)/4;r['Q8']={'grand':gm,'SSW':36,'SSB':ssb,'MSW':4,'MSB':ssb/2,'F':f,'p':ns['fp'](f,2,9)}
Path('tmp/pdfs/practice_exam_checks.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
