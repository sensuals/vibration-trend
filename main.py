import json,os,math as q
from statistics import median as M
H='insufficient_data';J='no_change';U='sustained_rise';V='spike_recovery'
def C(a,b):
 F=M([y for x,y in zip(a,b)if x<=a[0]*.4+a[-1]*.6]);j=len(b)-1;n=0
 while j>=0 and b[j]>F+.1139:n+=1;j-=1
 if 2<=n<=5:
  f=j+1;w=(a[j]+a[f])/2
  if a[-1]-w<7:
   R=M(b[f:]);d=[M(b[i:i+5])for i in range(0,f-4,5)]
   if not any(x>=R-.0969 for x in d) and not(b[f]-b[-1]>.05 and b[f]-M(b[f+1:])>.03):return H,None
 return J,None
def S(t,v):
 y=[q.log10(x)for x in v];n=len(y);s=sorted(y);r=sorted(v);j=max(range(n-1),key=lambda i:s[i+1]-s[i]);g=s[j+1]-s[j];h=-1e99
 if g>=.15 and 1<=j<n-4 and M(r[:j+1])<.35*M(r[j+1:]):h=(s[j]+s[j+1])/2
 a=[x for x,z in zip(t,y)if z>h];b=[z for z in y if z>h];m=len(b)
 if m<15 or a[-1]-a[0]<14:return H,None
 p=[0.]
 for z in b:p+=[p[-1]+z]
 B=-1;k=-1
 for i in range(6,m-6):
  if a[i-1]-a[0]<10 or a[-1]-a[i]<14:continue
  e=(p[i]*m-p[m]*i)**2/(i*(m-i))
  if e>B:B=e;k=i
 if k<0:return J,None
 P=M(b[:k]);K=max(b[k:])
 if abs(M(b[k:])-P)<.061 and K-P<=.204:return C(a,b)
 o=b[k:];w=len(o)//3;E=M(o[:w]);L=M(o[-max(w,6):])
 f=sum(r2:=a[k:])/len(r2);e=sum(o)/len(o);c=sum((x-f)*(y-e)for x,y in zip(r2,o));v=sum((x-f)**2 for x in r2)or 1;s=c/v
 R=0;D=0;N=0
 for i in range(k,m):
  if b[i]>P+.1461:
   N+=1
   if N>R:R=N;D=a[i]-a[i-N+1]
  else:N=0
 if s>.004 and L-E>.1461:l=U
 elif K-P>.204 and L-P<=.1461 and K-L>.1303 and R>=4 and D>=1:l=V
 elif L-P>.0607:l='step_stable'
 else:return C(a,b)
 if l==U:
  G=P+.0607;O=(a[k-1]+a[k])/2
  for i in range(1,m-2):
   if min(b[i:i+3])>G:O=(a[i-1]+a[i])/2;break
 else:
  G=(P+K)/2 if l==V else(P+L)/2;O=(a[k-1]+a[k])/2;A=1e9
  for i in range(1,m):
   if b[i-1]<=G<=b[i] or b[i-1]>=G>=b[i]:
    if abs(i-k)<A:A=abs(i-k);O=(a[i-1]+a[i])/2
 if a[-1]-O<14:return C(a,b)
 return l,round(O,4)
I=os.getenv('MAKEFUN_INPUT_DIR','/input');W=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for x in os.listdir(I):
 if x[-3:]=='.in':
  d=json.load(open(I+'/'+x));l,o=S(d['timestamps'],d['values'])
  open(W+'/'+x[:-3]+'.out','w').write(json.dumps({'label':l,'onset_time':o}))
