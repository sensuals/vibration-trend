import json,os,math
R=range;f=max;N=min;u=len;M=lambda x:sorted(x)[u(x)//2];q=.114;D=.061;H,J,U,V,Y='insufficient_data','no_change','sustained_rise','spike_recovery','step_stable'
def S(t,v):
 y=[*map(math.log10,v)];n=u(y);s=sorted(y);j=f(R(n-1),key=lambda i:s[i+1]-s[i]);h=s[j]if j<n-4 and M(s[:j+1])-M(s[j+1:])<-.456 and(f(y[:j+1])>s[j]or s[j+1]-s[j]>=.55)else-999;a,b=zip(*[(x,z)for x,z in zip(t,y)if z>h]);m=u(b);Z=a[-1]
 if m<15 or Z-a[0]<14:return H,None
 c=[M(b[i:i+3])for i in R(m-2)];C=lambda:(H,None)if 2<=sum(x>P+q for x in b[h:])<=5 and Z-a[h]<7 and all(M(b[i:i+5])<M(b[h:])-.097 for i in R(0,h-4,5))and b[h]-b[-1]<=.085 else(J,None);p=[0]
 for z in b:p+=p[-1]+z,
 k=f(R(1,m),key=lambda i:p[m]*i-p[i]*m if a[i]<=Z-14 else-1e9)
 P=M(b[:k]);g=N(R(k+1),key=lambda i:p[i]-i*(P+.09));e=next((i for i in R(g,m-3)if N(c[i:i+2])>P+D),g);w=(m-g)//3;r=g+w;E=M(b[g:r]);L=M(b[g+2*w:]);d=L-P;x=z=i=0;h=m-1
 while i<m-2:
  if c[i]<=P+q:i+=1;continue
  j=i
  while i<m-2 and c[i]>P+q:i+=1
  s=f(c[j:i]);h=j+1
  if a[i-1]-a[j]>=3 and s-P>f(z,.13)and c[j]<s and d<=.13:z=s-P;x=j
 if not x and sum(v>P+D for v in b[e:])<7:return C()
 t=M(a[g:r]);y=(m+g)//2;n=sum(v<=P+.03 for v in b[y:])*4>=m-y;l=V if x and f(c)-L>.09 else U if L-E>.08 else Y if d>D else 0
 if not l or n and l!=V:return C()
 O=(a[x-1]+a[x])/2 if l==V else(a[g-1]+a[g])/2
 if l==U:
  d=e
  while d>2 and f(c[d-2:d])>P+.03:d-=1
  y=a[d];O=f(y-20,N(a[e],y-.03*(t-y)/f(E-P-.03,.01)))
 return l,O
E=os.getenv;I=E('MAKEFUN_INPUT_DIR');O=E('MAKEFUN_OUTPUT_DIR')
for x in os.listdir(I):
 if x[-3:]=='.in':d=json.load(open(I+'/'+x));l,o=S(d['timestamps'],d['values']);json.dump({'label':l,'onset_time':o},open(O+'/'+x[:-3]+'.out','w'))
