import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
S=[];J=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+r%2;s=[];t=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+b;s.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  x=r+2*a;y=f+2*b;t.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
 S.append(s);J.append(t)
JB=[tuple((J[q][d],S[q][d])for d in(0,1)if J[q][d]>=0)for q in range(32)]
JW=[tuple((J[q][d],S[q][d])for d in(2,3)if J[q][d]>=0)for q in range(32)]
JK=[tuple((J[q][d],S[q][d])for d in range(4)if J[q][d]>=0)for q in range(32)]
SB=[tuple(S[q][d]for d in(0,1)if S[q][d]>=0)for q in range(32)]
SW=[tuple(S[q][d]for d in(2,3)if S[q][d]>=0)for q in range(32)]
SK=[tuple(S[q][d]for d in range(4)if S[q][d]>=0)for q in range(32)]
A=(0,0,2,4,7,11,16,0)
M=[];N=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+r%2
 M.append(A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0))
 N.append(3*(min(f,7-f)+min(r,7-r))-6)
BM=[100+x for x in M];BK=[130+x for x in N]
WM=[100+M[31-q]for q in range(32)];WK=[130+N[31-q]for q in range(32)]
MA=100000;CL=1<<30
TT={};KL={};HI=[0]*2048
def jp(sq,kg,kd,oc,th,tk,st,out,ch):
 D=(JB,JW,JK)[kd][sq];aj=False
 for ld,md in D:
  if oc>>ld&1 or not th>>md&1:continue
  aj=True;t=tk|1<<md;cw=(not kg)and((ld>=28)if ch else ld<4)
  if cw:
   v=st|ld<<5|t<<10|1<<42
   if v not in out:out.append(v)
  else:jp(ld,kg,kd,oc&~(1<<md),th&~(1<<md),t,st,out,ch)
 if tk and not aj:
  v=st|sq<<5|tk<<10
  if v not in out:out.append(v)
def gm(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W;ch=sd==0;jp_=[];sp=[];m=us
 while m:
  l=m&-m;sq=l.bit_length()-1;m^=l;kg=K>>sq&1
  if kg:D,ss,kd=JK[sq],SK[sq],2
  elif sd==0:D,ss,kd=JB[sq],SB[sq],0
  else:D,ss,kd=JW[sq],SW[sq],1
  jd=False
  for ld,md in D:
   if oc>>ld&1 or not th>>md&1:continue
   jd=True;t=1<<md;cw=(not kg)and((ld>=28)if ch else ld<4)
   if cw:
    v=sq|ld<<5|t<<10|1<<42
    if v not in jp_:jp_.append(v)
   else:jp(ld,kg,kd,oc&~(1<<md),th&~(1<<md),t,sq,jp_,ch)
  if not jd:
   for to in ss:
    if not oc>>to&1:sp.append(sq|to<<5)
 return jp_ if jp_ else sp
def ev(B,W,K,sd):
 a=0;p=0;m=B&~K
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;a+=100;p+=BM[q]
 m=B&K
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;a+=130;p+=BK[q]
 m=W&~K
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;a-=100;p-=WM[q]
 m=W&K
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;a-=130;p-=WK[q]
 n=(B|W).bit_count();t=a*(24-n);t=t//96 if t>=0 else -(-t//96);s=a+p+t
 return s if sd==0 else -s
ND=[0];AB=[False];BU=[0]
def nm(B,W,K,sd,qu,gp,dp,al,be,pl):
 ND[0]+=1
 if BU[0] and ND[0]>=BU[0]:AB[0]=True;return 0
 if qu>=40:return 0
 mv=gm(B,W,K,sd)
 if not mv:return -MA+pl
 if gp>=400:return 0
 cp=mv[0]>>10!=0
 if pl>=128 or(dp<=0 and not cp):return ev(B,W,K,sd)
 if dp<0:dp=0
 lf=400-gp;ky=(B,W,K,sd,qu,lf if lf<=128 else -1);en=TT.get(ky);tm=-1
 if en:
  tm=en[3]
  if en[0]>=dp:
   sc=en[1];s=sc-pl if sc>MA-128 else sc+pl if sc<-MA+128 else sc
   if en[2]==1 or(en[2]==2 and s>=be)or(en[2]==3 and s<=al):return s
 kl=KL.get(pl);k0=kl[0]if kl else -1;k1=kl[1]if kl else -1;ks=[]
 for v in mv:
  fr=v&31;to=v>>5&31;cp=v>>10&0xFFFFFFFF
  if v==tm:s=6*CL
  elif cp:s=5*CL+(cp.bit_count()*4+(cp&K).bit_count())*2+(v>>42&1)
  elif v>>42&1:s=4*CL
  elif v==k0:s=3*CL+1
  elif v==k1:s=3*CL
  else:
   s=HI[sd*1024+(fr|to<<5)]
   if s>=CL:s=CL-1
  ks.append(-s)
 mv=[v for _,v in sorted(zip(ks,mv))];a0=al;be2=-MA-1;bvm=mv[0]
 for v in mv:
  fr=v&31;to=v>>5&31;cp=v>>10&0xFFFFFFFF;cw=v>>42&1
  if sd==0:B2=(B^1<<fr)|1<<to;W2=W&~cp
  else:W2=(W^1<<fr)|1<<to;B2=B&~cp
  K2=K&~cp
  if K>>fr&1:K2=K2^1<<fr|1<<to
  elif cw:K2|=1<<to
  sc=-nm(B2,W2,K2,sd^1,0 if cp else qu+1,gp+1,dp-1,-be,-al,pl+1)
  if AB[0]:return 0
  if sc>be2:be2=sc;bvm=v
  if sc>al:al=sc
  if al>=be:
   if not cp and not cw:
    if k0!=v:KL[pl]=(v,k0)
    HI[sd*1024+(fr|to<<5)]+=dp*dp+1
   break
 st=be2+pl if be2>MA-128 else be2-pl if be2<-MA+128 else be2
 TT[ky]=(dp,st,3 if be2<=a0 else 2 if be2>=be else 1,bvm)
 return be2
def mk(B,W,K,sd,v):
 fr=v&31;to=v>>5&31;cp=v>>10&0xFFFFFFFF;cw=v>>42&1
 if sd==0:B2=(B^1<<fr)|1<<to;W2=W&~cp
 else:W2=(W^1<<fr)|1<<to;B2=B&~cp
 K2=K&~cp
 if K>>fr&1:K2=K2^1<<fr|1<<to
 elif cw:K2|=1<<to
 return B2,W2,K2
def sr(B,W,K,sd,qu,gp,nb):
 mv=gm(B,W,K,sd)
 if len(mv)==1:return mv[0]
 od=[(v,0)for v in mv];be=mv[0];d=1
 while d<=64:
  ND[0]=0;AB[0]=False;BU[0]=nb if d>1 else 0;al=-MA-1;sc2=[];ok=True
  for v,_ in od:
   B2,W2,K2=mk(B,W,K,sd,v);cp=v>>10&0xFFFFFFFF
   s=-nm(B2,W2,K2,sd^1,0 if cp else qu+1,gp+1,d-1,-MA-1,-al,1)
   if AB[0]:ok=False;break
   sc2.append((s,v))
   if s>al:al=s
  if not ok:break
  sc2.sort(key=lambda x:-x[0]);od=[(v,s)for s,v in sc2];be=od[0][0]
  if od[0][1]>=MA-128:break
  d+=1
 return be
def pf(B,W,K,sd,fr,to,cp):
 if cp==0:return(fr,to)
 th=W if sd==0 else B;ch=sd==0
 def df(sq,kg,oc,th,tk,pa):
  if sq==to and tk==cp:return pa
  for ld,md in((JB,JW,JK)[2 if kg else sd][sq]):
   if oc>>ld&1 or not th>>md&1 or not cp>>md&1:continue
   if(not kg)and((ld>=28)if ch else ld<4):
    if ld==to and tk|1<<md==cp:return pa+(ld,)
    continue
   r=df(ld,kg,oc&~(1<<md),th&~(1<<md),tk|1<<md,pa+(ld,))
   if r is not None:return r
  return None
 kg=K>>fr&1==1;oc=(B|W)&~(1<<fr)
 r=df(fr,kg,oc,th,0,(fr,))
 if r is None:raise ValueError("no path")
 return r
def ps(po):
 b,s,q=po.split();B=W=K=0
 for i,ch in enumerate(b):
  if ch=='.':continue
  if ch in'bB':B|=1<<i
  else:W|=1<<i
  if ch in'BW':K|=1<<i
 return B,W,K,0 if s=='b' else 1,int(q)
F="abcdefgh"
def sn(sq):
 r=sq>>2;f=(sq&3)*2+r%2;return F[f]+str(r+1)
def pt(p):return"".join(sn(s)for s in p)
def po(pa,bd):
 r=u.Request(U+pa,data=json.dumps(bd).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except Exception as e:
  sys.exit(str(e))
while True:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,sd,qu=ps(g["position"])
  v=sr(B,W,K,sd,qu,g["plies"],8000)
  pa=pf(B,W,K,sd,v&31,v>>5&31,v>>10&0xFFFFFFFF)
  g=po("/move",{"game":g["game"],"move":pt(pa)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
