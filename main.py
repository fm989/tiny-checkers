import json,os,sys,urllib.request as u,urllib.error as e
V=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
R=[s>>2 for s in range(32)]
G=[(s&3)*2+(s>>2&1) for s in range(32)]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r,f=R[s]+a,G[s]+b
  if 0<=r<8 and 0<=f<8:
   S[s][d]=r*4+(f>>1)
   r+=a;f+=b
   if 0<=r<8 and 0<=f<8:J[s][d]=r*4+(f>>1)
A=[0,0,2,4,7,11,16,0]
P=[0]*32;K=[0]*32;Q=[0]*32
for s in range(32):
 r,f=R[s],G[s];m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 P[s]=m;K[s]=3*(min(f,7-f)+min(r,7-r))-6
 m=A[7-r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==7:m+=8 if f in(1,5) else 4 if f==3 else 0
 Q[s]=m
NB=[(((S[s][0],J[s][0]),(S[s][1],J[s][1])),((S[s][2],J[s][2]),(S[s][3],J[s][3])),((S[s][0],J[s][0]),(S[s][1],J[s][1]),(S[s][2],J[s][2]),(S[s][3],J[s][3]))) for s in range(32)]
def q(n):return (ord(n[1])-49)*4+((ord(n[0])-97)>>1)
def n(s):return F[G[s]]+str(R[s]+1)
def pa(t):
 p=t.split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={".":0,"b":1,"B":2,"w":3,"W":4}[c]
 return b,0 if p[1]=="b" else 1
def gc(b,d,s,p,o,NB=NB,R=R,G=G):
 c=b[s];v=0
 for m,j in NB[s][2 if c in(2,4) else d]:
  if j>=0 and b[j]==0 and b[m] and (b[m]-1)//2!=d:
   k=b[m];b[m]=0;b[s]=0;b[j]=c
   if (c==1 and R[j]==7) or (c==3 and R[j]==0):
    b[j]=2 if c==1 else 4;o.append(p+[j])
   else:
    gc(b,d,j,p+[j],o);v=1
   b[j]=0;b[m]=k;b[s]=c
 if not v and len(p)>1:o.append(p)
def mv(b,d,NB=NB,gc=gc):
 o=[];c=[]
 for s in range(32):
  p=b[s]
  if p and (p-1)//2==d:
   E=NB[s][2 if p in(2,4) else d]
   for k,j in E:
    if j>=0 and b[j]==0 and b[k] and (b[k]-1)//2!=d:
     gc(b,d,s,[s],o);break
   else:
    for k,j in E:
     if k>=0 and b[k]==0:c.append([s,k])
 if o:return o
 return c
def ap(b,p):
 c=b[:];x=c[p[0]];c[p[0]]=0
 for a,d in zip(p,p[1:]):
  if abs(R[d]-R[a])==2:c[(R[a]+R[d])//2*4+((G[a]+G[d])//2>>1)]=0
 z=p[-1]
 if x==1 and R[z]==7:x=2
 elif x==3 and R[z]==0:x=4
 c[z]=x;return c
E=[[0]*32,[100+x for x in P],[200+x for x in K],[-100-x for x in Q],[-200-x for x in K]]
def ev(b,E=E):
 s=0
 for i,p in enumerate(b):s+=E[p][i]
 return s
N=[0];B=12000;T={};L=[0]*16
def se(b,d,a,l,t,y,R=R,mv=mv,ev=ev):
 N[0]+=1
 if N[0]>B:raise TimeoutError
 k=(bytes(b),d,t);x=T.get(k);u=None
 if x:
  s,f,u=x
  if f==0 or (f==1 and s>=l) or (f==2 and s<=a):return s
 m=mv(b,d)
 if not m:return -100000+y
 if t==0:
  s=ev(b) if d==0 else -ev(b)
  if s>=l:return l
  a=max(a,s)
  for w in m:
   if abs(R[w[1]]-R[w[0]])==2:
    s=-se(ap(b,w),1-d,-l,-a,0,y+1)
    if s>=l:return l
    a=max(a,s)
  return a
 z=-1000000;f=2;h=None
 m.sort(key=len,reverse=True)
 if u in m:m.remove(u);m.insert(0,u)
 j=L[y]
 if j and j in m:m.remove(j);m.insert(0,j)
 n=0
 for w in m:
  n+=1;q=t-1-(n>3 and t>2 and len(w)==2)
  s=-se(ap(b,w),1-d,-l,-a,q,y+1)
  if s>a and q<t-1:s=-se(ap(b,w),1-d,-l,-a,t-1,y+1)
  if s>z:z=s;h=w
  if s>a:a=s;f=0
  if a>=l and len(w)==2:L[y]=w
  if a>=l:f=1;break
 T[k]=(z,f,h);return z
def ch(b,d,L):
 if len(T)>500000:T.clear()
 if len(L)==1:return L[0]
 r=[(m,[q(m[i:i+2]) for i in range(0,len(m),2)]) for m in L]
 c={m:0 for m,_ in r};o=r[0][0];t=0
 for h in range(1,10):
  N[0]=0
  try:
   for m,p in r:c[m]=-se(ap(b,p),1-d,-1000000,1000000,h-1,1)
   t+=N[0]
   if t>B:break
   r.sort(key=lambda x:-c[x[0]]);o=r[0][0]
  except TimeoutError:break
 return o
def po(p,y):
 r=u.Request(V+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except e.HTTPError as x:sys.exit(f"{p}: HTTP {x.code} {x.read().decode(errors='replace')}")
while True:
 g=po("/game",{});T.clear()
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,d=pa(g["position"]);g=po("/move",{"game":g["game"],"move":ch(b,d,g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
