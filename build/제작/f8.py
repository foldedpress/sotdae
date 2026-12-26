"""8 솟대체(초고층). 폭은 전각의 절반 안팎이고 키는 전각을 꽉 채운다.

규칙 다섯
1. 줄    가로획이 놓일 자리는 허리선(아래에서 36.5%), 바닥, 꼭대기뿐이다. 보, 곁줄기, 받침의 윗줄이 허리선에 온다. 로마자의 허리와 붙임표도 같은 선이다. 홀자의 곁줄기가 허리선에 서면 ㅌㅋ의 가운데 획은 한 계단(TA) 위로 비켜, 줄 하나가 더 있는 것이 작은 크기에서도 보인다.
2. 갈래  세로 줄기는 위로 길게 뻗고 갈라지는 일은 허리에서만 한다. ㅅ은 한 줄기로 내려오다 두 다리로, ㅊㅎ은 장대가 하늘까지 선다. 로마자의 A V W M X Y K N도 빗금 대신 이 갈래로 그린다.
3. 어깨  꺾이는 곳의 반지름은 하나다(RS). 좁으면 폭의 절반까지만 줄인다. ㄸ만 팔이 괄호로 보이지 않게 바깥을 더 죄고, 안쪽에는 제 호를 따로 준다. 갈래의 바깥 호와 안쪽 호는 중심이 같고, 곧은 토막과 만나는 곳은 휘는 정도를 서서히 푼다.
4. 뿌리  곁줄기와 짧은 기둥은 뿌리 위쪽이 목의 호(BR)로 흘러 붙는다. 턱처럼 보일 만큼 작아지면 곧게 끊는다. ㅓ의 곁줄기는 닿자와의 틈(GI)을 지키는 데까지, 길어도 ㅏ의 곁줄기만큼(BL) 뻗는다. ㅕㅖ의 두 끝이 12보다 적게 어긋나면 짧은 쪽에 맞춘다. ㅗㅛ의 꼭대기도 닿자에 작은 목(NK)으로 붙고, ㅅㅈㅊ이 다리로 덮는 기둥과 홀로 선 홀자에는 두지 않는다. 뇨 됴 툐는 닿자의 왼 기둥이 그대로 ㅛ의 왼 기둥이 되어 바닥까지 곧게 선다. ㅍ의 기둥은 겉을 턱 길이만큼 꽉 채워 둥글리고 속은 곧게 둔다.
5. 너비  335에서 497까지 짜임에 따라 옮긴다. 속이 가장 많이 비는 니 디만 316까지 좁히고, 세로획이 많은 ㅔㅖ만 511까지 넓힌다. 세로획 수로 먼저 잡고, 먹의 짙기를 재어 너비와 굵기로 나눠 맞춘다. 글자 속 흰 틈에는 한도(CC, CT, GI, CE)를 두어, 글자 바깥의 틈보다 눈에 띄게 넓어져 낱말이 엉뚱하게 묶이는 일을 막는다."""
from core import *
from han import *
EN,KO,WT='Sotdae','솟대체',500
WIDTH=2
DROP=36      # 로마자와 숫자를 한글보다 내리는 몫. 바닥 0에 그린 뒤 한꺼번에 내려, 한글과 위아래 빈 곳이 같다
CAP,XH,SB,SP,OPT=800-DROP,600-DROP,34,150,.2      # 내린 뒤의 대문자 높이와 소문자 높이, 곧은 옆의 여백, 낱말 사이
def ink(p):
    """먹의 넓이"""
    return abs(sum(a[0]*b[1]-b[0]*a[1] for c in p.contours for f in [flatten(c)] for a,b in zip(f,f[1:]+f[:1])))/2
def rp(q,k=K):
    """가로세로로만 꺾이는 닫힌 모양. 점은 (x,y[,rx,ry]): 가로 변을 rx, 세로 변을 ry만큼 덜어 굴린다"""
    n=len(q); q=[(*a[:2],a[2],a[3]) if len(a)>2 else (*a,0,0) for a in q]; sg=lambda d:(d>0)-(d<0)
    r=[[a[2],a[3]] for a in q]
    for i in range(n):      # 이웃한 두 모서리가 변보다 길면 나눠 줄인다
        a,b=q[i],q[(i+1)%n]; j=(i+1)%n; m=0 if abs(a[1]-b[1])<.01 else 1; L=abs(a[m]-b[m]); z=r[i][m]+r[j][m]
        if z>L>0: r[i][m]*=L/z; r[j][m]*=L/z
    p=Path(); P=p.getPen()
    for i,(x,y,_,_) in enumerate(q):
        a,b=q[i-1],q[(i+1)%n]; rx,ry=r[i]; go=P.lineTo if i else P.moveTo
        if rx<1 or ry<1: go((x,y)); continue
        if abs(a[0]-x)<.01: A,B=(0,sg(a[1]-y)*ry),(sg(b[0]-x)*rx,0)
        else: A,B=(sg(a[0]-x)*rx,0),(0,sg(b[1]-y)*ry)
        go((x+A[0],y+A[1])); P.curveTo((x+A[0]*(1-k),y+A[1]*(1-k)),(x+B[0]*(1-k),y+B[1]*(1-k)),(x+B[0],y+B[1]))
    P.closePath(); return p
class Tower(Han):
    X0,Y0,W,H=27,-124,356,968; ADV=410
    tv,th=74,62; slit=28; tone=0,1,1      # 짙기는 여기서 스스로 맞춘다(syl)
    GM,GW,GF=.480,.45,.62  # 목표 짙기, 너비로 맞추는 세기, 굵기로 맞추는 세기
    NW,WW=335,497          # 가장 좁은 너비와 가장 넓은 너비(온 칸)
    ND,CD=316,112          # 니 디의 너비와, 두 기둥 사이의 흰 자리. 속이 가장 많이 비는 두 글자만 더 좁힌다
    DW,FW=(-34,34),(.92,1.12)      # 짙기를 맞추려고 너비와 굵기를 옮기는 한도
    ws=.365                # 허리선의 자리(아래에서 잰 몫)
    RS=150                 # 어깨 반지름(바깥)
    BR=76                  # 가지 뿌리의 호. 갈래의 안쪽 반지름과 같다
    SL=math.radians(58)    # 갈래가 가장 눕는 각
    LS=44                  # 목의 호와 어깨 사이 곧은 토막의 아랫한도
    EL=1.15                # 좁거나 낮은 자리에서 어깨가 타원으로 늘어나는 한도
    U0,PW=40,1.1           # 흰 틈의 기준과, 틈이 줄 때 세로획이 함께 가늘어지는 세기
    TW,TO=52,26            # ㅏ 기둥 오른쪽에 남기는 자리와, 곁줄기가 몸 밖으로 더 나가는 길이
    OE=1.22                # 고리의 어깨가 가로로 늘어나는 한도
    OV=7                   # 둥근 고리가 위아래로 넘치는 만큼
    FR=1.6                 # 납작한 고리에서 옆 굵기를 줄이는 세기
    LT=1.22                # 받침 ㄹㅌ의 옆 굵기 한도(가로 굵기에 대한 배수)
    LH=.225                # 받침 ㄹㅌ의 가로 굵기 한도(받침 높이에 대한 몫)
    NK=26                  # ㅗ의 꼭대기가 닿자에 붙는 목의 호
    PU,PV=62,98            # 받침 있는 ㅜ와 ㅠ의 기둥 길이
    LN=12                  # 뇨 됴 툐의 왼 기둥을 안으로 들이는 몫. 밖으로 나온 바닥 막대가 부스러기가 아니라 받침으로 보이게. 너비도 그만큼 더 준다
    PD=58,84               # ㅛㅠ의 두 기둥 사이(받침 없을 때, 있을 때)
    LL=154                 # 받침 없는 ㅑㅕ의 두 곁줄기 사이
    BL=78                  # ㅓ의 곁줄기가 가장 길 때. ㅏ의 곁줄기와 같다. 닿자와의 틈 GI를 지키는 데까지만 뻗는다
    TA=94                  # ㅌㅋ의 가운데 획을 홀자의 곁줄기보다 올리는 높이
    GU=38                  # 받침 없는 ㅡ 위의 틈
    WD=36                  # 받침 있는 ㅝㅞ에서 기둥이 곁줄기 아래로 더 내려오는 길이
    # 닿자마다 (세로획 수, 속 틈의 몫, 기둥과의 사이 몫, 사이의 윗한도)
    ROW={'ㄱ':(1,1.2,.9,46),'ㅋ':(1,1.2,.9,46),'ㄴ':(1,1.6,.6,28),'ㄷ':(1,1.6,.6,28),'ㅌ':(1,1.6,.6,28),'ㄹ':(2,1.15,.72,42),'ㅁ':(2,1.3,.78,46),'ㅂ':(2,1.3,.78,46),'ㅇ':(2,1.3,.78,46),'ㅎ':(2,1.3,.78,46),'ㅍ':(2,2.35,.6,28),
         'ㅅ':(2,1.1,.72,42),'ㅈ':(2,1.1,.75,42),'ㅊ':(2,1.1,.75,42),'ㄲ':(2,2.7,.8,46),'ㄸ':(2,2.7,.6,28),'ㅃ':(3,1.9,.75,40),'ㅆ':(3,1.9,.72,40),'ㅉ':(3,1.9,.75,40)}
    # 흰 틈의 윗한도. CC: 닿자 속(홑기둥 1, ㅐ 2, ㅓ 3, ㅔ 4), CT: ㅓ의 곁줄기, GI: 닿자와 ㅓ의 곁줄기 사이, CE: ㅐ의 두 기둥 사이. 글자 안의 틈이 글자 바깥의 틈보다 눈에 띄게 넓어지면 낱말이 엉뚱하게 묶여 읽힌다
    CT,GI,CE=62,28,58
    CU=dict.fromkeys('ㅅㅈㅊ',50)|{'ㅍ':42,'ㄹ':50}      # 허리에서 옆이 물러나 곁줄기가 절로 더 들어가는 닿자는 자리를 덜 준다
    TK=12                  # 탄 칸처럼 ㅏ 옆 ㅌㅋ에 받침이 오면 너비를 더 주는 몫. 짧아진 가운데 획이 줄로 보이게
    CV_=1.3                # ㅓ의 곁줄기가 차지하는 틈의 몫
    WE=511                 # ㅔㅖ가 있는 글자의 가장 넓은 너비
    LF,LD=150,50           # 받침 있을 때 ㅑㅕ의 두 곁줄기 사이와, 아래 곁줄기를 ㅓ의 자리보다 내리는 몫
    CC={**{(c,k):v for c in 'ㅁㅂㅇㅎㄹㅅㅈㅊ' for k,v in(('1',100),('2',82),('3',87),('4',82))},**{(c,k):v for c in 'ㄴㄷㅌ' for k,v in(('1',150),('2',68),('3',150),('4',68))},('ㄹ','3'):46}
    HALF={'ㄱ':(1,.95),'ㄴ':(1,1.05),'ㄹ':(2,.85),'ㅁ':(2,1.1),'ㅂ':(2,1.1),'ㅅ':(2,1.05),'ㅈ':(2,1.05),'ㅎ':(2,1.1),'ㅌ':(1,1.2),'ㅍ':(2,1.5)}      # 겹받침 반쪽
    # ───── 획
    def O(s,q,t,h):
        """가로세로로만 꺾이는 획. 점은 중심선 (x,y[,rx,ry[,ix,iy]]). rx, ry는 바깥 어깨이고 안쪽은 굵기만큼 뺀 타원. ix, iy를 적으면 안쪽은 그대로 쓴다"""
        n=len(q); d=[]
        for a,b in zip(q,q[1:]): dx,dy=b[0]-a[0],b[1]-a[1]; d.append((0,1 if dy>0 else -1) if abs(dy)>abs(dx) else (1 if dx>0 else -1,0))
        A=[];B=[]
        for i,p in enumerate(q):
            x,y=p[:2]
            if i in(0,n-1): dx,dy=d[0 if i==0 else -1]; w=t/2 if dx==0 else h/2; A.append((x-dy*w,y+dx*w)); B.append((x+dy*w,y-dx*w)); continue
            e,f=d[i-1],d[i]; V=e if e[0]==0 else f; Z=e if e[1]==0 else f; ox,oy=-V[1]*t/2,Z[0]*h/2; left=e[0]*f[1]-e[1]*f[0]>0; out=p[2:4] if len(p)>2 else (0,0); inn=(max(0,out[0]-t),max(0,out[1]-h)); inn=p[4:6] if len(p)>4 else (inn[0],min(inn[1],max(inn[0]*1.5,14)))
            A.append((x+ox,y+oy,*(inn if left else out))); B.append((x-ox,y-oy,*(out if left else inn)))
        return rp(A+B[::-1])
    def sh(s,a,b): x,y=min(s.RS,a),min(s.RS,b); return min(x,y*s.EL),min(y,x*s.EL)      # 어깨: 자리가 좁거나 낮으면 함께 줄인다
    # 갈래. 줄기의 옆은 목의 호(반지름 BR)로 벌어져 곧은 토막을 지나 어깨(바깥 RS, 안쪽 RS-굵기, 중심은 하나)로 넘어가고, 가랑이는 안쪽 호에서 그대로 곧게 뻗어 뾰족하게 만난다
    def geo(s,x0,x1,y0,y1,yw,t,hm,n=1,leg=.5):
        """갈래의 치수. d: 줄기와 다리 사이, a: 다리가 기운 각, e: 곧은 토막, yt: 줄기가 끝나는 높이, yb: 다리가 곧아지는 높이. 높이가 hm을 넘으면 두 반지름을 함께 줄인다"""
        d=(x1-x0-t)/(2*n)
        def go(k):
            R,N=max(s.RS*k,t+8),s.BR*k; lo,hi=0,s.SL
            for _ in range(36):
                a=(lo+hi)/2
                if (R+N)*(1-math.cos(a))+s.LS*k*math.sin(a)<d: lo=a
                else: hi=a
            a=lo; e=(d-(R+N)*(1-math.cos(a)))/math.sin(a); return R,N,a,e,(R+N)*math.sin(a)+e*math.cos(a)
        q=go(1)
        if q[4]>hm:
            lo,hi=.15,1
            for _ in range(24):
                m=(lo+hi)/2
                if go(m)[4]>hm: hi=m
                else: lo=m
            q=go(lo)
        R,N,a,e,Z=q; yb=y0+(y1-y0-Z)*leg if yw is None else max(y0+26,yw-Z/2); return dict(d=d,R=R,N=N,a=a,e=e,yb=yb,yt=yb+Z,t=t)
    LM,RO=1.2,.13          # 갈래의 굽이가 원보다 길어지는 배수와, 손잡이가 길어지는 몫
    def wend(s,G,up=1e9,dn=1e9):
        """갈래의 한쪽 다리. 축은 (0,yt)에서 (d,yb)로 간다. 오른쪽 옆과 왼쪽 옆을 위에서 아래로 돌려준다. 굽이의 시작과 끝은 천천히, 가운데는 조금 더 휜다. up, dn: 굽이가 위아래로 더 나갈 수 있는 높이"""
        d,R,N,a,yb,yt,t=(G[k] for k in('d','R','N','a','yb','yt','t')); q=t/2; h=a/2; T=math.tan(h); u=(math.sin(a),-math.cos(a)); ra=4/3*math.tan(a/4)/T+s.RO; E=G['e']*.42
        def bend(c,z,w):      # c: 두 직선이 만나는 곳, z: 축의 접선 길이, w: 볼록한 쪽(+)이나 오목한 쪽(-)으로 떨어진 거리
            D=z*(4-3*ra)/4*math.sin(h)+w/math.cos(h)-w; L=z+w*T; k=max(.35,min(.98,(4-4*D/(L*math.sin(h)))/3)); return L,k
        z1=(N+q)*T; z2=(R-q)*T; c1=yt-z1; c2=yb+z2; z1+=min(z1*(s.LM-1),up,E); z2+=min(z2*(s.LM-1),dn,E); out=[]
        for v in(1,-1):
            A=(v*q,c1+v*q*T); B=(d+v*q,c2+v*q*T); L,k=bend(A,z1,-v*q); M,m=bend(B,z2,v*q); P=(A[0],A[1]+L); Q=add(A,u,L); X=add(B,u,-M); Y=(B[0],B[1]-M)
            out.append([(P,(A[0],A[1]+L*(1-k)),add(A,u,L*(1-k)),Q),(Q,X),(X,add(B,u,-M*(1-m)),(B[0],B[1]-M*(1-m)),Y)])
        return out
    def snip(s,S,x):
        """왼쪽에서 오른쪽으로 가는 토막들을 세로줄 x에서 자른다: (왼쪽, 오른쪽)"""
        a,b=[],[]
        for z in S:
            if z[-1][0]<=x+1e-6: a.append(z); continue
            if z[0][0]>=x-1e-6: b.append(z); continue
            if len(z)==2: k=(x-z[0][0])/(z[1][0]-z[0][0]); m=(x,z[0][1]+(z[1][1]-z[0][1])*k); a.append((z[0],m)); b.append((m,z[1])); continue
            lo,hi=0,1; f=lambda k:sum(c*p[0] for c,p in zip(((1-k)**3,3*k*(1-k)**2,3*k*k*(1-k),k**3),z))
            for _ in range(40):
                k=(lo+hi)/2
                if f(k)<x: lo=k
                else: hi=k
            l=lambda p,q:(p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k); p0,p1,p2,p3=z; u,v,w=l(p0,p1),l(p1,p2),l(p2,p3); i,j=l(u,v),l(v,w); m=l(i,j); a.append((p0,u,i,m)); b.append((m,j,w,p3))
        return a,b
    def vault(s,G,u):
        """줄기 축에서 u만큼 떨어진 곳의 가랑이 높이"""
        a,b=s.snip(s.wend(G)[1],u); return a[-1][-1][1] if a else b[0][0][1]
    def fork(s,x0,y0,x1,y1,yw,t,hm,n=1,ym=None,leg=.5):
        """줄기 n개가 다리 n+1개로 갈라지는 한 줄 윤곽. ym: 가운데 다리의 끝"""
        G=s.geo(x0,x1,y0,y1,yw,t,hm,n,leg); d,yb,yt=G['d'],G['yb'],G['yt']; q=t/2; S,I=s.wend(G,y1-yt-2,yb-y0-2)
        V=s.snip(S,d)[0]; m=I[1][0]; U=back(s.snip([((min(-1,m[0]),m[1]+(m[0]-min(-1,m[0]))/math.tan(G['a'])),I[1][1]),I[2]],0)[1])      # V: 두 줄기 사이 골, U: 가랑이. 가랑이 끝은 곧게 뻗어 뾰족하게 만난다
        at=lambda c,m,P: [tuple((c+m*x,y) for x,y in z) for z in P]; C=[x0+q+d*(2*i+1) for i in range(n)]; w=[]
        for i,c in enumerate(C): w+=[((c-q,y1),(c+q,y1))]+(at(c,1,V)+back(at(C[i+1],-1,V)) if i<n-1 else at(c,1,S))
        w+=[((x1,y0),(x1-t,y0))]
        for i in range(n-1,-1,-1): c=C[i]; e=y0 if i==0 or ym is None else ym; w+=at(c,1,U)+back(at(c,-1,U))+[((c-d+q,e),(c-d-q,e))]
        w+=back(at(C[0],-1,S)); L=[]; P=None
        for z in w:
            if P is None or math.dist(P,z[0])>.01: L.append(z[0])
            L.append(z[1] if len(z)==2 else ('C',*z[1:])); P=z[-1]
        return [shape(*L)]
    def limb(s,x0,x1,y,h,lim=1e9):
        """기둥 x0에서 x1로 뻗는 가지. 뿌리 위쪽이 호로 흘러내린다"""
        q=1 if x1>x0 else -1; r=min(s.BR,abs(x1-x0)*.8,lim); a,b=y-h/2,y+h/2; o=x0-q*2
        if r<4: return rect(min(o,x1),a,max(o,x1),b)
        return shape((o,a),(x1,a),(x1,b),(x0+q*r,b),('C',(x0+q*r*(1-K),b),(x0,b+r*(1-K)),(x0,b+r)),(o,b+r))
    def post(s,x,y0,y1,t,la=1e9,lb=1e9,hm=.8,va=1e9,vb=1e9):
        """보 y0에서 y1로 뻗는 짧은 기둥. 뿌리 양쪽이 호로 벌어진다. la, lb: 왼쪽과 오른쪽 호의 윗한도, va, vb: 그 호의 높이 한도(위의 목과 접선으로 만나게)"""
        q=1 if y1>y0 else -1; m=min(s.BR,abs(y1-y0)*hm); a,b=x-t/2,x+t/2; o=y0-q*2; u,w=max(0,min(m,la)),max(0,min(m,lb)); i,j=min(u,va),min(w,vb); c=[]
        c+=[(a-u,o),(a-u,y0),('C',(a-u*(1-K),y0),(a,y0+q*i*(1-K)),(a,y0+q*i))] if u>=4 else [(a,o)]
        c+=[(a,y1),(b,y1)]
        c+=[(b,y0+q*j),('C',(b,y0+q*j*(1-K)),(b+w*(1-K),y0),(b+w,y0)),(b+w,o)] if w>=4 else [(b,o)]
        return shape(*c)
    def neck(s,x,t,f,y1,m,sides=(1,-1),lo=-1e9,x0=-1e9,x1=1e9):
        """닿자 밑에 붙는 기둥의 목. f(x): 닿자 밑선의 높이, y1: 닿자 속으로 들어가는 높이, m: 벌어지는 너비. 기둥 옆에서 밑선까지 접선을 맞춰 잇는다. lo: 목이 내려갈 수 있는 바닥, x0과 x1: 닿자의 양 끝"""
        out=[]; m0=m
        for q in sides:
            a=x+q*t/2; m=min(m0,x1-a if q>0 else a-x0)
            while m>5:
                b=a+q*m; y=f(b); d=f(b+q*.5)-f(b-q*.5); i=y-d*m; L=min(m*math.hypot(1,d),i-lo)      # d: 밖으로 갈수록 밑선이 오르는 기울기. 어깨가 가파르면 목의 아래쪽을 짧게 한다
                if L>=8: break
                m*=.85
            else: continue
            g=math.pi/2-math.atan(d); k=4/3*math.tan(g/4)/math.tan(g/2); o=a-q*t*.6; e=max(y1,y+4)
            out.append(shape((o,i-L),(a,i-L),('C',(a,i-L+L*k),(b-q*m*k,y-d*m*k),(b,y)),(b,e),(o,e)))
        return out
    def sole(s,j,x0,x1,y0,S,o=0):
        """닿자 밑선의 높이를 돌려주는 함수. S: 어깨의 너비와 높이"""
        a,b=S; n=lambda z:y0-o+b*(1-math.sqrt(max(0,1-min(1,z)**2)))
        if j in 'ㅇㅎ': return lambda x:n(max(0,x0+a-x,x-x1+a)/a)
        if j in 'ㄴㄷㅌㄹ': return lambda x:n(max(0,x0+a-x)/a)
        return lambda x:y0
    def clear(s,J,y,h,g,x1):
        """기둥 x1에서 왼쪽으로 뻗는 가지(높이 y, 굵기 h)가 닿자 J와 g만큼 떨어지는 끝자리"""
        a,b=y-h/2,y+h/2; m=-1e9
        for c in (c for p in J for c in p.contours):
            f=flatten(c)
            for (u,v),(z,w) in zip(f,f[1:]+f[:1]):
                n=int(math.hypot(z-u,w-v)/4)+1
                for i in range(n):
                    X,Y=u+(z-u)*i/n,v+(w-v)*i/n; d=max(0,a-Y,Y-b)
                    if d<g and X<x1-20: m=max(m,X+math.sqrt(g*g-d*d))
        return m
    def cup(s,x0,x1,y,h,lim=1e9):
        """두 기둥 사이의 가로대. 위쪽 두 구석이 호로 오목하다"""
        r=min(s.BR,(x1-x0)/2,lim); a,b=y-h/2,y+h/2; e=2
        if r<4: return rect(x0-e,a,x1+e,b)
        return shape((x0-e,a),(x1+e,a),(x1+e,b+r),(x1,b+r),('C',(x1,b+r*(1-K)),(x1-r*(1-K),b),(x1-r,b)),(x0+r,b),('C',(x0+r*(1-K),b),(x0,b+r*(1-K)),(x0,b+r)),(x0-e,b+r))
    def eye(s,W,H,h,q=None):
        """ㅎ의 고리와 받침 사이: (받침의 바닥, 고리의 높이, 넘침)"""
        g=s.slit*.9; q=q or max(2*h+48,min(244,H*.455)); yb=min(q+g,H-h*1.5); o=s.swell(W,yb-g); return yb,yb-g+o,o
    def foot(s,j,W,H,w,h):
        """닿자 아래 어깨의 너비와 높이. w: 바닥에서 허리까지"""
        if j=='ㅎ': H=s.eye(W,H,h)[1]
        if j in 'ㅇㅎ': return s.oval(W,H)
        if j=='ㄹ': return s.sh(W/2,(w+h/2)/2)
        return s.sh(W*.8,H*(.5 if j in 'ㄷㅌ' else .6))
    def oval(s,w,H): b=min(s.RS+10,w/2,H/2); return min(w/2,b*s.OE),b      # 고리의 어깨
    def swell(s,w,H): return s.OV*max(0,1-(w-2*s.oval(w,H)[0])/90)      # 고리의 위아래에 곧은 토막이 길수록 덜 넘친다
    def ring(s,x0,y0,x1,y1,t,h):
        """고리. 너비가 높이보다 크면 옆 굵기를 가로 굵기 쪽으로 옮겨 속공간 끝이 둥글게 남는다"""
        w=x1-x0; t=h+(t-h)*max(0,1-max(0,w/(y1-y0)-1)*s.FR); A,B=s.oval(w,y1-y0); a,b=max(1,A-t),max(1,B-h); p=rp([(x0,y0,A,B),(x1,y0,A,B),(x1,y1,A,B),(x0,y1,A,B)]); q=rp([(x0+t,y0+h,a,b),(x0+t,y1-h,a,b),(x1-t,y1-h,a,b),(x1-t,y0+h,a,b)]); q.draw(p.getPen()); return p
    # ───── 닿자. b: 상자, t: 세로 굵기, h: 가로 굵기, w: 허리 높이, k: 덧붙는 조건
    def legs(s,W,t,h): z=min(t,W*.32); return z,min((W-2*z)*.25,h*.75)      # ㅍ의 기둥 굵기와 양끝에 남는 몫
    def ja(s,j,b,t,h,w,**k):
        x0,y0,x1,y1=b; W=x1-x0; H=y1-y0; c=(x0+x1)/2; R=k.get('R',(W*.8,H*(.5 if j in 'ㄷㅌ' else .6))); S=s.sh(*R)+k.get('inn',())
        if j=='ㄱ': return [s.O([(x0,y1-h/2),(x1-t/2,y1-h/2,*S),(x1-t/2,y0)],t,h)]
        if j=='ㅋ': a=k.get('arm',w); m=min((y1-a)*.3,y1-S[1]-a-h/2); return s.ja('ㄱ',b,t,h,w,**k)+[s.limb(x1-t,x0,a,h,m if m>22 else 0)]
        if j=='ㄴ': return [s.O([(x0+t/2,y1),(x0+t/2,y0+h/2,*S),(x1,y0+h/2)],t,h)]
        if j=='ㄷ': return [s.O([(x1,y1-h/2),(x0+t/2,y1-h/2,*S),(x0+t/2,y0+h/2,*S),(x1,y0+h/2)],t,h)]
        if j=='ㅌ': a=k.get('arm',w); m=min((y1-a)*.3,y1-S[1]-a-h/2); m=0 if k.get('cut') else m; return s.ja('ㄷ',b,t,h,w,**k)+[s.limb(x0+t,x1-(W-t)*k.get('cut',0),a,h,m if m>22 else 0)]
        if j=='ㄹ': a=s.sh(W/2,(y1-w+h/2)/2); c=s.sh(W/2,(w+h/2-y0)/2); return [s.O([(x0,y1-h/2),(x1-t/2,y1-h/2,*a),(x1-t/2,w,*a),(x0+t/2,w,*c),(x0+t/2,y0+h/2,*c),(x1,y0+h/2)],t,h)]
        if j=='ㅁ': p=rect(*b); q=rect(x0+t,y0+h,x1-t,y1-h); q.reverse(); q.draw(p.getPen()); return [p]
        if j=='ㅂ': return [rect(x0,y0,x0+t,y1),rect(x1-t,y0,x1,y1),rect(x0+1,y0,x1-1,y0+h),s.cup(x0+t,x1-t,w,h,(y1-w)*.4)]
        if j=='ㅃ': return [rect(x0,y0,x0+t,y1),rect(x1-t,y0,x1,y1),rect(x0+1,y0,x1-1,y0+h),rect(c-t/2,y0+1,c+t/2,y1),s.cup(x0+t,c-t/2,w,h),s.cup(c+t/2,x1-t,w,h)]
        if j=='ㅇ': o=s.swell(W,H); return [s.ring(x0,y0-o,x1,y1+o,t,h)]
        if j=='ㅎ':
            yb,H,o=s.eye(W,H,h,k.get('ring')); yb+=y0; z=min(t,k.get('tr',t)); return [s.ring(x0,y0-o,x1,y0-o+H,z,h),rect(x0,yb,x1,yb+h),s.post(c,yb+h,y1,t,(W-t)/2-4,(W-t)/2-4)]
        if j=='ㅍ':
            z,o=s.legs(W,t,h); o1=[rect(x0,y0,x1,y0+h),rect(x0,y1-h,x1,y1)]; y=(y0+y1)/2; r=o if o>10 else 0; v=min(r,(H/2-h)*.8)      # 겉은 턱을 꽉 채워 둥글리고 속은 곧게 둔다
            for x,p,q in((x0+o+z/2,r,0),(x1-o-z/2,0,r)): o1+=[s.post(x,y0+h,y+3,z,p,q,1,v,v),s.post(x,y1-h,y-3,z,p,q,1,v,v)]
            return o1
        n=2 if j in 'ㅆㅉ' else 1; hm=k.get('hm',H*.5); ym=k.get('ym'); lg=k.get('leg',.5); d=(W-t)/(2*n)
        if j in 'ㅅㅆ': return s.fork(x0,y0,x1,y1,w,t,hm,n,ym,lg)
        if j in 'ㅈㅉ':
            a=d-4; m=a if n==1 else (2*d-t)/2; yt=s.geo(x0,x1,y0,y1-h,w,t,hm,n,lg)['yt']; return [rect(x0,y1-h,x1,y1)]+[s.post(x0+t/2+d*(2*i+1),y1-h,yt-3,t,a if i==0 else m,a if i==n-1 else m) for i in range(n)]+s.fork(x0,y0,x1,y1-h+2 if w is not None else y1-h,w,t,hm,n,ym,lg)
        if j=='ㅊ':
            if 'bar' in k:      # 받침: 꼭지, 막대, 둥근 목, 갈래를 차례로 쌓는다
                yb=k['bar']; a=yb-h/2; yt=s.geo(x0,x1,y0,a,None,t,hm,1,lg)['yt']; return [rect(x0,a,x1,yb+h/2),rect(c-t/2,yb,c+t/2,y1),s.post(c,a,yt-3,t,d-4,d-4)]+s.fork(x0,y0,x1,a+2,None,t,hm,1,None,lg)
            yb=min(max(w+(y1-w)*.56,s.geo(x0,x1,y0,y1,w,t,hm)['yt']+h*.7),y1-h*1.1)
            z=yb-h/2-s.geo(x0,x1,y0,yb,w,t,hm,1,lg)['yt']; m=min(d-4,60,max(30,34+z*.8)); return [rect(x0,yb-h/2,x1,yb+h/2),s.post(c,yb+h/2,y1,t,m,m)]+s.fork(x0,y0,x1,yb,w,t,hm,1,None,lg)
        a,c=DBL[j]; m=k.get('m',s.slit*.72); x=k.get('at') or x0+(W-m)*.5; q={'R':((x-x0)*.64,H*.5),'inn':(20,30)} if j=='ㄸ' else {}; return s.ja(a,(x0,y0,x,y1),t,h,w,**q)+s.ja(c,(x+m,y0,x1,y1),t,h,w,**q)      # ㄸ은 바깥 어깨를 죄어 팔이 짧은 괄호로 보이지 않게 하고, 안쪽 호는 따로 준다
    # ───── 너비 나누기
    def fit(s,n,c,W,f=1):
        """세로획 n개와 틈 c몫을 너비 W에. 넉넉하면 굵기를 지키고, 모자라면 틈과 굵기를 함께 줄인다"""
        T=s.tv*f
        if n*T+c*s.U0<=W: return T,(W-n*T)/c
        a,b=4,s.U0
        for _ in range(40):
            u=(a+b)/2
            if n*T*(u/s.U0)**s.PW+c*u>W: b=u
            else: a=u
        return T*(a/s.U0)**s.PW,a
    def span(s,n,c,r=0):
        """기둥이 있는 글자의 몸 너비. 세로획 n개와 틈 c몫. 틈은 두 몫까지 고르게, 그 뒤로는 조금씩만 준다. r: ㅏ처럼 오른쪽이 트인 글자"""
        return 73*n-12*max(0,n-3)+(57*min(c,2.1)+19*max(0,c-2.1))*(.82 if r else 1)+(s.TW if r else 0)
    # ───── 모으기
    dw=0
    def syl(s,l,v,t,f=1):
        """먹이 모자라면 좁히고 넘치면 넓힌다. 남는 차이만 굵기로 덜고 더한다"""
        z=lambda: ink(s.union(s.lay(l,v,t,1)))/(s.ADV*920); s.dw=0; d=z(); s.dw=max(s.DW[0],min(s.DW[1],s.ADV*((d/s.GM)**s.GW-1))); d=z()
        k=max(s.FW[0],min(s.FW[1],(s.GM/d)**s.GF)); p=s.union(s.lay(l,v,t,k*f)); s.dw=0; return p
    def lay(s,l,v,t,f=1):
        X0=s.X0; B,T=s.Y0,s.Y0+s.H; g=s.slit; h=s.th*f; r=B+s.ws*s.H; rt,rb=r+h/2,r-h/2; ub=rt+g; up=lambda a:a+(T-a)*s.ws; out=[]
        vs=CV.get(v,v); hv=vs[0] if vs[0] in 'ㅗㅛㅜㅠㅡ' else ''; vv=vs[-1] if vs[-1] not in 'ㅗㅛㅜㅠㅡ' else ''; under=hv=='ㅜ' and vv in('ㅓ','ㅔ'); o_=hv in('ㅗ','ㅛ'); u_=hv in('ㅜ','ㅠ')
        L=last(l); G=l in 'ㄱㅋ'; SS=l in 'ㅅㅈㅊ'; S2=l in 'ㅆㅉ'
        # ── 너비: 세로획 N개와 틈 C몫
        n,ci,cg,gm=s.ROW[l]; two=vv in('ㅐ','ㅒ','ㅔ','ㅖ'); right=vv in('ㅏ','ㅑ'); inn=vv in('ㅓ','ㅕ','ㅔ','ㅖ') and not under; deep=inn and L in 'ㄴㄷㅌ'
        pin=0      # ㅗ의 기둥이 닿자 속에 서면 세로획 하나로 센다
        if o_ and (G or SS): pin=1 if hv=='ㅗ' else 2; ci={('G',1):1.75,('G',2):2.2,('S',1):1.75,('S',2):2.35}['G' if G else 'S',pin]
        elif l=='ㄲ' and hv=='ㅗ' and not vv: pin=1; ci=2.6
        elif S2 and hv=='ㅛ': pin=2; ci=3.4
        ct=ce=0
        if vv and not hv and L in 'ㄴㄷㅌ' and l!='ㄸ': ci={'ㅣ':1.6,'ㅏ':1.6,'ㅑ':1.6,'ㅐ':1.25,'ㅒ':1.25,'ㅓ':2.4,'ㅕ':2.4,'ㅔ':2.1,'ㅖ':2.1}[vv]; ce=1.1 if vv in 'ㅐㅒ' else .86
        elif two: ce=.86
        if inn and not deep: ct=s.CV_
        ci+=.35*(L in 'ㄱㅋ' and two)+.6*(l=='ㄸ' and inn); N=n+pin*(.8 if pin==2 else 1)+(1+two if vv else 0); C=ci+(cg+ce*two+ct if vv else 0)
        W=s.span(N,C,right) if vv else 370 if pin==2 and SS else 428 if pin==2 and S2 else {1:283,2:296,3:330}[n]+(32 if hv in('ㅛ','ㅠ') else 0)+12*max(0,pin-1)
        nd=l in 'ㄴㄷ' and v=='ㅣ' and not t; low=(s.ND if nd else s.NW)-2*s.X_
        stand=hv=='ㅛ' and l in 'ㄴㄷㅌ'      # 닿자의 왼 기둥이 그대로 ㅛ의 왼 기둥이 된다
        if stand: low+=s.LN*.7
        if t in DBL: a=(3,2) if t=='ㅆ' else tuple(sum(s.HALF[c][i] for c in DBL[t])+.62*i for i in(0,1)); low=max(low,a[0]*70+a[1]*42-20)
        if L in 'ㅌㅋ' and right and t and not hv: low+=s.TK
        plunge=u_ and hv=='ㅜ' and t in('ㄴ','ㅂ') and not vv      # 기둥이 받침 속에 서면 세로획이 셋이다. 그 사이가 닫히지 않게 너비와 굵기를 지킨다
        if plunge: f=min(f,1)
        if plunge: low=max(low,292)
        W=max(low,W); W+=max(s.dw,min(0,N*s.tv+C*s.U0+(s.TW*right if vv else 10)-W)) if s.dw<0 else s.dw      # 세로획이 제 굵기를 지키는 너비 아래로는 좁히지 않는다. 더 좁히면 획이 얇아져 도리어 옅어진다
        W=max(low,min((s.WE if inn and two else s.WW)-2*s.X_,W))
        if vv:
            e=W-(s.TW if right else 0); tt,u=s.fit(N,C,e,f); cc=s.CC.get((L,'4' if two and inn else '2' if two else '3' if inn else '1')) or s.CC.get(L) or 1e9; cc=1e9 if pin or L!=l else s.CD-g if nd else cc; gm=min(gm,s.GI) if inn else gm; I=[(ci,cc),(cg,gm),(ct,s.CU.get(L,s.CT)),(ce*two,s.CE)]      # 닿자 속, 닿자와 기둥 사이, ㅓ의 곁줄기, ㅐ의 두 기둥 사이
            a,b=u,4*u
            for _ in range(30):
                m=(a+b)/2
                if sum(min(x*m,y) for x,y in I)<e-N*tt: a=m
                else: b=m
            q=[min(x*a,y) for x,y in I]; d=max(0,g-q[1]) if l in 'ㄴㄷㅌ' else 0; q[1]+=d; q[0]-=d; W-=min(W-low,max(0,e-N*tt-sum(q)-1)); E=X0+W-(s.TW if right else 0); p2=E-tt; p1=p2-q[3]-tt if two else p2
            tw=q[2]; gp=q[1]; cx0,cx1=X0+(max(0,gp-g) if hv else 0),p1-tw-gp
        else:
            i={'ㅅ':5,'ㅈ':5,'ㅊ':5,'ㅎ':8,'ㅍ':6,'ㄱ':8,'ㅋ':8}.get(L,14) if l not in 'ㅆㅉㄲ' else 5; cx0,cx1=X0+i+(s.LN if stand else 0),X0+W-i; tt,u=s.fit(N,C,cx1-cx0,f)
        s.ADV=W+2*s.X_; k=tt/(s.tv*f); hh=h*k**.55; hb=h*k**.3; kw={}; cy0,cy1,w,by,ft,pb=B,T,r,None,rt,B; X1=X0+W
        # ── 높이
        stub=l=='ㄲ' and not pin and o_
        if t: pb=ub
        if not hv:
            if t: cy0=ub; w=up(ub)
        elif hv=='ㅡ':
            if t: by=r; cy0=ub; w=up(ub); ft=rb-g; pb=rb
            else: by=B+hb/2; cy0=B+hb+s.GU
        elif o_:
            by=r if t else B+hb/2; e=by+hb/2      # 얇아진 보도 바닥에 붙인다
            if t: ft=rb-g; pb=rb
            if stub: cy0=e+(100 if not t else 48)+g; w=up(cy0)+10 if t else r+40
            elif G or SS or S2 or pin: cy0=e+g; w=up(cy0)+(22 if SS or S2 else 0) if t else r
            else: cy0=rt+72 if t else rb; w=up(cy0)
        elif under and t: ft=rb-g-s.WD; pb=rb-s.WD; by=ub+h/2; cy0=by+h/2+g; w=up(cy0)
        elif t: by=rt+(s.PU if hv=='ㅜ' else s.PV)+h/2; cy0=by+h/2+g; w=up(cy0); ft=rt if hv=='ㅜ' and not vv and t in 'ㄱㄷㄹㅁㅇㅈㅋㅌㅍㄴㅂ' else rt-g; pb=ft+g
        else: by=r; cy0=ub; w=up(ub)
        if t: out+=s.jong(t,(X0,B,X1,ft),f,tt)
        # ── 닿자
        if l=='ㅎ':
            if not t and not o_ and not u_: kw['ring']=rb-g*.9-cy0
            if vv: kw['tr']=tt*.92
        yy=None
        if L=='ㅌ' and inn:      # ㅌ의 가운데 팔은 ㅓ의 곁줄기보다 위로 비킨다. ㅕ면 두 곁줄기를 다 비켜 그 위에 둔다
            if vv in 'ㅕㅖ': e=hb*.96; yy=[w-60,w+14+e] if t else [w,w+e+s.LL]; kw.update(arm=yy[1]+e/2+(58 if t else 44)+hh/2)
            else: kw.update(arm=w+s.TA)
        elif L in 'ㅌㅋ' and vv and vv!='ㅣ' and not hv: kw.update(arm=w+s.TA)      # 홀자의 곁줄기가 허리선에 서면 ㅌㅋ의 가운데 획은 한 계단 위로 비킨다
        bx1=p1-g if vv else X1; pt=tt*(1 if L=='ㅍ' or hv not in('ㅛ','ㅠ') else .8 if pin==2 and not S2 else .9); xs=[]
        if S2 and hv=='ㅗ': kw['ym']=e+min(150,(w-e)*.52)
        if l=='ㄲ' and pin: m=g*.72; a=(cx1-cx0-3*tt)*.4; q=((cx1-cx0-3*tt)-a)/2; kw.update(at=cx0+a+tt,m=m); xs=[cx0+a+tt+q+tt/2]
        J=s.ja(l,(cx0,cy0,cx1,cy1),tt,hh,w,**kw); out+=J
        # ── 보와 짧은 기둥
        m=(pt+s.PD[t!=''])/2; pair=[(X0+X1)/2-m,(X0+X1)/2+m]
        if L=='ㅍ' and not vv: z,o=s.legs(cx1-cx0,tt,hh); pair=[cx0+o+z/2,cx1-o-z/2]
        if hv: out.append(rect(X0,by-hb/2,bx1,by+hb/2))
        if o_:
            a=by+hb/2; mid=(cx0+cx1)/2 if vv else (X0+X1)/2; q=1e9
            if G:
                e=cx1-tt; z=e-X0-pin*pt; m=max(z*(.5 if pin==1 else .3),min(42,z-pin*g)); q=(z-m)/pin; xs=[X0+m+pt/2+i*(pt+q) for i in range(pin)]; y=a+(cy1-hh-a)*.62 if l=='ㄱ' else w-hh/2-g
            elif SS: q=(cx1-cx0-2*tt-pin*pt)/(pin+1); xs=[cx0+tt+q+pt/2+i*(pt+q) for i in range(pin)]; y=s.vault(s.geo(cx0,cx1,cy0,cy1,w,tt,(cy1-cy0)*.5),pt/2 if pin==1 else q/2+pt)-g*1.1
            elif S2: q=((cx1-cx0-tt)/2-tt); xs=[mid] if hv=='ㅗ' else [cx0+tt/2+(cx1-cx0-tt)*z for z in(.25,.75)]; y=kw['ym']-g if hv=='ㅗ' else s.vault(s.geo(cx0,cx1,cy0,cy1,w,tt,(cy1-cy0)*.5,2),pt/2)-g*1.1; q=q if hv=='ㅗ' else (q-tt)/2
            elif xs: y=a+(cy1-hh-a)*.5; q=(cx1-cx0-3*tt)*.34
            else: xs=[mid] if hv=='ㅗ' else pair; y=cy0-g if stub or l=='ㄸ' else cy0+hh*(.85 if hv=='ㅛ' else .7)
            q=q+18 if q<1e8 else q; cap={}; lean=stand or hv=='ㅛ' and l=='ㄹ'      # ㅛ의 왼 기둥이 닿자의 왼끝 가까이에 선다. ㄴㄷㅌ은 제 기둥을 그대로 바닥까지 내리고, ㄹ은 옮김의 절반까지 제 배를 따라 내려온 뒤 짧은 S로 잇는다
            if lean: xs[1]=min(xs[1],cx1-24-pt/2)      # 오른 기둥과 닿자의 팔 끝이 어중간하게 어긋나지 않게
            if stand: xs=[cx0+pt/2,xs[1]]; out.append(rect(cx0,a+20,cx0+tt*.6,cy0+s.foot(L,cx1-cx0,cy1-cy0,w-cy0,hh)[1]+2))
            if y>cy0 and not(G or SS or S2 or l=='ㄲ'):      # 닿자에 붙는 기둥은 위에도 작은 목이 있다. ㅅㅈㅊ이 덮는 기둥에는 두지 않는다
                o=s.swell(cx1-cx0,cy1-cy0) if L=='ㅇ' else s.eye(cx1-cx0,cy1-cy0,hh)[2] if L=='ㅎ' else 0; F=s.sole(L,cx0,cx1,cy0,s.foot(L,cx1-cx0,cy1-cy0,w-cy0,hh),o); m=min(s.NK,(cy0-a)*.3)
                for i,z in((0,-1),(len(xs)-1,1)):
                    if stand and i==0: continue
                    k_=s.neck(xs[i],pt,F,cy0+hh*.5,min(m,(xs[0]-pt/2-cx0)/2) if L in 'ㄴㄷㅌㄹ' and i==0 and not lean else (xs[0]-pt/2-cx0)/2 if lean and i==0 else m,(z,),a+12,cx0,cx1); out+=k_
                    if k_: cap[i,z]=max(k_[0].bounds[1]-a,(cy0-a)*.5)
                if hv=='ㅛ': cap[0,1]=cap[1,-1]=max(cy0-o-min(s.BR,(xs[1]-xs[0]-pt)/2,m)-a,(cy0-a)*.5); z=(cy0-o+cy0+hh*.6)/2; out.append(s.cup(xs[0]+pt/2,xs[1]-pt/2,z,hh*.6+o,m).transform(1,0,0,-1,0,2*z))      # 두 기둥 사이의 꼭대기는 반듯하다
            for i,x in enumerate(xs): la=min(q,x-pt/2-X0 if i==0 else (x-xs[i-1]-pt)/2); lb=min(q,bx1-x-pt/2 if i==len(xs)-1 else (xs[i+1]-x-pt)/2); out.append(s.post(x,a,y,pt,la,lb,va=cap.get((i,-1),1e9),vb=cap.get((i,1),1e9)))
        if u_:
            a=by-hb/2; mid=(cx0+cx1)/2 if vv else (X0+X1)/2; xs=[mid] if hv=='ㅜ' else pair; y=B
            if under: y=pb if t else B
            elif t: y=rt if ft<rt else {'ㄴ':B+h+52,'ㅂ':rt-34}.get(t,ft-18)
            q=(by-hb/2)-((r if t else (B+rb)/2)+hb*.48) if under else 1e9
            for i,x in enumerate(xs): la=min(q*1.3,x-pt/2-X0 if i==0 else (x-xs[i-1]-pt)/2); lb=min(q*1.3,bx1-x-pt/2 if i==len(xs)-1 else (xs[i+1]-x-pt)/2); out.append(s.post(x,a,y,pt,la,lb))
        # ── 기둥과 곁줄기
        if vv:
            for x in {p1,p2}: out.append(rect(x,pb,x+tt,T))
            ha=hb*.96; y=(r if t else (B+rb)/2) if under else up(ub) if t else r; ys=[y]
            if vv in 'ㅑㅒㅕㅖ': ys=yy or ([y-s.LD,y-s.LD+ha+s.LF] if t and not under else [y,y+ha+s.LL])
            E=[max(p1-s.BL,xs[0]+pt/2+g if under else s.clear(J,y,ha,s.GI,p1)) for y in ys] if vv in 'ㅓㅕㅔㅖ' else []      # ㅓㅕ의 곁줄기 끝
            if len(E)>1 and abs(E[0]-E[1])<12: E=[max(E)]*2      # 두 끝이 어중간하게 어긋나면 실수처럼 보인다. 짧은 쪽에 맞춘다
            for i,y in enumerate(ys):
                lim=(ys[1]-ys[0]-ha)*.8 if len(ys)>1 else (by-hb/2-y-ha/2)*1.15 if under else 1e9
                if right: out.append(s.limb(p2+tt,X1+s.TO,y,ha,lim))
                elif vv in 'ㅐㅒ': out.append(s.cup(p1+tt,p2,y,ha))
                elif vv!='ㅣ': out.append(s.limb(p1,E[i],y,ha,lim))
        return out
    X_=27                  # 글자 양옆의 여백
    def jong(s,j,b,f,tt):
        """받침. 겹받침은 반쪽 둘로"""
        x0,y0,x1,y1=b; h=s.th*f; F=s.tv*f
        if j in DBL and j!='ㅆ':
            (na,ca),(nb,cb)=(s.HALF[c] for c in DBL[j]); t,u=s.fit(na+nb,ca+cb+.62,x1-x0,f); t=min(t,max(tt*1.2,F*.86)); u=(x1-x0-(na+nb)*t)/(ca+cb+.62); m=min(.62*u,s.slit*1.1); X=x1-x0-m; a,c=na*t+ca*u,nb*t+cb*u; x=x0+X*a/(a+c); h*=(t/F)**.5
            return s.jo1(DBL[j][0],(x0,y0,x,y1),t,h)+s.jo1(DBL[j][1],(x+m,y0,x1,y1),t,h,**({'cut':.42,'R':((x1-x-m)*.55,(y1-y0)*.2)} if j=='ㄾ' else {}))      # ㄾ의 ㅌ은 가운데 팔을 줄기에 붙여 끊는다
        i={'ㅅ':3,'ㅈ':3,'ㅊ':3,'ㅎ':6,'ㅇ':8,'ㅆ':0}.get(j,6); t,_=s.fit(3 if j=='ㅆ' else 2,2 if j=='ㅆ' else 1,x1-x0-2*i,f); t=min(t,max(tt*1.2,F*.86)); return s.jo1(j,(x0+i,y0,x1-i,y1),t,h)
    def jo1(s,j,b,t,h,**k):
        x0,y0,x1,y1=b; W=x1-x0; H=y1-y0; q={'ㄹ':.485,'ㅂ':.5,'ㅌ':.49,'ㅋ':.5,'ㅅ':.44,'ㅆ':.44,'ㅈ':.4,'ㅊ':.37}.get(j,.42); kw={}
        if j in 'ㅋㅌ': kw['R']=(W*.8,H*.4)
        kw.update(k)
        if j in 'ㄹㅌ': h=min(h,H*s.LH); t=min(t,max(h*s.LT,t*.8))
        if j=='ㅎ': g=s.slit*.9; h=min(h,H*.19); kw.update(ring=max(2*h+44,(H-h-g)*.8),tr=t*.96)
        if j=='ㅊ': h*=.92; kw['bar']=y1-min(46,H*.16)-h/2
        # 납작한 받침(늦 꽃)은 목이 짧아져 뿌리 호가 부스러기처럼 작아진다. 갈래를 조금 눌러 목에 자리를 준다
        if j in 'ㅅㅆㅈㅊ': z=(H if j in 'ㅅㅆ' else H-h if j=='ㅈ' else kw['bar']-h/2-y0); flat=H<370; kw.update(hm=z-(44 if j in 'ㅅㅆ' else 48 if flat else 30 if j=='ㅈ' else 40),leg=.5 if j in 'ㅅㅆ' else .42 if flat else .7 if j=='ㅈ' else .6); return s.ja(j,b,t,h,None,**kw)
        return s.ja(j,b,t,h,y0+H*q,**kw)
    def alone(s,j,f=1):
        """낱자. 키를 다 쓴다"""
        X0,W=s.X0,s.W; s.ADV=W+2*s.X_; B,T=s.Y0,s.Y0+s.H; h=s.th*f; r=B+s.ws*s.H; g=s.slit
        if j in JUNG: return s.union(s.vowel(j,f))
        if j in DBL and j not in s.ROW: return s.union(s.jong(j,(X0,B,X0+W,T),f,s.tv*f))
        n,ci,_,_=s.ROW[j]; t,u=s.fit(n,ci,W,f); return s.union(s.ja(j,(X0,B,X0+W,T),t,h,r,**({'ring':r-h/2-g*.9-B} if j=='ㅎ' else {})))
    def vowel(s,v,f=1):
        """홀로 선 홀자. 곧은 것은 폭 가운데에, 누운 것도 키를 다 쓴다"""
        X0,W=s.X0,s.W; X1=X0+W; B,T=s.Y0,s.Y0+s.H; t,h=s.tv*f,s.th*f; r=B+s.ws*s.H; c=X0+W/2; g=s.slit; ha=h*.96
        if v in 'ㅗㅛㅜㅠㅡ':
            if v=='ㅡ': return [rect(X0,r-h/2,X1,r+h/2)]
            up_=v in 'ㅗㅛ'; y=B+h if up_ else T-h; e=T if up_ else B; xs=[c] if v in 'ㅗㅜ' else [X0+W*.295,X0+W*.705]; m=(xs[-1]-xs[0]-t)/2
            return [rect(X0,B,X1,B+h) if up_ else rect(X0,T-h,X1,T)]+[s.post(x,y,e,t,x-t/2-X0 if i==0 else m,X1-x-t/2 if i==len(xs)-1 else m) for i,x in enumerate(xs)]
        if v in CV: n=s.NK; s.NK=0; L=s.lay('ㅇ',v,'',f)[1:]; s.NK=n; s.ADV=s.W+2*s.X_; b=[z for p in L for z in p.bounds[::2]]; d=X0+W/2-(min(b)+max(b))/2; return [p.transform(1,0,0,1,d,0) for p in L]
        a=81; two=v in 'ㅐㅒㅔㅖ'; q=40; ys=[r]+([r+ha+s.LL] if v in 'ㅑㅒㅕㅖ' else []); lim=(ys[-1]-ys[0]-ha)*.8 if len(ys)>1 else 1e9
        w=t+(t+q if two else 0)+(a if v in 'ㅏㅑ' else 72 if v in 'ㅓㅕㅔㅖ' else 0); x=c-w/2; p1=x+(72 if v in 'ㅓㅕㅔㅖ' else 0); o=[rect(p1,B,p1+t,T)]+([rect(p1+t+q,B,p1+2*t+q,T)] if two else [])
        for y in ys:
            if v in 'ㅏㅑ': o.append(s.limb(p1+t,p1+t+a,y,ha,lim))
            elif v in 'ㅐㅒ': o.append(s.cup(p1+t,p1+t+q,y,ha))
            elif v in 'ㅓㅕㅔㅖ': o.append(s.limb(p1,p1-72,y,ha,lim))
        return o
# ───── 로마자, 숫자, 부호
class Roman(Tower):
    """한글과 같은 허리선(r), 같은 갈래, 같은 어깨. C: 글자 높이, w: 세로획 둘짜리의 너비, t와 h: 세로와 가로 굵기, ov: 둥근 획이 넘치는 만큼, A: 올려긋기, D: 내려긋기"""
    r=Tower.Y0+Tower.ws*Tower.H+DROP; ov=9; A,D=844,-190      # 내리고 나면 가로획이 한글의 허리선에 온다
    def but(s,**k): return Roman(**dict(s.__dict__,**k))
    def go(s,q,w=None,t=None,h=None,b=1e9,a=0,**x):
        """한 획. '(RT'처럼 자리를 띄어 적는다. 가로는 L R(두 세로획의 축) l r(바깥 끝) c, 세로는 T B(넘치는 자리) t b(넘치지 않는 자리) M(허리) 또는 숫자. 여는 괄호가 붙으면 굴린다. a: 어깨의 너비(없으면 글자 너비의 절반). x: 한 글자 이름으로 더하는 자리"""
        w=w or s.w; t=t or s.t; h=h or s.h; X=dict(dict(L=t/2,R=w-t/2,l=0,r=w,c=w/2),**x); Y=dict(T=s.C+s.ov-h/2,B=h/2-s.ov,t=s.C-h/2,b=h/2,M=s.r); S=s.sh(a or w/2,b); P=[]
        for z in q.split(): o=z[0]=='('; z=z.lstrip('('); P.append((X[z[0]],Y[z[1]] if z[1:] in Y else float(z[1:]),*(S if o else ())))
        return s.O(P,t,h)
    def st(s,x=0,y0=0,y1=None): return rect(x,y0,x+s.t,s.C if y1 is None else y1)
    def bar(s,x0,x1,y,h=None): h=h or s.h; return rect(x0,y-h/2,x1,y+h/2)
    def up(s,p,y): return p.transform(1,0,0,-1,0,2*y)
    def slide(s,xa,y1,xb,y0,yc,hm=1e9,t=None):
        """축 xa로 내려오다 yc 둘레에서 xb로 옮겨 가는 줄기. 갈래의 한쪽이다"""
        t=t or s.t; d=abs(xb-xa); G=s.geo(0,2*d+t,y0,y1,yc,t,hm); q=t/2; A,B=s.wend(G,y1-G['yt']-2,G['yb']-y0-2)
        L=[(-q,y1),(q,y1)]; P=L[-1]
        for S in (A,[((d+q,y0),(d-q,y0))]+back(B)):
            for z in S:
                if math.dist(P,z[0])>.01: L.append(z[0])
                L.append(z[1] if len(z)==2 else ('C',*z[1:])); P=z[-1]
        return shape(*L).transform(1 if xb>xa else -1,0,0,1,xa,0)
    def nook(s,x,y,q,m=1e9):
        """가지 뿌리 위쪽의 호. x: 줄기의 옆, y: 가지의 윗면, q: 가지가 뻗는 쪽"""
        R=min(s.BR,m); e=q*3; return shape((x-e,y-3),(x+q*R,y-3),(x+q*R,y),('C',(x+q*R*(1-K),y),(x,y+R*(1-K)),(x,y+R)),(x-e,y+R))
    def flow(s,y,q=1,w=None,R=66,x=62):
        """긴 줄기에서 어깨로 흘러내리는 호. 어깨의 윗면이 막 내려가는 곳까지 접선을 맞춰 잇는다. y: 어깨 윗면, q=-1이면 줄기가 오른쪽"""
        w=w or s.w; t=s.t; a,b=s.sh(w/2,1e9); z=max(0,t+x-(w-a))/a; f=math.asin(min(.9,z)); X,Y=t+x,y-b*(1-math.cos(f)); k=b/a*math.tan(f); m=x*.6
        p=shape((t-4,y-20),(X,y-20),(X,Y),('C',(X-m,Y+k*m),(t,Y+R*(1-K)),(t,Y+R)),(t-4,Y+R)); return p if q>0 else p.transform(-1,0,0,1,w,0)
    def kick(s,w):
        """K의 팔과 다리. 허리에서 줄기를 떠난다"""
        f=lambda y:s.slide(w-s.t/2,y,s.t/2,s.r-6,s.r+72,195); return [f(s.C),s.up(f(2*s.r),s.r)]
    def zig(s,P,t):
        """굵기가 고른 꺾은선. 꺾이는 곳은 뾰족하게"""
        A,B=[],[]; n=len(P); D=[unit(sub(b,a)) for a,b in zip(P,P[1:])]
        for i,p in enumerate(P):
            u=D[max(0,i-1)]; v=D[min(i,n-2)]; m=unit((-u[1]-v[1],u[0]+v[0])); k=t/2/(m[0]*-u[1]+m[1]*u[0]); A.append(add(p,m,k)); B.append(add(p,m,-k))
        return shape(*A,*B[::-1])
    def tail(s,x,y1,y0,d,t=None):
        """쉼표. 짧은 줄기가 d만큼 옆으로 미끄러진다"""
        return s.slide(x,y1,x+d,y0,(y0+y1)/2-6,(y1-y0)*.72,t)
    def both(s):
        """대문자와 소문자가 같은 꼴"""
        C,w,t,h,r=s.C,s.w,s.t,s.h,s.r; f=w+14; W3=3*t+2*(w-2*t)*.86; a=C-min(C*.3,230)
        return dict(
            C=[s.go('R%f (RT (LT (LB (RB R%f'%(a,r+h/2-(0 if C>700 else 24)))],
            O=s.o(w),S=[s.go('i%f (iT (jT (jM (RM (RB (LB L%f'%(a,136),w+6,i=w-t/2-2,j=t/2+8)],
            V=[s.up(p,C/2) for p in s.fork(0,0,f,C,C-118,t,1e9)],
            W=[s.up(p,C/2) for p in s.fork(0,0,W3,C,C-118,t,1e9,2)],
            X=s.fork(0,0,f,r+1,None,t,r-34,1,None,1)+[s.up(p,(C+r)/2) for p in s.fork(0,r,f,C+1,None,t,r-34,1,None,1)],
            Z=[s.bar(0,w,C-h/2),s.bar(0,w,h/2),s.but(SL=math.radians(22 if C>700 else 30),LS=0,RS=330 if C>700 else 250,BR=256 if C>700 else 179).slide(w-t/2,C-1,t/2,1,C/2)])
    def o(s,w,y0=0,y1=None,t=None,h=None):
        """고리"""
        y1=s.C if y1 is None else y1; t=t or s.t; h=h or s.h; a,b=s.sh(w/2,(y1-y0)/2+s.ov); q=lambda x0,y0,x1,y1,a,b:rp([(x0,y0,a,b),(x0,y1,a,b),(x1,y1,a,b),(x1,y0,a,b)]); p=q(0,y0-s.ov,w,y1+s.ov,a,b); i=q(t,y0-s.ov+h,w-t,y1+s.ov-h,max(1,a-t),max(1,b-h)); i.reverse(); i.draw(p.getPen()); return [p]
    def m_(s,w):
        """n을 둘 이은 꼴. 속의 두 어깨가 같다"""
        t,h,C=s.t,s.h,s.C; g=(w-3*t)/2; a,b=s.sh(s.w/2,1e9); i,j=a-t,b-h; x=t+g; return [rp([(0,0),(0,C),(w,C,a,b),(w,0),(w-t,0),(w-t,C-h,i,j),(x+t,C-h),(x+t,0),(x,0),(x,C-h,i,j),(t,C-h),(t,0)])]
def mv(P,dx,dy=0): return [p.transform(1,0,0,1,dx,dy) for p in P]
def latin(H):
    U=Roman(C=800,w=228,t=73,h=62); u=Roman(C=600,w=214,t=71,h=59); G={}; up=U.both(); lo=u.both()
    for c in up: G[c]=up[c]; G[c.lower()]=lo[c]
    # 대문자
    s=U; C,w,t,h,r,go,bar,st=s.C,s.w,s.t,s.h,s.r,s.go,s.bar,s.st; g=w-2*t; f=w+14; e=196; B,T=s.Y0,s.Y0+s.H; a=C-230
    G.update(A=s.fork(0,0,f,C,C*.68,t,1e9)+[s.cup(t,f-t,r,h)],B=[st(),go('lt (Rt (RM lM'),go('lM (RM (Rb lb')],D=[st(),go('lt (Rt (Rb lb')],
        E=[go('rt (Lt (Lb rb',e,a=e*.8),s.limb(t,e-12,r,h)],F=[go('rt (Lt L0',e,a=e*.8),s.limb(t,e-12,r,h)],G=[go('R%f (RT (LT (LB (RB RM cM'%a)],
        H=[st(),st(w-t),s.cup(t,w-t,r,h)],I=[st()],J=[go('R%d (RB (LB L%f'%(C,r+h/2))],K=[st()]+s.kick(w+18),L=[go('L%d (Lb rb'%C,e,a=e*.8)],
        M=s.fork(0,0,3*t+2*g*.86,C,C-124,t,1e9,2),N=[st(),st(w-t),s.but(SL=math.radians(42)).slide(t/2,C,w-t/2,0,C*.735)],P=[st(),go('lt (Rt (RM lM')],
        Q=up['O']+[s.slide(w-t/2,320,w-t/2+60,-106,28)],R=[st(),go('lt (Rt (RM lM'),go('lM (RM R0')],
        T=[bar(0,w,C-h/2),s.post(w/2,C-h,0,t,g/2+t/2-4,g/2+t/2-4)],U=[go('L%d (LB (RB R%d'%(C,C))],Y=[s.up(p,C/2) for p in s.fork(0,0,f,C,C-r-44,t,1e9)])
    m=t/2+148; x1=m+t/2+122      # Æ: A의 왼 다리가 E의 줄기에서 갈라진다
    G['Æ']=[go('it (mt (mb ib',x1,a=155,m=m,i=x1),s.slide(m,C-190,t/2,0,C*.6),s.cup(t,m-t/2,r,h),s.limb(m+t/2,x1-12,r,h)]
    n=212; m=n-t/2; x1=n+122; G['Œ']=[go('mt (Lt (Lb mb',n,m=m),rect(m-t/2,0,n,C),bar(m,x1,C-h/2),bar(m,x1,h/2),s.limb(n,x1-12,r,h)]
    G['Ø']=up['O']+[shape((-18,-44),(20,-44),(w+18,C+44),(w-20,C+44))]
    G['Þ']=[st(),go('l%f (R%f (RM lM'%(C-160,C-160))]; G['Ð']=G['D']+[bar(-38,t+46,r)]; ez=lambda v,w,m:[v.go('L0 (LT (RT (RM mM',w,m=m),v.go('mM (RM (RB mB',w,m=m)]; G['ẞ']=ez(s,w+22,t+42)
    k=lambda y:s.slide(t/2,y,w*.6,r-6,r+80,195); W=3*t+2*50; G['Σ']=[bar(0,w,C-h/2),bar(0,w,h/2),k(C-1),s.up(k(2*r-1),r)]; G['Ξ']=[bar(0,w,C-h/2),bar(20,w-20,r),bar(0,w,h/2)]
    G['Φ']=s.o(W,r-h/2-90,C-110)+[st((W-t)/2)]; G['Ψ']=[go('L%d (LM (RM R%d'%(C,C),W),st((W-t)/2)]
    G['Γ']=[go('L0 (Lt rt',e,a=e*.8)]; G['Λ']=s.fork(0,0,f,C,C-118,t,1e9); G['Δ']=G['Λ']+[bar(0,f,h/2)]; G['∆']=G['Δ']; G['∀']=[s.up(p,C/2) for p in G['A']]
    k=[s.but(BR=110,RS=184,LS=0).slide(t/2,r+190,t/2+24,0,170),bar(-34,t/2+24,h/2)]; G['Ω']=[go('L%d (LT (RT R%d'%(r+185,r+185))]+k+[p.transform(-1,0,0,1,w,0) for p in k]
    # 숫자
    n=212; d=lambda q: go(q,n); one=[st(70),bar(0,72,C-h/2),s.up(s.nook(70,h,-1,66),C/2)]
    G.update({'0':s.o(n),'1':one,'2':[d('L%f (LT (RT (RM (LM Lb rb'%a)],'3':[d('L%f (LT (RT (RM c%f'%(a,r)),d('cM (RM (RB (LB L136'),bar(56,n/2+2,r)],
        '4':[go('L%d (LM rM'%C,n),st(n-t),s.limb(n-1,n+46,r,h)],'5':[d('rt Lt (LM (RM (RB (LB L136')],'6':[d('R%f (RT (LT (LB (RB (RM lM'%a)],
        '7':[bar(0,n,C-h/2),s.slide(n-t/2,C-1,t/2+24,0,r+60)],'8':[d('cM (LM (LT (RT (RM cM'),d('cM (LM (LB (RB (RM cM')],'9':[d('L136 (LB (RB (RT (LT (LM rM')]})
    # 소문자
    s=u; C,w,t,h,go,bar,A,D,st=s.C,s.w,s.t,s.h,s.go,s.bar,s.A,s.D,s.st; g=w-2*t; hook=(132,130)
    G.update(a=[go('L%f (LT (RT R0'%(C-170)),go('rM (LM (Lb rb'),s.flow(r+h/2,-1)],b=[st(0,0,A),go('lt (Rt (Rb lb'),s.flow(C)],d=[st(w-t,0,A),go('rt (Lt (Lb rb'),s.flow(C,-1)],
        p=[st(0,D),go('lt (Rt (Rb lb')],q=[st(w-t,D),go('rt (Lt (Lb rb')],e=[go('LM RM (RT (LT (LB (RB R126')],g=[go('rt (Lt (Lb rb'),go('R%d (R%f (L%f L%f'%(C,D+h/2,D+h/2,D+132))],
        h=[st(0,0,A),go('lt (Rt R0'),s.flow(C)],n=[st(),go('lt (Rt R0')],u=[st(w-t),go('L%d (Lb rb'%C)],m=s.m_(3*t+2*g*.88),r=[st(),go('lt (Rt R%f'%(C-160),184)],
        i=[st(),st(0,C+72,C+160)],l=[st(0,0,A)],j=[s.O([(132-t/2,C),(132-t/2,D+h/2,*s.sh(*hook)),(0,D+h/2)],t,h),st(132-t,C+72,C+160)],k=[st(0,0,A)]+s.kick(w+10),
        t=[bar(0,176,C-h/2),st(46,120,C+150),s.nook(46,C,-1,42),s.nook(46+t,C,1,56),s.O([(46+t/2,130),(46+t/2,h/2,*s.sh(130,130)),(176,h/2)],t,h)],
        f=[bar(0,172,C-h/2),s.O([(178,A-h/2),(46+t/2,A-h/2,*s.sh(*hook)),(46+t/2,0)],t,h),s.nook(46,C,-1,42),s.nook(46+t,C,1,56)],
        y=[s.up(p,(C+D)/2) for p in s.fork(0,D,w+14,C,C+D-r-40,t,1e9)])
    W=3*t+2*(g-4); m=W/2; z=dict(m=m)      # æ œ: 가운데 기둥 하나를 함께 쓴다
    G['æ']=[go('L%f (Lt (Rt RM mM'%(C-170),W,**z),go('mM (LM (Lb (Rb R126',W,**z),rect(m-t/2,0,m+t/2,C)]
    W-=14; m=t+g-18+t/2; z=dict(m=m); G['œ']=[go('mM RM (RT (LT (LB (RB R126',W,**z),rect(m-t/2,0,m+t/2,C)]
    G['¢']=G['c']+[rect(w/2-24,C-20,w/2+24,C+76),rect(w/2-24,-76,w/2+24,20)]
    G['ø']=lo['O']+[shape((-18,-44),(20,-44),(w+18,C+44),(w-20,C+44))]
    G['η']=[st(),go('lt (Rt R%d'%D)]; G['γ']=G['y']; G['λ']=s.fork(0,0,w+14,A,r+150,t,1e9)
    G['þ']=[st(0,D,A),go('lt (Rt (Rb lb'),s.flow(C)]; v=s.but(C=A); G['ß']=ez(v,w+20,t+42); G['β']=[st(0,D,A),v.go('lt (Rt (RM lM'),go('lM (RM (Rb lb')]; G['σ']=s.o(w,0,C-s.ov)+[bar(w/2,w+58,C-h/2)]
    G['ð']=lo['O']+[go('i%f (R%f R300'%(A-h/2,A-h/2),i=26),bar(w-t-52,w+44,(A-h+C+s.ov)/2,46)]
    y0=C*.86; G['δ']=[v.go('R%d (RT (LT (L%d c%d'%(A-130,y0,y0)),go('c%d (L%d (LB (RB (R%d c%d'%(y0,y0,y0,y0))]
    # 그리스 작은 글자. ζ ξ는 ς와 같은 꼬리로 끝나고, υ ψ ω는 바닥이 둥근 그릇, π τ는 T의 목, θ의 가로대는 허리선에 둔다
    G['ζ']=[bar(0,204,A-h/2),s.post(24+t/2,A-h,C-120,t,24,62)]+mv([go('L%d (Lb (Rb R-150'%(A-h),204)],24)
    G['ξ']=[v.go('R%d (RT (LT (LM cM'%(A-160)),go('cM (LM (Lb (Rb R-150'),bar(w/2-2,w-50,r)]
    q=2*t+g*.88; G['υ']=[go('L%d (LB (RB R%d'%(C,C))]; G['ω']=[go('L%d (LB (RB R390'%C,q)]+mv([go('L390 (LB (RB R%d'%C,q)],q-t)
    q=3*t+2*46; G['ψ']=[go('L%d (LB (RB R%d'%(C,C),q),rect(q/2-t/2,D,q/2+t/2,800)]
    G['π']=[bar(0,284,C-h/2)]+[s.post(x,C-h,0,t,i,j) for x,i,j in((84,48,22),(200,22,48))]; G['τ']=[bar(0,186,C-h/2),s.post(93,C-h,0,t,54,54)]
    G['κ']=[st()]+s.kick(w+10); G['θ']=v.o(w)+[s.cup(t,w-t,r,h)]; G['Θ']=up['O']+[U.cup(U.t,U.w-U.t,r,U.h)]; G['µ']=G['μ']=[st(0,D),st(w-t),go('L%d (Lb rb'%C),rect(t/2,0,w/2,24)]
    # 부호. 점은 짧은 줄기, 쉼표는 미끄러지는 줄기, 가로줄은 허리선에 놓는다
    s=U; C,w,t,h,go,bar,st=s.C,s.w,s.t,s.h,s.go,s.bar,s.st; k=84; r0=r-DROP; Q=s.A; dot=lambda x=0,y=0: rect(x,y,x+t,y+k); com=lambda x=0,y=0: mv([s.tail(t/2+30,k,-104,-34)],x,y)
    q=66; b=56; W=356; X1=lambda: None
    z6=s.but(C=608,w=152,t=56,h=48,ov=0)
    def bow(d,q,m=20):
        """소괄호. 처음부터 끝까지 한 가지로 휘는 활. d: 활의 깊이, q: 굵기, m: 한글보다 위아래로 더 나가는 길이"""
        a,b=B-m,T+m; H_=(b-a)/2; y=(a+b)/2; R=(H_*H_+d*d)/(2*d); e=lambda R: math.degrees(math.asin(H_/R)); F=lambda R: arc(R_,y,R,R,180-e(R),180)+arc(R_,y,R,R,180,180+e(R)); R_=R; o,i=F(R),F(R-q); L=[o[0][0]]+[('C',*z[1:]) for z in o]; i=back(i); return shape(*L,i[0][0],*[('C',*z[1:]) for z in i])
    z=s.but(SL=math.radians(24),LS=0); rev=lambda P,x: [p.transform(-1,0,0,1,x,0) for p in P]; turn=lambda P,x,y: [p.transform(-1,0,0,-1,x,y) for p in P]
    G.update({'.':[dot()],',':com(),':':[dot(),dot(0,430)],';':com()+[dot(28,430)],'…':[dot(),dot(140),dot(280)],'·':[dot(0,r-k/2)],'•':s.o(150,r-75,r+75,75,75)[:0]+[ell(75,r,80,80)],
        "'":[rect(0,Q-230,q,Q)],'"':[rect(0,Q-230,q,Q),rect(q+48,Q-230,2*q+48,Q)],'’':com(0,Q-k),'‘':rev(com(0,Q-k),t+34),'”':com(0,Q-k)+com(t+50,Q-k),'“':rev(com(0,Q-k)+com(t+50,Q-k),2*t+84),
        '!':[dot(),st(0,k+66)],'?':[go('L%f (LT (RT R500'%a,n),s.slide(n-t/2,510,n/2-10,k+66,310),dot(n/2-10-t/2)],
        '-':[bar(0,170,r)],'–':[bar(0,300,r)],'—':[bar(0,560,r)],'―':[bar(0,560,r)],'−':[bar(0,300,r+40,b)],'_':[bar(0,W,B+h/2)],'|':[rect(0,B,b,T)],
        '+':[bar(0,300,r+40,b),rect(150-b/2,r-110,150+b/2,r+190)],'=':[bar(0,290,r+95,b),bar(0,290,r-15,b)],'×':[s.zig([(20,r-80),(260,r+160)],b),s.zig([(20,r+160),(260,r-80)],b)],
        '÷':[bar(0,300,r+40,b),rect(150-36,r+128,150+36,r+200),rect(150-36,r-120,150+36,r-48)],'±':[bar(0,300,r+100,b),rect(150-b/2,r-30,150+b/2,r+230),bar(0,300,b/2,b)],
        '<':[s.zig([(250,r+190),(30,r+40),(250,r-110)],b)],'>':[s.zig([(0,r+190),(220,r+40),(0,r-110)],b)],'^':[s.zig([(20,C-250),(130,C-60),(240,C-250)],b)],
        '~':[s.O([(b/2,r-10),(b/2,r+62,72,72),(150,r+62,72,72),(150,r+4,72,72),(300-b/2,r+4,72,72),(300-b/2,r+76)],b,b)],
        '*':[s.zig([(150+130*math.cos(z),C-140+130*math.sin(z)),(150-130*math.cos(z),C-140-130*math.sin(z))],48) for z in(math.pi/2,math.pi/6,-math.pi/6)],
        '/':[z.slide(160,T,b/2,B,360,t=b)],'\\':[z.slide(b/2,T,160,B,360,t=b)],'`':[s.slide(b/2,C,b/2+60,C-170,C-80,130,b)],
        '#':[rect(60,0,60+68,C),rect(192,0,192+68,C),bar(0,320,r,58),bar(0,320,r+224,58)],
        '(':[bow(100,52)],'[':[s.O([(140,T-h/2),(q/2,T-h/2),(q/2,B+h/2),(140,B+h/2)],q,h)],
        '{':[s.O([(200,T-h/2),(62+q/2,T-h/2,*s.sh(136,1e9)),(62+q/2,B+h/2,*s.sh(136,1e9)),(200,B+h/2)],q,h),s.limb(62,0,r0,h)],
        '「':[s.O([(170,T-h/2),(q/2,T-h/2,*s.sh(140,1e9)),(q/2,T-430)],q,h)],'〈':[shape((120,T),(180,T),(62,r0),(180,B),(120,B),(0,r0))],'《':[shape((x+110,T),(x+162,T),(x+54,r0),(x+162,B),(x+110,B),(x,r0)) for x in(0,104)],
        '〔':[s.zig([(140,T-26),(q/2,T-120),(q/2,B+120),(140,B+26)],q)],'‹':[s.zig([(150,r+190),(30,r+40),(150,r-110)],b)],'«':[s.zig([(x+150,r+190),(x+30,r+40),(x+150,r-110)],b) for x in(0,120)]})
    for x,y,z in(('(',')',152),('[',']',140),('{','}',200),('〈','〉',180),('《','》',266),('〔','〕',150),('‹','›',180),('«','»',300)): G[y]=rev(G[x],z)
    G['」']=turn(G['「'],170,B+T); G['¡']=turn(G['!'],t,600); G['¿']=turn(G['?'],n,600)      # 거꾸로 선 부호는 소문자 높이에 매단다
    # 돈, 표, 도형
    y0=r+75; c=W/2; v=40; ln=lambda P,t=v: [s.zig(P+P[1:2],t)]; star=lambda R,q=.42: [(c+R*(1 if i%2==0 else q)*math.sin(i*math.pi/5),y0-14+R*(1 if i%2==0 else q)*math.cos(i*math.pi/5)) for i in range(10)]
    def hollow(P,t=v):
        """꼭짓점을 이은 도형의 테두리"""
        n=len(P); q=[]; sg=1 if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))>0 else -1
        for i in range(n): u=unit(sub(P[i],P[i-1])); w_=unit(sub(P[(i+1)%n],P[i])); m=unit((-u[1]-w_[1],u[0]+w_[0])); q.append(add(P[i],m,sg*t/(m[0]*-u[1]+m[1]*u[0])))
        p=shape(*P); i=shape(*q); i.reverse(); i.draw(p.getPen()); return [p]
    sq=[(18,y0-160),(338,y0-160),(338,y0+160),(18,y0+160)]; tri=[(4,y0-150),(352,y0-150),(c,y0+160)]; dia=[(c,y0-190),(c+170,y0),(c,y0+190),(c-170,y0)]; dn=lambda P:[(x,2*y0-y) for x,y in P]
    G.update({'$':up['S']+[rect(w/2-27,C-20,w/2+27,C+72),rect(w/2-27,-72,w/2+27,20)],'₩':mv(up['W'],24)+[bar(0,3*t+2*(w-2*t)*.86+48,r-6,44),bar(0,3*t+2*(w-2*t)*.86+48,r+124,44)],'€':mv(up['C'],34)+[bar(0,176,r,48),bar(0,176,r+130,48)],
        '£':mv([go('R%f (RT (LT L10'%a)],30)+[bar(0,w+30,h/2),bar(0,176,r)],'¥':G['Y']+[bar(10,f-10,190,44),bar(10,f-10,88,44)],
        '%':s.o(192,424,C-9,68,58)+mv(s.o(192,9,376,68,58),262)+[s.slide(358,C,96,0,400,t=62)],'°':s.o(150,C-220,C-9,48,42),
        '§':[s.O([(161,690),(161,784,95,105),(29,784,95,105),(29,540,95,105),(161,540,95,105),(161,260,95,105),(95,260)],58,50),s.O([(29,110),(29,16,95,105),(161,16,95,105),(161,260,95,105),(29,260,95,105),(29,540,95,105),(95,540)],58,50)],
        '&':[go('R%f (RT (LT (LM cM'%a,n),go('cM (LM (LB (RB R%f'%(r+130),n),bar(n/2-10,n,r),s.limb(n-1,n+50,r,h)],
        '@':[s.O([(304,540),(304,118),(428,118,84,94),(428,730,150,150),(32,730,150,150),(32,-74,150,150),(390,-74)],66,57),s.O([(304,512),(162,512,96,110),(162,118,96,110),(320,118)],66,57)],
        '©':s.o(372,128,C-9,54,48)+mv([z6.go('R484 (RT (LT (L337 (R337 R436')],110),'℗':s.o(372,128,C-9,54,48)+mv([rect(0,312,56,608),z6.go('lt (Rt (R462 l462')],110),'®':s.o(372,128,C-9,54,48)+mv([rect(0,312,56,608),z6.go('lt (Rt (R462 l462'),z6.go('c462 (R462 R312')],110),
        '™':[bar(0,132,C-23,46),rect(42,C-310,90,C)]+mv(s.but(BR=30,RS=74,LS=14).fork(0,C-310,212,C,C-62,46,90,2),164),
        '※':[s.zig([(28,y0-150),(328,y0+150)],v),s.zig([(28,y0+150),(328,y0-150)],v)]+[ell(c+x*130,y0+y*130,34,34) for x,y in((0,1),(0,-1),(1,0),(-1,0))],
        '○':hollow([(c+170*math.cos(i*math.pi/36),y0+170*math.sin(i*math.pi/36)) for i in range(72)]),'●':[ell(c,y0,170,170)],'□':hollow(sq),'■':[shape(*sq)],'△':hollow(tri),'▲':[shape(*tri)],'▽':hollow(dn(tri)),'▼':[shape(*dn(tri))],
        '◇':hollow(dia),'◆':[shape(*dia)],'☆':hollow(star(196),26),'★':[shape(*star(196))],'♥':[shape((c,y0-170),('C',(c-70,y0-90),(c-170,y0-20),(c-170,y0+70)),('C',(c-170,y0+130),(c-128,y0+164),(c-84,y0+164)),('C',(c-44,y0+164),(c-14,y0+138),(c,y0+104)),('C',(c+14,y0+138),(c+44,y0+164),(c+84,y0+164)),('C',(c+128,y0+164),(c+170,y0+130),(c+170,y0+70)),('C',(c+170,y0-20),(c+70,y0-90),(c,y0-170)))],
        '↑':[rect(150-t/2,B,150+t/2,T)]+s.fork(0,T-280,300,T,None,t,235,1,None,1),'→':[p.transform(0,-1,1,0,560,r+150) for p in s.fork(0,-270,300,0,None,66,235,1,None,1)]+[bar(0,556,r,66)],
        '『':[s.O([(214,T-24),(24,T-24,*s.sh(150,1e9)),(24,T-436),(116,T-436),(116,T-116,66,66),(214,T-116),(214,T)],48,48)],
        '【':[shape((0,T),(160,T),('C',(160-90*K,T),(70,T-130*(1-K)),(70,T-130)),(70,B+130),('C',(70,B+130*(1-K)),(160-90*K,B),(160,B)),(0,B))],'、':[s.slide(t/2,40,t/2+56,B+6,-46,100)],'。':s.o(150,B+9,30,42,38)})
    # 꼬리 달린 글자. 기둥이 그대로 내려가다 미끄러지는 꼬리라 이음매에 어깨가 튀어나오지 않는다
    hang=lambda s,x,d=34,y=24: s.tail(x,y,y-182,d)
    for a,b,s,x in(('Ą','A',U,U.w+14-U.t/2),('Ę','E',U,e-U.t/2),('Į','I',U,U.t/2),('ą','a',u,u.w-u.t/2),('ę','e',u,u.w/2+8),('į','i',u,u.t/2),('ų','u',u,u.w-u.t/2)): G[a]=G[b]+[hang(s,x)]
    G['Ţ']=G['T']+[hang(U,U.w/2,-34,-24)]; G['ţ']=G['t']+[hang(u,46+u.t/2,-34,-24)]; G['ς']=[u.go('R%f (RT (LT (Lb (Rb R-150'%(u.C*.7))]
    G['Ŋ']=[U.st(),U.O([(U.w-U.t/2,U.C),(U.w-U.t/2,D+U.h/2,*U.sh(132,130)),(U.w-132,D+U.h/2)],U.t,U.h),U.but(SL=math.radians(42)).slide(U.t/2,U.C,U.w-U.t/2,0,U.C*.735)]
    # 두 줄 화살표. 외줄과 같은 갈래 머리로, 두 가닥이 가랑이 양옆에서 다리 속으로 들어가 사이의 흰 틈이 가랑이처럼 뾰족하게 끝난다
    def two(W,a,z,t,v,o,hm,both=0):
        q=s.geo(0,a,-z,0,None,t,hm,1,1); e=lambda u:W+s.vault(q,u)+t*.4; x0=W/2-2 if both else 0; i,j=o-v/2,o+v/2
        L=[p.transform(0,-1,1,0,W,r+a/2) for p in s.fork(0,-z,a,0,None,t,hm,1,None,1)]+[shape((x0,r+k*i),(e(i),r+k*i),(e(j),r+k*j),(x0,r+k*j)) for k in(1,-1)]; return L+rev(L,W) if both else L
    G['⇒']=two(560,352,280,58,50,48,235); G['⇔']=two(628,336,222,54,50,48,186,1)
    # 비례는 ∞의 왼 고리에 두 팔을 곧게 열고, 긴소리표는 쌍점과 같은 두 줄에 앉힌다
    o=lambda x0,x1,d,R: [(x0,r-d,R,R),(x1,r-d,R,R),(x1,r+d,R,R),(x0,r+d,R,R)]; G['∝']=[pierce(rp(o(0,215,125,107)),rp(o(61,154,63,46))),rp([(310,r-125),(144,r-125,107,107),(144,r+125,107,107),(310,r+125),(310,r+63),(205,r+63,46,46),(205,r-63,46,46),(310,r-63)])]
    G['ː']=[shape((0,430+k),(96,430+k),(48,344+k)),shape((0,0),(48,86),(96,0))]
    # 적분은 두 갈고리 사이를 44 띄워 나란히 세우고, 호는 다른 부호와 같은 굵기의 낮은 활로 둔다
    o=[s.O([(277,457),(277,731,91,131),(153,731,91,131),(153,-201,91,131),(29,-201,91,131),(29,74)],59,62)]; G['∫']=o; G['∬']=o+mv(o,227); G['⌒']=[s.O([(30,r-20),(30,r+84,174,126),(318,r+84,174,126),(318,r-20)],60,56)]
    G['←']=rev(G['→'],560); G['↓']=[p.transform(1,0,0,-1,0,B+T) for p in G['↑']]; G['』']=turn(G['『'],214,B+T); G['】']=rev(G['【'],160)
    # 한글 칸에 맞춘 부호는 그 자리에 두고, 나머지는 한꺼번에 내린다
    BOX='_|/\\()[]{}「」『』〈〉《》〔〕【】、。↑↓'; PAD={'(':(22,6),')':(6,22)}; o={}
    for c,v in G.items():
        if v: v=H.union(v); v=v if c in BOX else v.transform(1,0,0,1,0,-DROP); o[c]=(v,*PAD[c]) if c in PAD else v
    return o
def bent(P,t,foot=None):
    """곧은 토막을 호로 잇는 획. 점은 중심선 (x,y[,R])이고 호의 안팎은 중심이 같다. foot: 마지막 끝을 이 높이에서 가로로 끊는다"""
    q=t/2; n=len(P); D=[unit(sub(b[:2],a[:2])) for a,b in zip(P,P[1:])]; N=lambda d,k: (-d[1]*k,d[0]*k); S={1:[],-1:[]}
    for z in(1,-1):
        c=add(P[0][:2],N(D[0],z*q)); W=S[z]
        for i in range(1,n):
            e=D[i-1]
            if i==n-1: b=add(P[i][:2],N(e,z*q)); b=add(b,e,(foot-b[1])/e[1]) if foot is not None else b; W.append((c,b)); break
            f=D[i]; x=e[0]*f[1]-e[1]*f[0]; g=math.atan2(abs(x),e[0]*f[0]+e[1]*f[1]); R=P[i][2]; T=R*math.tan(g/2); r=R-z*(1 if x>0 else -1)*q; m=4/3*math.tan(g/4)*r
            A,B=add(add(P[i][:2],e,-T),N(e,z*q)),add(add(P[i][:2],f,T),N(f,z*q)); W+=[(c,A),(A,add(A,e,m),add(B,f,-m),B)]; c=B
    W=S[1]+[(S[1][-1][-1],S[-1][-1][-1])]+back(S[-1]); return shape(W[0][0],*[z[1] if len(z)==2 else ('C',*z[1:]) for z in W])
def pierce(p,*q):
    """p에 q의 자리를 뚫는다"""
    turn=lambda p: sum(a[0]*b[1]-b[0]*a[1] for c in p.contours for f in [flatten(c)] for a,b in zip(f,f[1:]+f[:1])); g=turn(p)
    for i in q:
        if turn(i)*g>0: i.reverse()
        i.draw(p.getPen())
    return p
def old(H):
    """옛 낱자. 홑낱자와 키와 굵기가 같다. 겹낱자는 겹받침처럼 세로획 수대로 너비를 나누고, 셋이 들면 속의 흰 틈이 slit을, 낱자 사이가 22를 지키는 데까지만 얇게 한다"""
    l,r,B,T=H.X0,H.X0+H.W,H.Y0,H.Y0+H.H; t,h,g=H.tv,H.th,H.slit; w=B+H.ws*H.H; G={}; Q={**H.HALF,'ㄷ':(1,1.1),'ㅇ':(2,1.1),'ㅿ':(2,1.05),'ㆁ':(2,1.1),'ㆆ':(2,1.1)}
    def one(j,b,t,h):
        x0,y0,x1,y1=b; c=(x0+x1)/2; W=x1-x0
        if j=='ㅿ': return H.jo1('ㅅ',b,t,h)+[rect(x0,y0,x1,y0+h)]      # 반치음. ㅅ의 두 다리를 바닥에서 막는다
        if j=='ㆆ': return [rect(x0,y1-h,x1,y1)]+H.ja('ㅇ',(x0,y0,x1,y1-h-g*.9-H.swell(W,y1-h-y0)),t,h,None)      # 여린히읗. ㅎ에서 장대를 뺀다
        if j=='ㆁ':      # 옛이응. 고리 위에 꼭지가 선다. 외의 목을 뒤집은 것이라 꼭지는 고리의 겉에서 끝난다
            e=y0+(y1-y0)*.72; E=e-y0; F=H.sole('ㅇ',x0,x1,y0,H.foot('ㅇ',W,E,0,h),H.swell(W,E))
            return H.ja('ㅇ',(x0,y0,x1,e),t,h,None)+[rect(c-t/2,e-h*.5,c+t/2,y1)]+[p.transform(1,0,0,-1,0,y0+e) for p in H.neck(c,t,F,y0+h*.5,min(H.NK,(W-t)*.12),(1,-1),y0-(y1-e)*.6,x0,x1)]
        return H.jo1(j,b,t,h)
    def row(p):
        n=sum(Q[a][0] for a in p); q=sum(Q[a][1] for a in p); v,u=H.fit(n,q+.62*(len(p)-1),H.W); d=min(.62*u,g*1.1)
        if len(p)>2: u=max(u,g); d=22; v=(H.W-q*u-d*(len(p)-1))/n
        z=h*(v/t)**.5; k=(H.W-d*(len(p)-1))/(n*v+q*u); x=l; o=[]
        for a in p: e=x+(Q[a][0]*v+Q[a][1]*u)*k; o+=one(a,(x,B,e,T),v,z); x=e+d
        return o
    for j,p in zip('ㅥㅦㅧㅨㅩㅪㅫㅬㅭㅮㅯㅰㅲㅳㅴㅵㅶㅷㅺㅻㅼㅽㅾㆀㆂㆃㆅ','ㄴㄴ ㄴㄷ ㄴㅅ ㄴㅿ ㄹㄱㅅ ㄹㄷ ㄹㅂㅅ ㄹㅿ ㄹㆆ ㅁㅂ ㅁㅅ ㅁㅿ ㅂㄱ ㅂㄷ ㅂㅅㄱ ㅂㅅㄷ ㅂㅈ ㅂㅌ ㅅㄱ ㅅㄴ ㅅㄷ ㅅㅂ ㅅㅈ ㅇㅇ ㆁㅅ ㆁㅿ ㅎㅎ'.split()): G[j]=row(p)
    for j in 'ㆁㆆ': G[j]=one(j,(l,B,r,T),t,h)
    G['ㅿ']=[H.alone('ㅅ'),rect(l,B,r,B+h)]
    # 순경음. 위 닿자의 바닥이 허리선에 앉고, 그 밑에 ㅎ의 고리가 온다
    y=w-h/2
    for j,a in zip('ㅱㅸㅹㆄ','ㅁㅂㅃㅍ'): v,_=H.fit(*H.ROW[a][:2],H.W); G[j]=H.ja(a,(l,y,r,T),v,h,y+(T-y)*H.ws)+H.ja('ㅇ',(l,B,r,y-g*.9-H.swell(H.W,y-g*.9-B)),t,h,None)
    # 겹홀자. ㅘ ㅝ와 같은 자리에 앉힌다. 누운 홀자의 기둥은 허리선에서 끝나거나 허리선에서 시작한다
    ha=h*.96
    for j,u,a in zip('ㆇㆈㆉㆊㆋㆌ','ㅛㅛㅛㅠㅠㅠ','ㅑㅒㅣㅕㅖㅣ'):
        two=a in 'ㅒㅖ'; p1=230 if two else 250 if a=='ㅑ' else 300; x0,x1=(-3,202) if two else (8,222) if a=='ㅑ' else (36,272)
        o=[rect(p1,B,p1+t,T)]+([rect(p1+t+35,B,p1+2*t+35,T)] if two else [])
        inn=a in 'ㅕㅖ'; z=t*(.76 if inn and two else .86); m=(x1-x0-2*z-34)/2; xs=[x0+m+z/2,x1-m-z/2]
        if inn: xs=[x0+22+z/2,x0+22+z*1.5+g]      # ㅕ의 곁줄기가 보 밑으로 들어올 자리를 남긴다
        up=u=='ㅛ'; o.append(rect(x0,B,x1,B+h) if up else rect(x0,w-h/2,x1,w+h/2)); d=(xs[1]-xs[0]-z)/2
        for i,x in enumerate(xs): o.append(H.post(x,B+h if up else w-h/2,w+h*.2 if up else B,z,(x-z/2-x0) if i==0 else d,(x1-x-z/2) if i else d))
        ys=[w,w+ha+H.LL] if up else [(B+y)/2-82,(B+y)/2+82]
        for q in ys:
            if a=='ㅑ': o.append(H.limb(p1+t,p1+t+H.BL,q,ha,H.LL*.8))
            elif a=='ㅒ': o.append(H.cup(p1+t,p1+t+35,q,ha))
            elif inn: o.append(H.limb(p1,max(p1-H.BL,xs[1]+z/2+g),q,ha,60))
        G[j]=o
    return G
def extra(H):
    """그림 글자. 한글 칸 410에 앉히고 장대, 보, 뿌리 호, 갈래로만 짠다"""
    l,r,c,B,T=27,383,205,H.Y0,H.Y0+H.H; t,h=H.tv,H.th; w=B+H.ws*H.H; G={}
    # 맞음표: 갈래를 뒤집어 왼 다리는 허리에서 끊고 오른 다리는 장대로 세운다
    def tick(x0,y0,x1,y1,t,R,m=.4): m=x0+(x1-x0)*m; H_=y1-y0; return [bent([(x0+t/2,y0+H_*.47),(x0+t/2,y0+H_*.33,R),(m,y0)],t,y0),bent([(x1-t/2,y1),(x1-t/2,y0+H_*.66,R),(m,y0)],t,y0)]
    box=lambda x0,y0,x1,y1,v: pierce(rect(x0,y0,x1,y1),rect(x0+v,y0+v,x1-v,y1-v))
    G['✓']=tick(l+18,B,r-18,T,t,210); G['✔']=tick(l,B,r,T,124,230); G['☑']=[box(c-160,190,c+160,510,40)]+tick(c-70,248,c+76,462,40,60,.42)
    G.update(old(H))
    # 음표: 장대 밑에 머리가 앉고, 깃발은 갈래의 한 다리다
    note=lambda x,t,a,b: [rect(x-t,B+b,x,T),ell(x-a,B+b,a,b)]
    G['♩']=note(c+88,68,88,70); G['♪']=note(c+2,68,88,70)+[bent([(c-32,T),(c-32,T-70,170),(c+130,T-330,170),(c+130,T-520)],60)]
    G['♫']=note(l+136,56,68,58)+note(r,56,68,58)+[rect(l+80,T-h,r,T)]; G['♬']=note(l+136,56,68,58)+note(r,56,68,58)+[rect(l+80,T-h,r,T),rect(l+80,T-2*h-34,r,T-h-34)]
    G['♭']=[rect(l+48,B,l+48+t,T),bent([(l+60,w+90),(r-12-t/2,w+90,118),(r-12-t/2,B+215,150),(l+100,B)],t,B)]
    # 전화: 수화기는 양끝이 내려온 보, 몸통은 목이 짧은 ㅗ, 다이얼은 고리
    y=70; e=y+340; hs=rp([(l,e+18),(l,e+194,120,130),(r,e+194,120,130),(r,e+18),(r-96,e+18),(r-96,e+106,30,30),(l+96,e+106,30,30),(l+96,e+18)])
    bd=lambda d: rp([(l+d,y+d),(l+d,e-d,136-d,170-d),(c-52+d,e-d,24,24),(c-52+d,e+78-d),(c+52-d,e+78-d),(c+52-d,e-d,24,24),(r-d,e-d,136-d,170-d),(r-d,y+d)]); o=lambda R: ell(c,y+150,R,R)
    G['☎']=[hs,pierce(bd(0),o(84)),o(38)]; G['☏']=[hs,pierce(bd(0),rp([(l+46,y+46),(l+46,e-46,96,124),(r-46,e-46,96,124),(r-46,y+46)])),pierce(o(76),o(34))]
    # 온천: 대접과 김 세 줄
    G['♨']=[H.O([(l+h/2,w-20),(l+h/2,B+60+h/2,*H.sh(150,1e9)),(r-h/2,B+60+h/2,*H.sh(150,1e9)),(r-h/2,w-20)],h,h)]+[bent([(x,B+h+110+(0 if x==c else 24)),(x,w+30,100),(x-30,w+130,100),(x+30,w+330,100),(x,w+430,100),(x,T-40)],44) for x in(c-70,c,c+70)]
    # 편지
    v=54; G['✉']=[box(l,130,r,570,v),shape((l,570),(l,570-v*1.3),(c,300-v*.65),(r,570-v*1.3),(r,570),(r-v*.9,570),(c,300+v*.65),(l+v*.9,570))]
    # 손: 소매, 주먹, 검지
    f=lambda x,y0,y1: [(x,y1,28,28),(x,y0,28,28)]; k=l+162
    G['☞']=[rect(l,132,l+58,528),rp([(l+86,120,80,90),(l+86,566,120,140),(l+238,566,28,28),(l+238,500),(k,500),(k,474),(r,474,28,28),(r,394,28,28),(k,394),(k,368)]+f(l+262,304,368)+[(k,304),(k,278)]+f(l+256,212,278)+[(k,212),(k,186)]+f(l+240,120,186))]
    G['☜']=[q.transform(-1,0,0,1,2*c,0) for q in G['☞']]
    return {a:H.union(b) for a,b in G.items()}
if __name__=='__main__':
    H=Tower(); proof(H,[(330,'초고층 빌딩 사이로'),(330,'서울 하늘 옷 달'),(330,'뺑흙쐐를값쳇퀴곬'),(120,'다람쥐 헌 쳇바퀴에 타고파 흙값 키스의 고유조건은 입술'),(64,'나는 오늘도 새로운 글꼴을 만들었다 활자의 회색조가 고르지 않으면')],TMP+'/f8.png')
