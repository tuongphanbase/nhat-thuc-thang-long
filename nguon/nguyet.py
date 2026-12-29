import sys;
from doi import *
def lunar(y,m,d,w=1.5):
    j0=jdn(y,m,d)-.5-105.84/360+ .5; J=j0+np.arange(-w,w,1/1440.); dT=float(ts.tt_jd(j0).delta_t); J=J+dT/86400
    s,mo,g,dd=frame(J); rs=np.sqrt((s**2).sum(0)); rm=np.sqrt((mo**2).sum(0))
    c=np.degrees(np.arccos(np.clip(-(s*mo).sum(0)/rs/rm,-1,1)))
    pi_m=np.degrees(np.arcsin(RE/rm)); pi_s=np.degrees(np.arcsin(RE/rs)); ss=np.degrees(np.arcsin(RS/rs)); sm=np.degrees(np.arcsin(RM/rm))
    U=1.02*(0.998340*pi_m+pi_s-ss); mag=(U+sm-c)/(2*sm); k=int(np.argmax(mag))
    p,z=obs(21.036,105.84,g); v=mo-p; alt=np.degrees(np.arcsin((v*z).sum(0)/np.sqrt((v**2).sum(0))))
    L=lambda q:J[q]-dT/86400+105.84/360
    up=np.where((mag>0))[0]; f=lambda q:'%d-%d-%d %s %.2fh'%(*cal(L(q))[:3],canchi(int(np.floor(L(q)+.5))),cal(L(q))[3])
    print('ram',(y,m,d),'umbral mag %.3f'%mag[k],f(k),'alt %.0f'%alt[k], ('bat dau '+f(up[0])+' alt %.0f'%alt[up[0]]+' het '+f(up[-1])+' alt %.0f'%alt[up[-1]]) if len(up) else '')
lunar(1632,10,28); lunar(1730,7,29); lunar(1772,10,11); lunar(1999,7,28); lunar(1444,11,25);lunar(1444,10,26)
for d in ((1632,10,28),(1730,7,29),(1772,10,11)): print(d,canchi(jdn(*d)))
