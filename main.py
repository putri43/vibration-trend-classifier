import json,os,glob
from statistics import median as m
def s(t,v):
 n=len(t);y=sorted(v);M=y[n//2];r=1.;b=-1
 for i in range(n-1):q=y[i+1]/y[i]if 0<y[i]<M else 1;r,b=(q,i)if q>r else(r,b)
 if r>1.5 and m(y[:b+1])<M/3:a=[x for x in zip(t,v)if x[1]>y[b]]
 else:a=list(zip(t,v))
 p,q=zip(*a);n=len(a)
 if n<15 or p[-1]-p[0]<14:return 0,None
 k=max(3,n//5);A=m(q[:k]);B=m(q[-k:]);C=m(sorted(q)[-5:]);c=1.3*A
 f=lambda U,w=10 if n>=40 else max(3,n//6):next((((p[i-1]+p[i])/2,i)for i in range(1,n-w)if q[i]>U and m(q[i:i+w])>U),(None,-1))
 j=n-1
 while j>=0 and q[j]>c:j-=1
 if 2<=n-1-j<=5 and j>=1 and p[-1]-(p[j]+p[j+1])/2<7:
  if not any(q[i]>c and m(q[i:i+10])>c for i in range(1,max(1,j-8)))and m(q[max(0,j-9):j+1])<1.15*A:return 0,None
 if C>1.5*A and C>1.3*B and sum(x>1.4*A for x in q)>=3:
  o,i=f(c,3)
  if i>=1 and n-i>=7 and p[-1]-p[i]>=14:return 2,o
 if B<1.15*A:return 1,None
 o,i=f(min(c,(A+B)/2))
 if i<1 or i<6 or p[i-1]-p[0]<10 or n-i<7 or p[-1]-p[i]<14:return 1,None
 z=q[i:];h=max(1,len(z)//3)
 return(3 if m(z[-h:])>1.25*m(z[:h])else 4),o
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for g in sorted(glob.glob(I+'/*.in')):
 d=json.load(open(g));l,o=s(d['timestamps'],d['values'])
 open(O+'/'+g.split('/')[-1][:-3]+'.out','w').write(json.dumps({'label':['insufficient_data','no_change','spike_recovery','sustained_rise','step_stable'][l],'onset_time':o}))
