import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+(i//4&1) for i in range(32)]
def q(f,r):
 return -1 if f<0 or f>7 or r<0 or r>7 or (f+r)%2 else r*4+(f-(r&1))//2
N=[[(q(C[i]+a,R[i]+b),q(C[i]+2*a,R[i]+2*b)) for a,b in ((1,1),(-1,1),(1,-1),(-1,-1))] for i in range(32)]
M=[0,0,0,0,2,2,2,2,4,4,4,4,6,6,6,6,9,9,9,9,12,12,12,12,16,16,16,16,22,22,22,22]
K=[2,2,2,2,2,3,3,2,2,3,4,3,2,3,4,3,3,4,3,2,3,4,3,2,2,3,3,2,2,2,2,2]
def gen(b,s):
 o=(1,2) if s==0 else (3,4);e=(3,4) if s==0 else (1,2);d=(0,1) if s==0 else (2,3);z=7 if s==0 else 0;cp=[]
 for i,p in enumerate(b):
  if p in o:
   ds=range(4) if p in(2,4) else d;st=[(i,bytearray(b),(i,))]
   while st:
    x,bb,pa=st.pop();mv=False
    for k in ds:
     a,l=N[x][k]
     if a>=0 and l>=0 and bb[a] in e and bb[l]==0:
      nb=bytearray(bb);nb[a]=0;nb[l]=nb[x];nb[x]=0;cr=nb[l] in(1,3) and R[l]==z
      if cr:nb[l]+=1
      if cr:cp.append((pa+(l,),bytes(nb)))
      else:st.append((l,nb,pa+(l,)))
      mv=True
    if not mv and len(pa)>1:cp.append((pa,bytes(bb)))
 if cp:return cp
 m=[]
 for i,p in enumerate(b):
  if p in o:
   ds=range(4) if p in(2,4) else d
   for k in ds:
    a,_=N[i][k]
    if a>=0 and b[a]==0:
     nb=bytearray(b);nb[a]=nb[i];nb[i]=0
     if nb[a] in(1,3) and R[a]==z:nb[a]+=1
     m.append(((i,a),bytes(nb)))
 return m
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+M[i]
  elif p==2:s+=160+K[i]
  elif p==3:s-=100+M[31-i]
  elif p==4:s-=160+K[i]
 return s
T={};O={};ND=[0];BG=[6000]
def sr(b,s,dep,al,be,qd):
 ND[0]+=1
 if ND[0]>BG[0]:raise TimeoutError
 mv=gen(b,s)
 if not mv:return -100000
 if dep<=0:
  v=ev(b) if s==0 else -ev(b);cp=[x for x in mv if abs(R[x[0][1]]-R[x[0][0]])==2]
  if not cp or qd>5:return v
  for _,nb in cp:
   w=-sr(nb,1-s,0,-be,-al,qd+1)
   if w>v:v=w
   if v>al:al=v
   if al>=be:break
  return v
 k=(b,s,dep);v=T.get(k)
 if v is not None:return v
 best=-10**9;bp=None
 if len(mv)>1:mv.sort(key=lambda x:(x[0]!=O.get((b,s)),abs(R[x[0][1]]-R[x[0][0]])!=2,-len(x[0])))
 for pa,nb in mv:
  w=-sr(nb,1-s,dep-1,-be,-al,0)
  if w>best:best=w;bp=pa
  if best>al:al=best
  if al>=be:break
 T[k]=best
 if bp:O[(b,s)]=bp
 return best
def ch(b,s,nc):
 rt=gen(b,s)
 if len(rt)==1:return rt[0][0]
 np=sum(x>0 for x in b);BG[0]=6000 if np>=20 else 8000 if np>=12 else 12000
 if nc>=32:BG[0]//=2
 if len(T)>150000:T.clear();O.clear()
 best=rt[0][0]
 for d in range(2,13):
  ND[0]=0
  try:
   sc=[]
   for pa,nb in rt:sc.append((-sr(nb,1-s,d-1,-10**9,10**9,0),pa))
   sc.sort(key=lambda x:-x[0]);best=sc[0][1];od={pa:nb for pa,nb in rt};rt=[(pa,od[pa]) for _,pa in sc]
  except TimeoutError:break
 return best
def post(p,y):
 r=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(p+" HTTP %s"%e.code)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();b=bytes(1 if c=="b" else 2 if c=="B" else 3 if c=="w" else 4 if c=="W" else 0 for c in ps[0]);s=0 if ps[1]=="b" else 1
  pa=ch(b,s,int(ps[2]));mv="".join(F[C[i]]+str(R[i]+1) for i in pa)
  if mv not in g["legal_moves"]:
   print("WARN mismatch",pa,g["legal_moves"],file=sys.stderr);mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
 print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
