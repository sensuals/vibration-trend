import json,os,math as q
from statistics import median as M
H='insufficient_data';J='no_change';U='sustained_rise';V='spike_recovery'
def S(t,v):
 y=[*map(q.log10,v)];n=len(y);s=sorted(y);r=sorted(v);j=max(range(n-1),key=lambda i:s[i+1]-s[i]);h=-999
 if s[j+1]-s[j]>=.15 and 1<=j<n-4 and M(r[:j+1])<.35*M(r[j+1:]):h=(s[j]+s[j+1])/2
 a,b=zip(*[(x,z)for x,z in zip(t,y)if z>h]);m=len(b);A=a[0];Z=a[-1]
 if m<15 or Z-A<14:return H,None
 W=lambda i:(a[i-1]+a[i])/2
 def C():
  F=M([z for x,z in zip(a,b)if x<=A*.4+Z*.6]);N=0;j=m
  while j and b[j-1]>F+.114:N+=1;j-=1
  if 2<=N<=5 and Z-W(j)<7:
   R=M(b[j:]);d=[M(b[i:i+5])for i in range(0,j-4,5)]
   if all(x<R-.097 for x in d) and (b[j]-b[-1]<=.05 or b[j]-M(b[j+1:])<=.03):return H,None
  return J,None
 p=[0.]
 for z in b:p+=p[-1]+z,
 k=max((i for i in range(6,m-6)if a[i-1]-A>=10 and Z-a[i]>=14),key=lambda i:(p[i]*m-p[m]*i)**2/(i*(m-i)),default=-1)
 if k<0:return J,None
 o=b[k:];P=M(b[:k]);K=max(o)
 if abs(M(o)-P)<.061 and K-P<=.204:return C()
 w=len(o)//3;E=M(o[:w]);L=M(o[-max(w,6):])
 R=D=N=0
 for i in range(k,m):
  N=(N+1)*(b[i]>P+.146)
  if N>R:R=N;D=a[i]-a[i-N+1]
 if L-E>max(.146,.0025*(Z-a[k])):l=U
 elif K-P>.204 and L-P<=.146 and K-L>.13 and R>=4 and D>=1:l=V
 elif L-P>.0607:l='step_stable'
 else:return C()
 if l==U:O=W(next((i for i in range(1,m-2)if min(b[i:i+3])>P+.0607),k))
 else:
  G=(P+(K if l==V else L))/2
  O=W(min((i for i in range(1,m)if(b[i-1]-G)*(b[i]-G)<=0),key=lambda i:abs(i-k),default=k))
 if Z-O<14:return C()
 return l,round(O,4)
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');W=E('MAKEFUN_OUTPUT_DIR','/output')
for x in os.listdir(I):
 if x[-3:]=='.in':
  d=json.load(open(I+'/'+x));l,o=S(d['timestamps'],d['values'])
  open(W+'/'+x[:-3]+'.out','w').write(json.dumps({'label':l,'onset_time':o}))
