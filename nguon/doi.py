import sys,json;
from may import *
P={'TL':(21.036,105.84),'TA':(34.31,108.86),'LD':(34.73,112.6),'KK':(32.05,118.78),'KP':(34.8,114.35),'LA':(30.25,120.17),'DD':(39.92,116.4)}
def cap(y):
    return 'TA' if y<25 else 'LD' if y<300 else 'KK' if y<600 else 'KP' if y<1127 else 'LA' if y<1276 else 'DD' if y<1368 else 'KK' if y<1421 else 'DD'
def sunlon(jd):
    # hoang kinh bieu kien cua ngay
    from skyfield.framelib import ecliptic_frame
    s,m=geo(jd); t=ts.tt_jd(jd); R=ecliptic_frame.rotation_at(t)
    if R.ndim==2: R=R[:,:,None]
    v=np.einsum('ijn,jn->in',R,s); return np.degrees(np.arctan2(v[1],v[0]))%360
def day(jdt,lon=105.84):
    dT=float(ts.tt_jd(jdt).delta_t); return int(np.floor(jdt-dT/86400+lon/360+.5))
def months(Y):
    """thang am lich kieu dinh khi quanh nam Y (thien van): list (thang,nhuan,jd soc)"""
    out={}
    for yy in (Y-1,Y,Y+1):
        nm=newmoons(jdn(yy-1,11,1),jdn(yy+1,1,20)); d=[day(x) for x in nm]
        g=np.arange(jdn(yy-1,11,1),jdn(yy+1,1,20)); L=sunlon(g-.5-105.84/360+ts.tt_jd(jdn(yy,1,1)).delta_t/86400)
        seg=(L//30).astype(int); zq=lambda a,b:[seg[k-g[0]+1] for k in range(a,b) if k-g[0]+1<len(seg) and seg[k-g[0]+1]!=seg[k-g[0]]]
        Z=[zq(d[i],d[i+1]) for i in range(len(d)-1)]
        i0=[i for i,z in enumerate(Z) if 9 in z][0]; i1=[i for i,z in enumerate(Z) if 9 in z][-1]
        leap=(i1-i0)==13; mth=11; used=False
        for i in range(i0,i1):
            lp=0
            if i>i0:
                if leap and not used and not Z[i]: lp=1;used=True
                else: mth=mth%12+1
            yr=yy-1 if i-i0<2+(used and i-i0==2 and mth==12) and mth>=11 else yy
            out[round(float(nm[i]),2)]=(yr,mth,lp,float(nm[i]))
    return sorted(out.values(),key=lambda r:r[3])
def sigma(y):
    t=(y-1820)/100
    return .8*t*t if y<1200 else 31-(y-1200)*.11 if y<1300 else 20 if y<1600 else 20-(y-1600)*.15 if y<1700 else 5 if y<1750 else 3
off=np.arange(-4.5,4.51,1/60)/24
def see(jds,pl,ddT=0):
    d=float(ts.tt_jd(jds).delta_t)+ddT; J=jds+off; r=local(J,*P[pl],dT=d)
    up=(r['alt']>-.833)&(r['mag']>0); k=int(np.argmax(r['mag']))
    o=dict(mt=round(float(r['mag'][k]),4),altmt=round(float(r['alt'][k]),1),htt=round(((J[k]-d/86400+P[pl][1]/360+.5)%1)*24,2))
    if up.any():
        i=np.where(up)[0]; k=int(i[np.argmax(r['mag'][i])]); lt=lambda q:round(((J[q]-d/86400+P[pl][1]/360+.5)%1)*24,2)
        o.update(mag=round(float(r['mag'][k]),4),ob=round(float(obsc(r['a'][k],r['b'][k],r['sep'][k])),4),alt=round(float(r['alt'][k]),1),h=lt(k),h0=lt(i[0]),h1=lt(i[-1]))
    else: o['mag']=0
    return o
if __name__=='__main__':
    res=[]
    for n,l in enumerate(x for x in open('ghi-chep.tsv') if x[0]!='#'):
        y,m,lp,ng,cc,q,nh,han,vi=l.rstrip('\n').split('\t'); y,m,lp=int(y),int(m),int(lp)
        M=months(y); want=[r for r in M if (r[1]==m) and r[0]==(y-1 if (y<=-104 and m>=10 and q=='NK2' and n!=0) or (n==0) else y)]
        # n==0: nam 3 Han Cao To cung bat dau tu thang 10
        ix=[M.index(r) for r in want]; print('\n#%d'%n,y,m,'nhuan' if lp else '',ng,cc,q,han[:28])
        for i in sorted({j for k in ix for j in (k-1,k,k+1,k+2)}):
            if i>=len(M): continue
            r=M[i]; D=day(r[3]); c=cal(D-.5+.01); a=see(r[3],'TL'); b=see(r[3],cap(y))
            if a['mt']>0 or b['mt']>0 or i in ix or canchi(D)==cc:
                print('  %s T%d%s %d-%d-%d %s%s | TL %.3f alt %s h %s (max %.3f @%.0f) | %s %.3f h %s'%(r[0],r[1],'n' if r[2] else '',*c[:3],canchi(D),' <==' if canchi(D)==cc else '',a['mag'],a.get('alt','-'),a.get('h','-'),a['mt'],a['altmt'],cap(y),b['mag'],b.get('h','-')))
