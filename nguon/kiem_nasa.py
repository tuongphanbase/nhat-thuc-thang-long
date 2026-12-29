# So voi NASA JavaScript Solar Eclipse Explorer (Espenak & O'Byrne) tai Ha Noi, dung cung delta-T cua NASA de so rieng phan thien van
import sys;
from may import *
def dTn(y):
    u=y/100
    if y<500: return 10583.6-1014.41*u+33.78311*u**2-5.952053*u**3-0.1798452*u**4+0.022174192*u**5+0.0090316521*u**6
    u=(y-1000)/100; return 1574.2-556.01*u+71.23472*u**2+0.319781*u**3-0.8503463*u**4-0.005050998*u**5+0.0083572073*u**6
for f in sys.argv[1:]:
    a=[];b=[]
    for l in open(f):
        d,t,m=l.split(); y,mo,da=[int(x) if i else int(x) for i,x in enumerate(d.rsplit('-',2))]
        if t[-1] in 'rs': continue
        p=[int(x) for x in t.split(':')]; ut=jdn(y,mo,da)-.5+(p[0]+p[1]/60+p[2]/3600-7)/24
        dt=dTn(y+(mo-.5)/12); g=ut+dt/86400+np.arange(-20,20.01,.1)/1440
        r=local(g,21.03611,105.84,dt); k=np.argmax(r['mag']); a.append((g[k]-ut-dt/86400)*1440); b.append(r['mag'][k]-float(m))
    print(f,len(a),'lan; gio lech tb %.2f lon nhat %.2f phut; do lon lech tb %.4f lon nhat %.4f'%(np.mean(np.abs(a)),np.max(np.abs(a)),np.mean(np.abs(b)),np.max(np.abs(b))), 'dT minh/NASA', float(ts.tt(y,6,1).delta_t),dTn(y))
