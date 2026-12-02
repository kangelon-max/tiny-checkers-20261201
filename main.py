# v2 PVS+KL/HS
import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
S=[(i//4,2*(i%4)+(i//4&1))for i in range(32)]
X={p:i for i,p in enumerate(S)}
T=[[X.get((S[s][0]+a,S[s][1]+b),-1)for a,b in((1,-1),(1,1),(-1,-1),(-1,1))]for s in range(32)]
N=[chr(97+f)+str(r+1)for r,f in S]
M=((0,1),(2,3))
TT={};KL={};HS={};nd=0;CV=0;MT=1e5;RB=None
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
MP=(4,8,11,6,8,13,10,6,10,14,17,12,20,25,22,18,28,32,35,30,42,47,44,40,54,58,61,56,0,5,2,-2);WP=MP[::-1]
KP=[12-(abs(2*r-7)+abs(2*f-7))for r,f in S]
V=(0,MP,KP,WP,KP);W=(0,100,295,100,295)
def ev(B):
 mt=0;ps=0;tt=0
 for i,p in enumerate(B):
  if p:
   s=1 if p<3 else-1;mt+=s*W[p];ps+=s*V[p][i];tt+=W[p]
 return ps+mt+mt*(2400-tt)//4800
def od(B,ms,tm,pl):
 def k(m):
  s=0
  if m==tm:s+=1<<30
  if m[1]:s+=(1<<20)+(sum(3 if B[c]in(2,4)else 1 for c in m[1])<<8)+len(m[1])
  else:s+=(1<<15)if m in KL.get(pl,())else 0;s+=HS.get(m,0)
  return-s
 ms.sort(key=k)
class Ab(Exception):pass
def qs(B,sd,al,be,pl,nc):
 global nd;nd+=1
 if nc>=40:return 0
 c=gn(B,sd,True)
 if not c or pl>40:
  e=ev(B);return e if sd==0 else-e
 od(B,c,None,pl);bs=-10*MT
 for m in c:
  f=do(B,m);sc=-qs(B,1-sd,-be,-al,pl+1,0);un(B,m,f)
  bs=max(bs,sc);al=max(al,sc)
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
  ed,vv,fl,em=en;tm=em
  if ed>=dp and pl>0:
   if fl==0:return vv
   if fl==1 and vv>al:al=vv
   elif fl==2 and vv<be:be=vv
   if al>=be:return vv
 ms=gn(B,sd)
 if not ms:return-MT+pl
 od(B,ms,tm,pl);bs=-10*MT;bm=ms[0];a=al;z=1
 for m in ms:
  f=do(B,m)
  if z:sc=-sr(B,1-sd,dp-1,-be,-a,pl+1,0 if m[1]else nc+1);z=0
  else:
   sc=-sr(B,1-sd,dp-1,-a-1,-a,pl+1,0 if m[1]else nc+1)
   if a<sc<be:sc=-sr(B,1-sd,dp-1,-be,-a,pl+1,0 if m[1]else nc+1)
  un(B,m,f)
  a=max(a,sc)
  if sc>bs:bs=sc;bm=m
  if a>=be:
   if not m[1]:
    k=KL.setdefault(pl,[])
    if m not in k:k.insert(0,m);del k[2:]
    HS[m]=HS.get(m,0)+dp*dp
   break
 if pl==0:RB=bm
 fl=2 if bs<=al else 1 if bs>=be else 0
 if len(TT)>1e5:TT.clear()
 TT[ky]=(dp,bs,fl,bm)
 return bs
def ps(pos):
 w=pos.split()
 return[".bBwW".index(c)for c in w[0]],0 if w[1]=="b"else 1,int(w[2])
def ch(pos,pl=0):
 global nd,CV,RB
 CV=(2e4,12e3,6e3)[(pl>=120)+(pl>=220)]
 B,sd,nc=ps(pos);TT.clear();KL.clear();HS.clear();ms=gn(B,sd)
 if len(ms)<=1:return"".join(N[s]for s in ms[0][0])if ms else None
 RB=ms[0];nd=0
 for dp in range(1,42):
  try:sr(B,sd,dp,-10*MT,10*MT,0,nc)
  except Ab:break
  if nd>CV:break
 return"".join(N[s]for s in RB[0])
def post(p,b):
 rq=urllib.request.Request(U+p,data=json.dumps(b).encode())
 with urllib.request.urlopen(rq)as rs:return json.load(rs)
def main():
 g0=None
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  if g["game"]!=g0:g0=g["game"]
  while g["status"]=="your_move":
   lg=g["legal_moves"]
   if len(lg)==1:mv=lg[0]
   else:
    try:cd=ch(g["position"],g["plies"])
    except Exception:cd=None
    mv=cd if cd in lg else lg[0]
   try:g=post("/move",{"game":g["game"],"move":mv})
   except Exception:g=post("/move",{"game":g["game"],"move":lg[0]})
main()
