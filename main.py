import math,json,os
sort=lambda p:sorted(p)[len(p)//2];B,K,S,A,T='sustained_rise step_stable no_change spike_recovery insufficient_data'.split()
def main(t,d):
  y=[*map(math.log10,d)];s=sorted(y);j=max(range(len(s)-1),key=lambda i:s[i+1]-s[i]);v=s[j]if j<len(s)-4 and sort(s[j+1:])-sort(s[:j+1])>.456 and(s[j+1]-s[j]>=.55 or max(y[:j+1])>s[j])else-999;a,b=[p for p,z in zip(t,y)if z>v],[z for p,z in zip(t,y)if z>v];m=len(b);Z=a[-1]
  if 15>m or 14>Z-a[0]:return T,None
  c=list(map(sort,zip(b,b[1:],b[2:])));C=lambda:(T,None)if Z-a[v]<7 and 2<=sum(p>P+.114 for p in b[v:])<=5 and b[v]-b[-1]<=.085 else(S,None);d=[0]
  for z in b:d.append(d[-1]+z)
  i=max(range(1,m),key=lambda i:d[m]*i-d[i]*m if a[i]<=Z-14 else-1e9)
  g=i;P=sort(b[:i])
  while g>2 and P+.09<c[g-2]:g-=1
  g=m-4 if g>m-4 else g
  p=i=0;v=m-1;d=(m-g)//3;r=g+d;E=sort(b[g:r]);L=sort(b[r+d:])
  while i<m-2:
    if P+.114>=c[i]:i+=1;continue
    j=i
    while i<m-2 and P+.114<c[i]:i+=1
    v=j+1;s=max(c[j:i])
    if a[i-1]-a[j]>=3:
      if not p and L-P<=.13:p=j
  if not p and 7>sum(d>P+.061 for d in b[r:]):return C()
  l=A*(p and .09<max(c)-L)or B*(L-E>.08)or K*(L-P>.061)
  if not l:return C()
  if A==l:g=p
  O=(a[g-1]+a[g])/2
  if l==B:
    d=r
    while d>2 and P+.02<max(c[d-2:d]):d-=1
    O=a[d]-.02*(a[r-1]-a[d])/max(E-P-.02,.01)
  return l,O
O,i=map(os.getenv,('MAKEFUN_OUTPUT_DIR','MAKEFUN_INPUT_DIR'))
for p in os.listdir(i):
  if'.in'==p[-3:]:l,e=main(*json.load(open(i+'/'+p)).values());json.dump(dict(label=l,onset_time=e),open(O+'/'+p[:-3]+'.out','w'))