import json,os,urllib.request as u
U=os.getenv('MAKEFUN_ENV_URL')
P=lambda p,d:json.load(u.urlopen(U+p,json.dumps(d).encode()))
R=[1,1,-1,-1];F=[-1,1,-1,1]
def T(q,d,k):
 a=(q>>2)+k*R[d];b=(q&3)*2+((q>>2)&1)+k*F[d];return a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1
S=[];J=[]
for q in range(32):
 for d in range(4):S+=[T(q,d,1)];J+=[T(q,d,2)]
MP=[0]*32;KP=[0]*32;NM=['abcdefgh'[(q&3)*2+((q>>2)&1)]+str((q>>2)+1) for q in range(32)]
for q in range(32):
 a=q>>2;b=(q&3)*2+(a&1);MP[q]=[0,0,2,4,7,11,16,0][a]+3*(1<a<6 and 1<b<6)-(b%7==0)+(a==0)*(0,8,4,8)[b//2];KP[q]=3*(min(b,7-b)+min(a,7-a))-6
M=100000;TT={};HI=[0]*2048;KI=[[0]*2 for _ in range(200)];N,L=[0],[0];MS=[[0]*64 for _ in range(200)];CS=[r[:]for r in MS]
X=Exception
def V(b,w,k):
 m=0;p=0
 for v,g in((b,1),(w,-1)):
  while v:
   l=v&-v;o=l.bit_length()-1;v^=l;q=31-o if g<0 else o
   i=k>>o&1;m+=(100,130)[i]*g;p+=(MP[q],KP[q])[i]*g
 t=m*(24-(b|w).bit_count())//96
 return m+p+t
def jm(st,q,kg,fi,la,oc,th,tk,cr,p,n):
 a=0
 for d in range(fi,la+1):
  l=J[q*4+d];y=S[q*4+d]
  if l<0 or oc>>l&1 or not th>>y&1:continue
  a=1;t=tk|(1<<y)
  if not kg and cr>>l&1:MS[p][n]=st|(l<<5)|1024;CS[p][n]=t;n+=1
  else:n=jm(st,l,kg,fi,la,oc^(1<<y),th^(1<<y),t,cr,p,n)
 if not a and tk:MS[p][n]=st|(q<<5);CS[p][n]=tk;n+=1
 return n
def gn(b,w,k,s,p):
 u=(b,w)[s];t=(w,b)[s];o=b|w;c=(15<<28,15)[s];f=2*s;n=0;v=u
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l;g=k>>q&1;n=jm(q,q,g,0 if g else f,3 if g else f+1,o^l,t,0,c,p,n)
 if n:return n,1
 v=u
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l;g=k>>q&1
  for d in range(0 if g else f,4 if g else f+2):
   y=S[q*4+d]
   if y>=0 and not o>>y&1:MS[p][n]=q|(y<<5)|(1024 if not g and c>>y&1 else 0);CS[p][n]=0;n+=1
 return n,0
def mk(b,w,k,s,mv,c):
 f=mv&31;t=mv>>5&31
 if s==0:b=(b^(1<<f))|(1<<t);w&=~c
 else:w=(w^(1<<f))|(1<<t);b&=~c
 z=k&~c
 if k>>f&1:z^=(1<<f)|(1<<t)
 elif mv>>10&1:z|=1<<t
 return b,w,z
def sr(b,w,k,s,d,a,e,q,p):
 N[0]+=1
 if N[0]>L[0]:raise X
 if q>=40:return 0
 n,cp=gn(b,w,k,s,p)
 if not n:return -M+p
 if d<=0 and not cp:return V(b,w,k)*(1,-1)[s]
 d*=d>0
 y=b|(w<<32)|(k<<64)|(s<<96)|(q<<97);o=TT.get(y);tm=tc=-1
 if o:
  if o[0]>=d:
   z=o[1]-(p if o[1]>90000 else -p if o[1]<-90000 else 0)
   if o[2]==1 or o[2]==2 and z>=e or o[2]==3 and z<=a:return z
  tm=o[3];tc=o[4]
 ho=s<<10
 o=sorted(zip(MS[p][:n],CS[p][:n]),key=lambda z:1<<28 if z[0]==tm and z[1]==tc else (1<<27)+z[1].bit_count()*16 if z[1] else 1<<26 if z[0]>>10&1 else 1<<25 if z[0]==KI[p][0] else HI[ho|(z[0]&1023)],reverse=True)
 be=-M-1;a0=a;bm,bc=o[0]
 for j,(mv,c) in enumerate(o):
  nb,nw,nk=mk(b,w,k,s,mv,c);nq=0 if c else q+1
  if j==0:z=-sr(nb,nw,nk,s^1,d-1,-e,-a,nq,p+1)
  else:
   z=-sr(nb,nw,nk,s^1,d-1,-a-1,-a,nq,p+1)
   if a<z<e:z=-sr(nb,nw,nk,s^1,d-1,-e,-a,nq,p+1)
  if z>be:be=z;bm=mv;bc=c
  if z>a:a=z
  if a>=e:
   if not c and not mv>>10&1:
    if KI[p][0]!=mv:KI[p][1]=KI[p][0];KI[p][0]=mv
    HI[ho|(mv&1023)]+=d*d+1
   break
 sv=be+(p if be>90000 else -p if be<-90000 else 0)
 TT[y]=(d,sv,3 if be<=a0 else 2 if be>=e else 1,bm,bc)
 return be
def rt(b,w,k,s,q):
 n,cp=gn(b,w,k,s,0)
 if n==1:return MS[0][0],CS[0][0]
 od=list(zip(MS[0][:n],CS[0][:n]))
 for d in range(1,65):
  L[0]=(8000,10**9)[d==1];N[0]=0;a=-M-1;sc=[]
  try:
   for mv,c in od:
    nb,nw,nk=mk(b,w,k,s,mv,c);z=-sr(nb,nw,nk,s^1,d-1,-M-1,-a,0 if c else q+1,1);sc.append((z>a,z,mv,c))
    if z>a:a=z
  except X:break
  sc.sort(reverse=True);od=[(x[2],x[3])for x in sc]
  if sc[0][1]>=99000:break
 return od[0]
def ch(po,lg):
 z=po.split();b=w=k=0
 for i,ch in enumerate(z[0]):
  if ch!='.':
   v=1<<i
   if ch in 'bB':b|=v
   else:w|=v
   if ch.isupper():k|=v
 s=z[1]!='b';mv,c=rt(b,w,k,s,int(z[2]));f=mv&31;t=mv>>5&31
 for m in lg:
  sq=[NM.index(m[i:i+2]) for i in range(0,len(m),2)]
  if sq[0]==f and sq[-1]==t:
   x=0
   for a,d in zip(sq,sq[1:]):
    if abs((a>>2)-(d>>2))==2:x|=1<<(((a>>2)+(d>>2))*2+((a&3)+(d&3)+(a&4)//2-1)//2)
   if x==c:return m
 return lg[0]
g={}
while g.get('status')!='done':
 g=P('/game',{})
 while g['status']=='your_move':
  g=P('/move',{'game':g['game'],'move':ch(g['position'],g['legal_moves'])})
