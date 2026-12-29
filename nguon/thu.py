import sys;
from may import *
print({k:v.shape for k,v in C.items()},EMRAT,J0,J1)
# 11/8/1999 cuc dai tai Bucharest-ish; 24/10/1995 Phan Thiet toan phan; Hanoi 1995
import numpy as np
def mx(y,m,d,lat,lon,h0=0,dT=None):
    j=jdn(y,m,d)-.5+h0/24
    t=j+np.arange(0,1,1/86400*20)
    r=local(t,lat,lon,dT); i=np.argmax(r['mag']); u=t[i]-r['d'][i]/86400
    c=cal(u); print(y,m,d,(lat,lon),'mag %.4f obsc %.3f alt %.1f UT %s h=%.3f dT %.0f'%(r['mag'][i],obsc(r['a'][i],r['b'][i],r['sep'][i]),r['alt'][i],c[:3],c[3],r['d'][i]))
mx(1995,10,24,10.93,108.1); mx(1995,10,24,21.036,105.84); mx(2009,7,22,21.036,105.84); mx(2024,4,8,25.29,-104.14); mx(1715,5,3,51.5,-0.12)
print(canchi(jdn(2000,1,1)))
