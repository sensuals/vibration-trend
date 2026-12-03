import math,json,os
sort=lambda p:sorted(p)[len(p)>>1];B,K,S,A,T='sustained_rise step_stable no_change spike_recovery insufficient_data'.split()
def main(t,d):
  y=list(map(math.log10,d));s=sorted(y);j=max(range(len(s)-1),key=lambda i:s[i+1]-s[i]);v=s[j]if j<len(s)-4 and sort(s[j+1:])-sort(s[:j+1])>.456 and(s[j+1]-s[j]>=.55 or max(y[:j+1])>s[j])else-999;a,b=[p for p,z in zip(t,y)if z>v],[z for p,z in zip(t,y)if z>v];m=len(b);Z=a[-1]
  if m<15 or Z-a[0]<14:return T,None
  c=[sort(p)for p in zip(b,b[1:],b[2:])];C=lambda:(T,None)if Z-a[v]<7 and 2<=sum(p>P+.114 for p in b[v:])<=5 and b[v]-b[-1]<=.085 else(S,None);d=[0]
  for z in b:d+=d[-1]+z,
  i=max(range(1,m),key=lambda i:d[m]*i-d[i]*m if a[i]<=Z-14 else-1e9)
  P=sort(b[:i]);g=i
  while g>2 and c[g-2]>P+.09:g-=1
  g=min(g,m-4)
  d=(m-g)//3;r=g+d;E=sort(b[g:r]);L=sort(b[r+d:]);p=i=0;v=m-1
  while i<m-2:
    if c[i]<=P+.114:i+=1;continue
    j=i
    while i<m-2 and c[i]>P+.114:i+=1
    s=max(c[j:i]);v=j+1
    if a[i-1]-a[j]>=3:
      if not p and L-P<=.13:p=j
  if not p and sum(d>P+.061 for d in b[r:])<7:return C()
  l=A*(p and max(c)-L>.09)or B*(L-E>.08)or K*(L-P>.061)
  if not l:return C()
  if l==A:g=p
  O=(a[g-1]+a[g])/2
  if l==B:
    d=r
    while d>2 and max(c[d-2:d])>P+.02:d-=1
    O=a[d]-.02*(a[r-1]-a[d])/max(E-P-.02,.01)
  return l,O
i,O=map(os.getenv,('MAKEFUN_INPUT_DIR','MAKEFUN_OUTPUT_DIR'))
for p in os.listdir(i):
  if p[-3:]=='.in':l,e=main(*json.load(open(i+'/'+p)).values());json.dump(dict(label=l,onset_time=e),open(O+'/'+p[:-3]+'.out','w'))