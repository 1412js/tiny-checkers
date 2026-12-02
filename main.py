import os,json
import urllib.request as U
def post(p,d):
 u=os.environ['MAKEFUN_ENV_URL'].rstrip('/')+p
 return json.load(U.urlopen(U.Request(u,json.dumps(d).encode(),{'Content-Type':'application/json'})))
D4=((1,-1),(1,1),(-1,-1),(-1,1));B2=D4[:2];W2=D4[2:]
INF=10**7;MATE=10**6;N=0;TT={}
def caps(b,s):
 r=[]
 for i in range(64):
  p=b[i]
  if p and (p>0)==(s==1):
   y,x=divmod(i,8);ds=D4 if abs(p)==2 else (B2 if s==1 else W2)
   def f(y,x,pa):
    e=0
    for dr,dc in ds:
     qy=y+dr;qx=x+dc;ly=y+2*dr;lx=x+2*dc
     if 0<=ly<8 and 0<=lx<8:
      q=b[qy*8+qx]
      if q and (q>0)!=(p>0) and not b[ly*8+lx]:
       b[qy*8+qx]=0;e=1;f(ly,lx,pa+[(ly,lx)]);b[qy*8+qx]=q
    if not e and len(pa)>1:r.append(pa)
   f(y,x,[(y,x)])
 return r
def steps(b,s):
 r=[]
 for i in range(64):
  p=b[i]
  if p and (p>0)==(s==1):
   y,x=divmod(i,8);ds=D4 if abs(p)==2 else (B2 if s==1 else W2)
   for dr,dc in ds:
    a=y+dr;c=x+dc
    if 0<=a<8 and 0<=c<8 and not b[a*8+c]:r.append([(y,x),(a,c)])
 return r
def gen(b,s):
 c=caps(b,s)
 return c or steps(b,s)
def ms(pa):return ''.join('abcdefgh'[c]+str(y+1) for y,c in pa)
def ap(b,pa):
 n=b[:];p=n[pa[0][0]*8+pa[0][1]]
 for (a,c),(d,e) in zip(pa,pa[1:]):
  if abs(a-d)==2:n[((a+d)//2)*8+(c+e)//2]=0
 y,x=pa[-1];n[pa[0][0]*8+pa[0][1]]=0
 if abs(p)==1:
  if p==1 and y==7:p=2
  elif p==-1 and y==0:p=-2
 n[y*8+x]=p
 return n
def sm(b,pa):
 p=b[pa[0][0]*8+pa[0][1]];nj=kc=pr=0
 for (a,c),(d,e) in zip(pa,pa[1:]):
  if abs(a-d)==2:
   nj+=1;kc+=abs(b[((a+d)//2)*8+(c+e)//2])==2
 if abs(p)==1 and (p==1 and pa[-1][0]==7 or p==-1 and pa[-1][0]==0):pr=1
 return nj,kc,pr
def ev(b,s):
 m=q=t=0
 for i in range(64):
  p=b[i]
  if p:
   t+=1;y,x=divmod(i,8);g=1 if p>0 else -1
   if abs(p)==2:m+=g*300;q+=g*4*(min(y,7-y)+min(x,7-x))
   else:
    m+=g*100;v=7*y if g==1 else 7*(7-y)
    if x in(3,4) and y in(3,4):v+=6
    if (g==1 and y==0) or (g==-1 and y==7):v+=5
    q+=g*v
 sc=m*(1+(24-t)/48)+q
 return sc*s
def nm(b,s,d,a,be,qd=0):
 global N
 N+=1
 if N>=5000:return ev(b,s)
 c=caps(b,s);mo=c or steps(b,s)
 if not mo:return -MATE+qd
 if d<=0:
  if c and qd<12:
   z=-INF
   for m in sorted(mo,key=lambda x:sm(b,x),reverse=True):
    v=-nm(ap(b,m),-s,0,-be,-a,qd+1)
    if v>z:z=v
    if z>a:a=z
    if a>=be:break
   return z
  return ev(b,s)
 k=(tuple(b),s,d)
 if k in TT:return TT[k]
 a0=a;z=-INF
 for m in sorted(mo,key=lambda x:sm(b,x),reverse=True):
  v=-nm(ap(b,m),-s,d-1,-be,-a)
  if v>z:z=v
  if z>a:a=z
  if a>=be:break
 if a0<z<be:TT[k]=z
 return z
def ch(b,s,legal):
 global N,TT
 s=1 if s=='b' else -1
 ours=[m for m in gen(b,s) if ms(m) in legal]
 if not ours:return legal[0]
 order={v:i for i,v in enumerate(legal)}
 best=ours[0];N=0;TT={}
 for d in range(1,32):
  sc=[];ok=1
  for m in ours:
   v=-nm(ap(b,m),-s,d-1,-INF,INF);sc.append((v,m))
   if N>=5000:ok=0;break
  if not ok:break
  sc.sort(key=lambda x:(-x[0],order[ms(x[1])]));best=sc[0][1]
  if abs(sc[0][0])>=MATE-100 or N>=5000:break
 return ms(best)
def main():
 a=post('/game',{})
 while a.get('status')!='done':
  if a.get('status')=='over':a=post('/game',{});continue
  p=a['position'].split();b=[0]*64
  for i,c in enumerate(p[0]):
   if c!='.':b[(i//4)*8+(i%4)*2+(i//4)%2]={'b':1,'B':2,'w':-1,'W':-2}[c]
  a=post('/move',{'game':a['game'],'move':ch(b,p[1],a['legal_moves'])})
if __name__=='__main__':main()
