import os,json,http.client as h
BUDGET=30000
NB=[];NM=[]
for i in range(32):
 r,f=i>>2,2*(i&3)+((i>>2)&1);q=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  c,d=r+a,f+b;q.append(4*c+(d-(c&1))//2 if 0<=d<8 and 0<=c<8 and(d+c)%2==0 else-1)
 NB.append(tuple(q));NM.append(chr(97+f)+str(r+1))
R=(3,1,2,4,6,10,16,0);C=(0,1,2,2,2,2,1,0)
M=tuple(R[i>>2]+C[2*(i&3)+((i>>2)&1)]for i in range(32))
K=tuple(2*C[2*(i&3)+((i>>2)&1)]+2*C[i>>2]for i in range(32))
V=(0,100,200,100,200)
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p:t+=V[p]+(M[i] if p&1 else K[i])if p<3 else-(V[p]+(M[31-i] if p&1 else K[31-i]))
 return t if s==0 else-t
def D(p,s):return range(4)if p%2==0 else((0,1)if s==0 else(2,3))
def J(b,i,s,p,c,o):
 q=b[i];a=False
 for d in D(q,s):
  j=NB[i][d]
  if j<0:continue
  v=b[j]
  if v==0 or(v-1)//2==s:continue
  k=NB[j][d]
  if k<0 or b[k]:continue
  a=True;b[i]=0;b[j]=0
  if q&1 and(k>27 if s==0 else k<4):
   b[k]=2 if s==0 else 4;o.append((p+(k,),c+((j,v),)));b[k]=0
  else:b[k]=q;J(b,k,s,p+(k,),c+((j,v),),o);b[k]=0
  b[i]=q;b[j]=v
 if not a and len(p)>1:o.append((p,c))
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:J(b,i,s,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   for d in D(p,s):
    j=NB[i][d]
    if j>=0 and b[j]==0:o.append(((i,j),()))
 return o
def A(b,m):
 t,c=m;p=b[t[0]];b[t[0]]=0
 for j,_ in c:b[j]=0
 l=t[-1];b[l]=p+1 if p&1 and(l>27 if p==1 else l<4)else p
 return p
def U(b,m,p):
 t,c=m;b[t[-1]]=0
 for j,q in c:b[j]=q
 b[t[0]]=p
T={};N=[0];W=[[None,None]for _ in range(512)];H={}
class X(Exception):pass
def O(m,s,t,y):
 def k(v):
  a,b=v;z=0
  if v==t:z+=100000
  for _,q in b:z+=10*V[q]
  if b:z+=500
  if y<512:
   if v==W[y][0]:z+=9000
   elif v==W[y][1]:z+=8000
  return-z-H.get(v,0)
 return sorted(m,key=k)
def Q(b,s,a,e,y):
 N[0]+=1
 if N[0]>BUDGET:raise X
 v=E(b,s)
 if v>=e:return v
 if v>a:a=v
 m=G(b,s)
 if not m:return-100000+y
 if not m[0][1]:
  r=[w for w in m if(b[w[0][0]]==1 and w[0][-1]>27)or(b[w[0][0]]==3 and w[0][-1]<4)]
  if not r:return v
  m=r
 for w in O(m,s,None,y):
  p=A(b,w)
  try:v=-Q(b,1-s,-e,-a,y+1)
  finally:U(b,w,p)
  if v>=e:return v
  if v>a:a=v
 return a
def S(b,s,d,a,e,y):
 N[0]+=1
 if N[0]>BUDGET:raise X
 k=(bytes(b),s);z=T.get(k);t=None
 if z and z[0]>=d:
  if z[2]==0:return z[1]
  if z[2]==1 and z[1]>=e:return z[1]
  if z[2]==2 and z[1]<=a:return z[1]
  t=z[3]
 if d<=0:return Q(b,s,a,e,y)
 m=G(b,s)
 if not m:return-100000+y
 m=O(m,s,t,y);u=None;a0=a;g=-100001
 for w in m:
  p=A(b,w)
  try:v=-S(b,1-s,d-1,-e,-a,y+1)
  finally:U(b,w,p)
  if v>g:g=v;u=w
  if v>a:a=v
  if a>=e:
   if not w[1]:
    if y<512:
     if W[y][0]!=w:W[y][1]=W[y][0];W[y][0]=w
    H[w]=H.get(w,0)+d*d
   break
 T[k]=(d,g,0 if a0<g<e else 1 if g>=e else 2,u)
 return g
def F(b,s):
 m=G(b,s)
 if len(m)==1:return m[0]
 N[0]=0;u=m[0];d=2
 try:
  while d<=64:
   a=-100001;e=100001;c=None;g=-100001
   for w in O(m,s,T.get((bytes(b),s),(0,0,0,None))[3],0):
    p=A(b,w)
    try:v=-S(b,1-s,d-1,-e,-a,1)
    finally:U(b,w,p)
    if v>g:g=v;c=w
    if v>a:a=v
   u=c;d+=1
 except X:pass
 return u
def P(c,p,o):
 c.request("POST",p,json.dumps(o).encode(),{"Content-Type":"application/json"})
 r=c.getresponse();return json.loads(r.read())
u=os.environ["MAKEFUN_ENV_URL"].split("://",1)[1].split("/")[0]
hst,_,prt=u.partition(":")
c=h.HTTPConnection(hst,int(prt) if prt else 80,timeout=30)
D2={".":0,"b":1,"B":2,"w":3,"W":4}
while 1:
 g=P(c,"/game",{})
 if g.get("status")=="done":break
 n=g["game"];s=0 if g["colour"]=="black" else 1
 while g.get("status")=="your_move":
  b=[D2[x] for x in g["position"].split()[0]]
  w=F(b,s)
  g=P(c,"/move",{"game":n,"move":"".join(NM[i] for i in w[0])})
