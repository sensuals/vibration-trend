import math,json,os
sort=lambda x:sorted(x)[len(x)//2];B,K,F,A,T='sustained_rise step_stable no_change spike_recovery insufficient_data'.split()
def main(t,v):
  y=[*map(math.log10,v)];s=sorted(y);n=len(y);j=max(range(n-1),key=lambda i:s[i+1]-s[i]);h=s[j]if j<n-4 and sort(s[j+1:])-sort(s[:j+1])>.456 and(s[j+1]-s[j]>=.55 or max(y[:j+1])>s[j])else-999;a,b=[x for x,z in zip(t,y)if z>h],[z for x,z in zip(t,y)if z>h];m=len(b);Z=a[-1]
  if m<15 or Z-a[0]<14:return T,None
  C=lambda:(T,None)if 2<=sum(x>P+.114 for x in b[h:])<=5 and Z-a[h]<7 and all(sort(b[i:i+5])<sort(b[h:])-.097 for i in range(0,h-4,5))and b[h]-b[-1]<=.085 else(F,None);c=[sort(b[i:i+3])for i in range(m-2)];p=[0]
  for z in b:p+=p[-1]+z,
  k=max(range(1,m),key=lambda i:p[m]*i-p[i]*m if a[i]<=Z-14 else-1e9)
  P=sort(b[:k]);g=min(range(k+1),key=lambda i:p[i]-i*(P+.09));e=next((i for i in range(g,m-3)if min(c[i:i+2])>P+.061),g);w=(m-g)//3;r=g+w;E=sort(b[g:r]);L=sort(b[r+w:]);u=sort(b[r:r+w]or[L]);d=L-P;x=z=i=0;h=m-1;v=[]
  while i<m-2:
    if c[i]<=P+.114:i+=1;continue
    j=i
    while i<m-2 and c[i]>P+.114:i+=1
    s=max(c[j:i]);h=j+1
    if a[i-1]-a[j]>=3:
      if i-j>=5 and s-P>.13:v+=s-P,
      if s-P>max(z,.13)and c[j]<s and d<=.13:z=s-P;x=j
  if not x and sum(v>P+.061 for v in b[e:])<7:return C()
  y=(m+g)//2;t=sort(a[g:r]);n=m-y<=sum(v<=P+.03 for v in b[y:])*7;s=L-E;y=L-u;f=s>.06 and y>.02 and y>.08*(d-s)and max([c[i+2]-c[i]for i in range(max(0,g-2),min(m-4,e+3))]+[0])<.3
  l=A if x and max(c)-L>.09 and(len(v)<2 or max(v[1:])<=.7*v[0]and d<=.13)else B if f else K if d>.061 else 0
  if not l or n and l!=A:return C()
  if l==A:g=x
  O=(a[g]+a[g-1])/2
  if l==K and c[g]<L-.09:
    d=e
    while d>2 and max(c[d-2:d])>P+.03:d-=1
    O=min(O,max((a[d]+a[d-1])/2,O-12))
  if l==B:
    d=e
    while d>2 and max(c[d-2:d])>P+.015:d-=1
    y=a[d];O=max(y-30,min(a[e],y-.015*(t-y)/max(E-P-.015,.01)*(1+.5*min((L-u)/max(u-E,.01),2))))
  return l,O
i=os.getenv('MAKEFUN_INPUT_DIR');O=os.getenv('MAKEFUN_OUTPUT_DIR')
for x in os.listdir(i):
  if x[-3:]=='.in':d=json.load(open(i+'/'+x));l,o=main(d['timestamps'],d['values']);json.dump({'label':l,'onset_time':o},open(O+'/'+x[:-3]+'.out','w'))