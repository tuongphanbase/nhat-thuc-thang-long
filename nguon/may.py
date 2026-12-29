# May tinh nhat thuc: DE406 (JPL) + delta-T Morrison, Stephenson, Hohenkerk & Zawilski 2021 (qua skyfield)
import numpy as np, sys, os
from skyfield.api import load
AU=149597870.7; RE=6378.137; RS=696000.0; K=0.2725076; RM=K*RE
D=os.environ.get('DE406','de406')
C={k:np.load(f'{D}/{f}.npy',mmap_mode='r') for k,f in dict(moon='jpl-moon',sun='jpl-sun',emb='jpl-earthmoon').items()}
const=dict((k.decode() if isinstance(k,bytes) else k,v) for k,v in np.load(f'{D}/constants.npy'))
EMRAT=float(const['EMRAT']); J0=float(const['jalpha']); J1=float(const['jomega'])
def cheb(name,jd):
    c=C[name]; n,nc,nk=c.shape
    span=(J1-J0)/n
    x=np.asarray(jd)-J0; i=np.clip((x/span).astype(int),0,n-1); t=2*(x-i*span)/span-1
    if c.shape[1]!=3: raise SystemExit(str(c.shape))
    co=c[i]            # (N,3,nk)
    T=np.zeros((nk,)+t.shape); T[0]=1; T[1]=t
    for k in range(2,nk): T[k]=2*t*T[k-1]-T[k-2]
    return np.einsum('nck,kn->cn',co,T)
def geo(jd):
    jd=np.atleast_1d(np.asarray(jd,float))
    lt=499.004784/86400
    m=cheb('moon',jd-1.282/86400)
    s=(cheb('sun',jd-lt)-cheb('emb',jd-lt)) + cheb('moon',jd-lt)/(1+EMRAT)
    return s,m
ts=load.timescale(builtin=True)
def frame(jd,dT=None):
    """tra ve s,m (km) trong he xich dao that cua ngay, GAST (do), delta T (s)"""
    t=ts.tt_jd(jd); s,m=geo(jd)
    M=t.M
    if M.ndim==2: M=M[:,:,None]
    s=np.einsum('ijn,jn->in',M,s); m=np.einsum('ijn,jn->in',M,m)
    d=np.atleast_1d(t.delta_t); g=np.atleast_1d(t.gast)*15.0
    if dT is not None:
        g=g-(np.asarray(dT)-d)/86400*360.985647; d=np.broadcast_to(np.asarray(dT,float),d.shape)
    return s,m,g,d
def obs(lat,lon,g):
    e2=0.00669437999; la=np.radians(lat); th=np.radians(g+lon)
    N=RE/np.sqrt(1-e2*np.sin(la)**2)
    p=np.array([N*np.cos(la)*np.cos(th),N*np.cos(la)*np.sin(th),N*(1-e2)*np.sin(la)*np.ones_like(th)])
    z=np.array([np.cos(la)*np.cos(th),np.cos(la)*np.sin(th),np.sin(la)*np.ones_like(th)])
    return p,z
def local(jd,lat,lon,dT=None):
    s,m,g,d=frame(jd,dT); p,z=obs(lat,lon,g)
    S=s-p; Mm=m-p
    rs=np.sqrt((S**2).sum(0)); rm=np.sqrt((Mm**2).sum(0))
    us=S/rs; um=Mm/rm
    sep=np.degrees(np.arctan2(np.sqrt((np.cross(us.T,um.T)**2).sum(1)),(us*um).sum(0)))
    a=np.degrees(np.arcsin(RS/rs)); b=np.degrees(np.arcsin(RM/rm))
    alt=np.degrees(np.arcsin((us*z).sum(0)))
    mag=(a+b-sep)/(2*a)
    return dict(sep=sep,a=a,b=b,alt=alt,mag=mag,d=d)
def obsc(a,b,sep):
    if sep>=a+b: return 0.
    if sep<=abs(a-b): return min(1.,(b/a)**2)
    x=np.arccos((sep*sep+a*a-b*b)/(2*sep*a)); y=np.arccos((sep*sep+b*b-a*a)/(2*sep*b))
    return (a*a*x+b*b*y-0.5*np.sqrt((-sep+a+b)*(sep+a-b)*(sep-a+b)*(sep+a+b)))/(np.pi*a*a)
def newmoons(jd0,jd1):
    k=np.arange(np.floor((jd0-2451550.09766)/29.530588861),np.ceil((jd1-2451550.09766)/29.530588861)+1)
    T=k/1236.85
    jd=2451550.09766+29.530588861*k+0.00015437*T**2
    for _ in range(8):
        s,m=geo(jd); t=None
        # hieu hoang kinh trong mat phang hoang dao J2000 gan du (chinh them bang goc cuc tieu sau)
        e=np.radians(23.4392911)
        def lonn(v): return np.degrees(np.arctan2(v[1]*np.cos(e)+v[2]*np.sin(e),v[0]))
        dl=(lonn(m)-lonn(s)+180)%360-180
        jd=jd-dl/12.19
    return jd[(jd>=jd0)&(jd<=jd1)]
def cal(jd):  # JD -> (nam thien van, thang, ngay+le) lich Julius truoc 15/10/1582
    j=np.floor(jd+.5); f=jd+.5-j; j=int(j)
    if j>=2299161:
        al=int((j-1867216.25)/36524.25); A=j+1+al-al//4
    else: A=j
    B=A+1524; Cc=int((B-122.1)/365.25); DD=int(365.25*Cc); E=int((B-DD)/30.6001)
    d=B-DD-int(30.6001*E); mo=E-1 if E<14 else E-13; y=Cc-4716 if mo>2 else Cc-4715
    return y,mo,d,f*24
def jdn(y,m,d,greg=None):
    if greg is None: greg=(y,m,d)>=(1582,10,15)
    a=(14-m)//12; Y=y+4800-a; M=m+12*a-3
    j=d+(153*M+2)//5+365*Y+Y//4
    return j-Y//100+Y//400-32045 if greg else j-32083
CAN='甲乙丙丁戊己庚辛壬癸'; CHI='子丑寅卯辰巳午未申酉戌亥'
def canchi(j): return CAN[(j+9)%10]+CHI[(j+1)%12]
def place_ecl(jdnm,lat,lon,dT=None):
    """quanh soc jdnm (TT): cuc dai khi mat troi tren chan troi. tra ve dict hoac None"""
    n=len(jdnm); off=np.arange(-4.5,4.51,1/12)/24
    J=(jdnm[:,None]+off[None,:]).ravel()
    dd=None if dT is None else np.repeat(np.broadcast_to(dT,(n,)),len(off))
    r=local(J,lat,lon,dd); mag=r['mag'].reshape(n,-1); alt=r['alt'].reshape(n,-1)
    return mag,alt,off
