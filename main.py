import json,os,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
S=[(i//4,2*(i%4)+(i//4&1))for i in range(32)]
X={p:i for i,p in enumerate(S)}
D=((1,-1),(1,1),(-1,-1),(-1,1))
T=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=S[s]
 for d,(a,b)in enumerate(D):
  if(r+a,f+b)in X:T[s][d]=X[(r+a,f+b)]
N=[chr(97+S[i][1])+str(S[i][0]+1)for i in range(32)]
M=((0,1),(2,3))
TT={};nd=0;CV=0;MT=100000;RB=None
def cp(B,s,sd,ds,pt,cf,o):
 p=B[s];fd=False
 for d in ds:
  m=T[s][d]
  if m<0:continue
  l=T[m][d];mp=B[m]
  if l<0 or not mp or B[l]or(mp<3)==(sd==0):continue
  B[s]=0;B[m]=0;B[l]=p
  if p in(1,3)and S[l][0]in(0,7):o.append((pt+(l,),cf+(m,)))
  elif not cp(B,l,sd,ds,pt+(l,),cf+(m,),o):o.append((pt+(l,),cf+(m,)))
  B[s]=p;B[m]=mp;B[l]=0;fd=True
 return fd
def gn(B,sd,oc=False):
 o=[]
 for s in range(32):
  p=B[s]
  if p and(p<3)==(sd==0):cp(B,s,sd,(0,1,2,3)if p in(2,4)else M[sd],(s,),(),o)
 if o or oc:return o
 for s in range(32):
  p=B[s]
  if p and(p<3)==(sd==0):
   for d in(0,1,2,3)if p in(2,4)else M[sd]:
    t=T[s][d]
    if t>=0 and not B[t]:o.append(((s,t),()))
 return o
def do(B,m):
 pt,cf=m;p=B[pt[0]];tk=[B[c]for c in cf];B[pt[0]]=0
 for c in cf:B[c]=0
 e=pt[-1];B[e]=p+1 if p in(1,3)and S[e][0]in(0,7)else p
 return p,tk
def un(B,m,f):
 pt,cf=m;p,tk=f;B[pt[-1]]=0;B[pt[0]]=p
 for c,v in zip(cf,tk):B[c]=v
A=(0,6,12,20,30,42,56,0)
def mp(i):
 r,f=S[i]
 return A[r]+(5 if f in(3,4)else 2 if f in(2,5)else 0)+(6 if r==0 else 2 if r==1 else 0)-(2 if f in(0,7)else 0)
MP=[mp(i)for i in range(32)];WP=[MP[31-i]for i in range(32)]
KP=[12-(abs(2*S[i][0]-7)+abs(2*S[i][1]-7))for i in range(32)]
def ev(B):
 mt=0;ps=0;tt=0
 for i,p in enumerate(B):
  if not p:continue
  if p in(1,3):v=(MP,WP)[p//3][i];w=100
  else:v=KP[i];w=295
  if p<3:mt+=w;ps+=v
  else:mt-=w;ps-=v
  tt+=w
 return ps+mt+mt*(2400-tt)//4800
def od(B,ms,tm):
 def k(m):
  s=0
  if m==tm:s+=1<<30
  if m[1]:s+=(1<<20)+(sum(3 if B[c]in(2,4)else 1 for c in m[1])<<8)+len(m[1])
  return-s
 ms.sort(key=k)
class Ab(Exception):pass
def qs(B,sd,al,be,pl,nc):
 global nd;nd+=1
 if nc>=40:return 0
 c=gn(B,sd,True)
 if not c or pl>40:
  e=ev(B);return e if sd==0 else-e
 od(B,c,None);bs=-10*MT
 for m in c:
  f=do(B,m);sc=-qs(B,1-sd,-be,-al,pl+1,0);un(B,m,f)
  if sc>bs:bs=sc
  if sc>al:al=sc
  if al>=be:break
 return bs
def sr(B,sd,dp,al,be,pl,nc):
 global nd,RB
 if nc>=40:return 0
 if dp<=0:return qs(B,sd,al,be,pl,nc)
 nd+=1
 if nd>CV:raise Ab()
 ky=(bytes(B),sd);tm=None;en=TT.get(ky)
 if en:
  ed,vv,fl,em=en
  if ed>=dp and pl>0:
   if fl==0:return vv
   if fl==1 and vv>al:al=vv
   elif fl==2 and vv<be:be=vv
   if al>=be:return vv
  tm=em
 ms=gn(B,sd)
 if not ms:return-MT+pl
 od(B,ms,tm);bs=-10*MT;bm=ms[0];a=al
 for m in ms:
  f=do(B,m);sc=-sr(B,1-sd,dp-1,-be,-a,pl+1,0 if m[1]else nc+1);un(B,m,f)
  if sc>bs:bs=sc;bm=m
  if sc>a:a=sc
  if a>=be:break
 if pl==0:RB=bm
 fl=2 if bs<=al else 1 if bs>=be else 0
 if len(TT)>120000:TT.clear()
 TT[ky]=(dp,bs,fl,bm)
 return bs
def ps(pos):
 w=pos.split()
 return[".bBwW".index(c)for c in w[0]],0 if w[1]=="b"else 1,int(w[2])
def ch(pos,pl=0):
 global nd,CV,RB
 CV=20000 if pl<120 else 12000 if pl<220 else 6000
 B,sd,nc=ps(pos);TT.clear();ms=gn(B,sd)
 if len(ms)<=1:return"".join(N[s]for s in ms[0][0])if ms else None
 RB=ms[0];nd=0
 for dp in range(1,42):
  try:sr(B,sd,dp,-10*MT,10*MT,0,nc)
  except Ab:break
  if nd>CV:break
 return"".join(N[s]for s in RB[0])
def post(p,b):
 rq=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(rq)as rs:return json.load(rs)
def main():
 g0=None
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  if g["game"]!=g0:g0=g["game"];TT.clear()
  while g["status"]=="your_move":
   lg=g["legal_moves"]
   if len(lg)==1:mv=lg[0]
   else:
    try:cd=ch(g["position"],g["plies"])
    except Exception:cd=None
    mv=cd if cd in lg else lg[0]
   try:g=post("/move",{"game":g["game"],"move":mv})
   except urllib.error.HTTPError:g=post("/move",{"game":g["game"],"move":lg[0]})
main()
