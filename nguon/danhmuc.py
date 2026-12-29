import sys;
from may import *
import json,time
TL=(21.036,105.84)
nm=newmoons(jdn(-210,1,1)-.5,jdn(1800,1,1)-.5)
s,m,g,d=frame(nm)
# loc: goc dia tam
c=np.degrees(np.arccos(np.clip((s*m).sum(0)/np.sqrt((s**2).sum(0)*(m**2).sum(0)),-1,1)))
sel=nm[c<1.75]; print(len(nm),len(sel))
out=[]
off=np.arange(-4.5,4.51,1/30)/24
for i in range(0,len(sel),200):
    q=sel[i:i+200]; J=(q[:,None]+off).ravel(); r=local(J,*TL)
    R={k:v.reshape(len(q),-1) for k,v in r.items()}
    for a in range(len(q)):
        jd=q[a]+off; mag=R['mag'][a]; alt=R['alt'][a]
        up=(alt>-0.833)&(mag>0)
        k0=np.argmax(mag); rec=dict(jd=float(q[a]),mt=float(mag[k0]),altmt=float(alt[k0]))
        if up.any():
            idx=np.where(up)[0]; k=idx[np.argmax(mag[idx])]
            rec.update(mag=float(mag[k]),alt=float(alt[k]),ob=float(obsc(R['a'][a][k],R['b'][a][k],R['sep'][a][k])),tt=float(jd[k]),dT=float(R['d'][a][k]))
        out.append(rec)
json.dump(out,open('danhmuc.json','w'))
v=[o for o in out if o.get('mag',0)>0]
print(len(out),len(v),sum(o['mag']>.1 for o in v),sum(o['mag']>.5 for o in v),sum(o['mag']>.9 for o in v))
for o in v:
    if o['mag']>.95:
        L=cal(o['tt']-o['dT']/86400+TL[1]/360); print(L[:3],'%.1fh mag %.3f alt %.0f'%(L[3],o['mag'],o['alt']))
