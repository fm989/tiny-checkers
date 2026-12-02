import os,json,urllib.request
class E(Exception):pass
F=[0]*32;R=[0]*32
for i in range(32):
 r=i//4;R[i]=r;F[i]=i%4*2+r%2
S=[];J=[]
for i in range(32):
 s=[];j=[]
 for a,b in((-1,-1),(1,-1),(-1,1),(1,1)):
  f=F[i]+a;r=R[i]+b
  s.append(r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 else -1)
  f2=F[i]+2*a;r2=R[i]+2*b
  j.append(r2*4+(f2-r2%2)//2 if 0<=f2<8 and 0<=r2<8 else -1)
 S.append(s);J.append(j)
PT=[R[i]*2+(2 if 2<=F[i]<=5 else 0)+(4 if R[i]==0 else 0) for i in range(32)]
KT=[2 if 2<=F[i]<=5 and 2<=R[i]<=5 else 0 for i in range(32)]
T={};N=[0];L=[0]*64
def n(i):return chr(97+F[i])+str(R[i]+1)
def pa(s):
 b=[0]*32
 for i,c in enumerate(s[:32]):b[i]={'b':1,'B':2,'w':3,'W':4}.get(c,0)
 return b,0 if s[33]=='b' else 1
def jw(i,p,b,ph,out):
 f=0
 for k in range(4):
  m=S[i][k];l=J[i][k]
  if m>=0 and l>=0 and b[m] and(b[m]<3)!=(p<3) and not b[l]:
   q=b[m];b[m]=0;b[i]=0;b[l]=p
   if(p==1 and l//4==7)or(p==3 and l//4==0):out.append(ph+[l])
   elif not jw(l,p,b,ph+[l],out):out.append(ph+[l])
   b[l]=0;b[m]=q;b[i]=p;f=1
 return f
def mv(b,d):
 c=[]
 for i,p in enumerate(b):
  if p and(p<3)==(d==0):jw(i,p,b,[i],c)
 if c:c.sort(key=len,reverse=True);return c
 m=[]
 for i,p in enumerate(b):
  if p and(p<3)==(d==0):
   for k in range(4)if p%2==0 else((2,3)if d==0 else(0,1)):
    j=S[i][k]
    if j>=0 and not b[j]:m.append([i,j])
 return m
def ap(b,m):
 c=b[:];p=c[m[0]]
 for a,z in zip(m,m[1:]):
  for k in range(4):
   if J[a][k]==z:c[S[a][k]]=0
  c[a]=0
 c[m[-1]]=p
 if p==1 and R[m[-1]]==7:c[m[-1]]=2
 elif p==3 and R[m[-1]]==0:c[m[-1]]=4
 return c
def ev(b,d):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=100+PT[i]
  elif p==2:v+=200+KT[i]
  elif p==3:v-=100+PT[31-i]
  elif p==4:v-=200+KT[31-i]
 return v if d==0 else -v
def se(b,d,a,be,t,pl):
 N[0]+=1
 if N[0]>12000:raise E()
 ms=mv(b,d)
 if not ms:return -999999+pl
 cp=[m for m in ms if abs(R[m[0]]-R[m[1]])>1]
 if t<=0:
  s=ev(b,d)
  if not cp:return s
  if s>=be:return s
  if s>a:a=s
  ms=cp
 k=(bytes(b),d);e=T.get(k);tt=0
 if e and e[0]>=t:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==-1 and e[1]<=a:return e[1]
  tt=e[3]
 if len(ms)>1:ms.sort(key=lambda m:(0 if m==tt else 1 if m==L[pl] else 2 if abs(R[m[0]]-R[m[1]])>1 else 3,-len(m)))
 a0=a;bs=0
 for u,m in enumerate(ms):
  q=abs(R[m[0]]-R[m[1]])>1;x=ap(b,m)
  if u>3 and t>2 and not q:
   s=-se(x,1-d,-a-1,-a,t-2,pl+1)
   if s>a:s=-se(x,1-d,-be,-a,t-1,pl+1)
  else:s=-se(x,1-d,-be,-a,t-1,pl+1)
  if s>a:
   a=s;bs=m
   if a>=be:
    if not q:L[pl]=m
    break
 T[k]=(t,a,0 if a0<a<be else 1 if a>=be else -1,bs)
 return a
def ch(b,d,L):
 if len(T)>500000:T.clear()
 N[0]=0
 ms=mv(b,d)
 if L:
  f=[m for m in ms if "".join(n(s) for s in m)in L]
  if f:ms=f
 if len(ms)==1:return "".join(n(s) for s in ms[0])
 bs=ms[0]
 for t in range(1,10):
  try:
   a=-1000000;bb=0
   for m in ms:
    s=-se(ap(b,m),1-d,-1000000,-a,t-1,1)
    if s>a:a=s;bb=m
   if bb:bs=bb
   ms.sort(key=lambda m:0 if m==bs else 1)
  except E:break
 return "".join(n(s) for s in bs)
def po(r,o):
 q=urllib.request.Request(U+r,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 return json.load(urllib.request.urlopen(q))
U=os.environ.get("MAKEFUN_ENV_URL","")
while 1:
 g=po("/game",{})
 if g.get("status")=="done":break
 T.clear()
 while g.get("status")=="your_move":
  b,d=pa(g["position"]);m=ch(b,d,g.get("legal_moves"));g=po("/move",{"game":g["game"],"move":m})
