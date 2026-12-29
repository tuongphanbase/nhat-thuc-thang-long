import sys,json;
from may import *
f,y0,y1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
cat=[o for o in json.load(open('danhmuc.json')) if o.get('mag',0)>0]
mine={}
for o in cat:
    L=cal(o['tt']-o['dT']/86400+7/24)
    if y0<=L[0]<=y1: mine[(L[0],L[1],L[2])]=(L[3],o['mag'])
seen=set(); dm=[];dt=[]
for l in open(f):
    d,t,m=l.split(); y,mo,da=(lambda p:(int(p[0]),int(p[1]),int(p[2])))(d.rsplit('-',2)); k=(y,mo,da)
    if k not in mine: print('NASA co, minh khong',l.strip()); continue
    seen.add(k); h,mm=mine[k]; dd=mm-float(m); dm.append(dd)
    if t[-1] not in 'rs': 
        p=[int(x) for x in t.split(':')]; dt.append((h-(p[0]+p[1]/60+p[2]/3600))*60)
    if abs(dd)>.02: print('lech',d,m,round(mm,3))
for k in mine:
    if k not in seen: print('minh co, NASA khong',k,mine[k])
print(len(dm),'so; lech do lon: tb %.4f, lon nhat %.4f; lech gio (phut): tb %.1f, lon nhat %.1f'%(np.mean(np.abs(dm)),np.max(np.abs(dm)),np.mean(dt),np.max(np.abs(dt))))
