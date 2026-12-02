import json,os,urllib.error as E,urllib.request as u
M=100000;KV=175;NB=10000
U=os.environ["MAKEFUN_ENV_URL"]
S=[-1]*128;KP=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);KP[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d in range(4):
  a=1 if d<2 else -1;b=-1 if d%2==0 else 1;x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
J=[S[S[q]*4+q%4] if S[q]>=0 else -1 for q in range(128)]
MP=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
CR=(0xF0000000,15)
B=W=K=D=Q=P=N=L=TN=0
TT={};MS=[[] for _ in range(129)];CS=[[] for _ in MS]
HI=[0]*2048;ST=[None]*129
class X(Exception):pass
def jm(p,a,s,k,o,t,u):
 f=0 if k or D==0 else 2;l=3 if k else f+1;g=False
 for d in range(f,l+1):
  w=J[s*4+d]
  if w<0 or (o>>w)&1:continue
  v=S[s*4+d]
  if not (t>>v)&1:continue
  g=True;z=u|(1<<v)
  if not k and (CR[D]>>w)&1:MS[p].append(a|(w<<5)|1024);CS[p].append(z)
  else:jm(p,a,w,k,o&~(1<<v),t&~(1<<v),z)
 if not g and u:MS[p].append(a|(s<<5));CS[p].append(u)
def gn(p):
 a=MS[p];b=CS[p];del a[:];del b[:]
 u,t=(B,W) if D==0 else (W,B);o=B|W;v=u
 while v:
  l=v&-v;s=l.bit_length()-1;v^=l;jm(p,s,s,(K>>s)&1,o&~l,t,0)
 if a:return len(a)
 v=u
 while v:
  l=v&-v;s=l.bit_length()-1;v^=l;k=(K>>s)&1;f=0 if k or D==0 else 2
  for d in range(f,4 if k else f+2):
   w=S[s*4+d]
   if w>=0 and not (o>>w)&1:a.append(s|(w<<5)|(1024 if not k and (CR[D]>>w)&1 else 0));b.append(0)
 return len(a)
def mk(m,c,p):
 global B,W,K,D,Q,P
 ST[p]=(B,W,K,D,Q,P);f=m&31;t=(m>>5)&31;w=(K>>f)&1;n=w|((m>>10)&1);e=D^1
 if D==0:B=(B^(1<<f))|(1<<t);W&=~c
 else:W=(W^(1<<f))|(1<<t);B&=~c
 K&=~c
 if w:K^=(1<<f)|(1<<t)
 elif n:K|=1<<t
 Q=0 if c else Q+1;D=e;P+=1
def um(p):
 global B,W,K,D,Q,P
 B,W,K,D,Q,P=ST[p]
def ev():
 m=0;y=0;n=0
 for u,g in ((B,1),(W,-1)):
  while u:
   l=u&-u;s=l.bit_length()-1;u^=l;n+=1;z=s if g>0 else 31-s
   if (K>>s)&1:m+=g*KV;y+=g*KP[z]
   else:m+=g*100;y+=g*MP[z]
 s=m+y+m*(24-n)//96
 return s if D==0 else -s
def sr(d,a,b,p):
 global N
 N+=1
 if N>=L:raise X
 if Q>=40:return 0
 n=gn(p)
 if n==0:return -M+p
 if P>=400:return 0
 if p>=128 or (d<=0 and not CS[p][0]):return ev()
 k=(B,W,K,D,Q);e=TT.get(k);tm=tc=-1
 if e:
  tm,tc=e[3],e[4]
  if e[1]>=d and (e[2]==1 or e[2]==2 and e[0]>=b or e[2]==3 and e[0]<=a):return e[0]
 o=[];ms=MS[p];cs=CS[p]
 for i in range(n):
  m=ms[i];c=cs[i]
  v=6000000 if m==tm and c==tc else 5000000+(c.bit_count()*4+(c&K).bit_count())*2+(1 if (m>>10)&1 else 0) if c else 4000000 if (m>>10)&1 else HI[D*1024+(m&1023)]
  o.append((-v,m,c))
 o.sort();a0=a;best=-M-1;bm=ms[0];bc=cs[0]
 for _,m,c in o:
  mk(m,c,p);s=-sr(d-1,-b,-a,p+1);um(p)
  if s>best:best=s;bm=m;bc=c
  if s>a:a=s
  if a>=b:
   if c==0 and not (m>>10)&1:HI[D*1024+(m&1023)]+=d*d+1
   break
 TT[k]=(best,d,3 if best<=a0 else 2 if best>=b else 1,bm,bc)
 return best
def rt(mv):
 global N,L,TN
 if len(mv)==1:return [mv[0][2]]
 o=mv;N=0
 for d in range(1,33):
  L=9e9 if d==1 else NB;al=-M-1
  try:
   for r in o:
    mk(r[0],r[1],0);r[3]=-sr(d-1,-M-1,-al,1);um(0)
    if r[3]>al:al=r[3]
  except X:break
  o.sort(key=lambda x:-x[3])
  if o[0][3]>=M-128:break
 TN+=N
 return [r[2] for r in o]
def pm(v):
 q=[(int(v[i+1])-1)*4+((ord(v[i])-97)>>1) for i in range(0,len(v),2)];c=0
 for a,b in zip(q,q[1:]):
  if abs((b>>2)-(a>>2))==2:c|=1<<(a+b)//2
 f=q[0]
 return [f|(q[-1]<<5)|(1024*(not (K>>f)&1 and (CR[D]>>q[-1])&1)),c,v,0]
def ch(g):
 global B,W,K,D,Q,P
 s=g["position"].split();B=W=K=0
 for i,t in enumerate(s[0]):
  k="bBwW".find(t)
  if k+1:
   if k<2:B|=1<<i
   else:W|=1<<i
   if k&1:K|=1<<i
 D=0 if s[1]=='b' else 1;Q=int(s[2]);P=g["plies"]
 return rt([pm(v) for v in g["legal_moves"]])
def ps(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(q) as r:return json.load(r)
 except E.HTTPError:return {"_e":1}
def mn():
 while True:
  g=ps("/game",{});TT.clear()
  if g["status"]=="done":break
  while g["status"]=="your_move":
   for m in ch(g):
    r=ps("/move",{"game":g["game"],"move":m})
    if "_e" not in r:g=r;break
   else:g=ps("/resign",{"game":g["game"]})
 print(g["wins"],g["draws"],g["losses"],TN)
if __name__=="__main__":mn()
