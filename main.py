import json,os,math
R=range;f=max;N=min;u=len;M=lambda x:sorted(x)[u(x)//2];q=.114;D=.061;H,J,U,V,Y='insufficient_data','no_change','sustained_rise','spike_recovery','step_stable'
def S(t,v):
 y=[*map(math.log10,v)];n=u(y);s=sorted(y);j=f(R(n-1),key=lambda i:s[i+1]-s[i]);g=s[j+1]-s[j];h=s[j]if j<n-4 and s[(j+1)//2]-s[(n+j+1)//2]<-.456 and(f(y[:j+1])>s[j]or g>=.55)else-999;a,b=zip(*[(x,z)for x,z in zip(t,y)if z>h]);m=u(b);Z=a[-1]
 if m<15 or Z-a[0]<14:return H,None
 c=[M(b[i:i+3])for i in R(m-2)];C=lambda:(H,None)if 2<=sum(x>P+q for x in b[jr:])<=5 and Z-a[jr]<7 and all(M(b[i:i+5])<M(b[jr:m])-.097 for i in R(0,jr-4,5))and b[jr]-b[-1]<=.085 else(J,None);p=[0]
 for z in b:p+=p[-1]+z,
 k=f(R(1,m),key=lambda i:p[m]*i-p[i]*m if a[i]<=Z-14 else-1e9)
 P=M(b[:k]);ia=N(R(k+1),key=lambda i:p[i]-i*(P+.09));dep=next((i for i in R(ia,m-3)if N(c[i:i+2])>P+D),ia);w=(m-ia)//3;i1=ia+w;E=M(b[ia:i1]);L=M(b[ia+2*w:m]);d=L-P;spk=ba=i=0;jr=m-1
 while i<m-2:
  if c[i]<=P+q:i+=1;continue
  s0=i
  while i<m-2 and c[i]>P+q:i+=1
  e0=i-1;pk=f(c[s0:i]);jr=s0+1
  if a[e0]-a[s0]>=3 and pk-P>f(ba,.13)and c[s0]<pk and d<=.13:ba=pk-P;spk=s0
 if not spk and sum(x>P+D for x in b[dep:])<7:return C()
 tE=M(a[ia:i1]);y=(m+ia)//2;rec=sum(x<=P+.03 for x in b[y:])*4>=m-y;l=V if spk and f(c)-L>.09 else U if L-E>.08 else Y if d>D else 0
 if not l or rec and l!=V:return C()
 O=(a[spk-1]+a[spk])/2 if l==V else(a[ia-1]+a[ia])/2
 if l==U:
  d30=dep
  while d30>2 and f(c[d30-2:d30])>P+.03:d30-=1
  y=a[d30];O=f(y-20,N(a[dep],y-.03*(tE-y)/f(E-P-.03,.01)))
 return l,O
E=os.getenv;I=E('MAKEFUN_INPUT_DIR');O=E('MAKEFUN_OUTPUT_DIR')
for x in os.listdir(I):
 if x[-3:]=='.in':d=json.load(open(I+'/'+x));l,o=S(d['timestamps'],d['values']);json.dump({'label':l,'onset_time':o},open(O+'/'+x[:-3]+'.out','w'))
