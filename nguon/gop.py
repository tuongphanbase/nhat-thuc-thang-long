# Gop ghi-chep.tsv + ket qua tinh -> trang/du-lieu.js
import sys,json,os;
from doi import *
G=''

cat=json.load(open(G+'danhmuc.json'))
byday={}
for o in cat: byday[cal(day(o['jd'])-.49)[:3]]=o
HT='Hán thư, Ngũ hành chí';TS='Tống sử, Thiên văn chí';NS='Nguyên sử';MS='Minh sử, Bản kỷ'
# n: (ngay duong|None, loai, nguon TQ, chu Han TQ, ghi chu)
# loai: A thay that; B thay that nhung su lech ngay/thang; C Thang Long khong thay; D khong co nhat thuc nao; E la nguyet thuc; F bao ma khong ung
K={
0:(None,'D',HT,'高帝三年十月甲戌晦日有食之…十一月癸卯晦日有食之','Hai tháng liền cùng có nhật thực là chuyện Hán thư chép, nhưng tính lại chỉ có lần cuối tháng 10. Toàn thư ghi lần tháng 10 ấy là "nguyệt thực"; nguyệt thực không thể rơi vào ngày cuối tháng, nên đó hẳn là chữ 日 chép thành 月.'),
1:(None,'D',HT,'惠帝七年正月辛丑朔日有食之','Hán thư cũng chép, nhưng hôm ấy không nơi nào trên trái đất có nhật thực.'),
2:((-187,7,17),'A',HT,'五月丁卯先晦一日日有食之幾盡','Hán thư nói "gần hết"; Toàn thư nói "hết". Tính lại thì cả Trường An lẫn Hà Nội đều không bị che hết.'),
3:(None,'D',HT,'高后二年六月丙戌晦日有食之','Hán thư cũng chép, nhưng hôm ấy không nơi nào có nhật thực.'),
4:((-177,1,2),'B',HT,'文帝二年十一月癸卯晦日有食之','Hán thư ghi cuối tháng 11, Toàn thư ghi cuối tháng 10. Tính lại thì Hán thư đúng.'),
5:((-177,12,22),'A',HT,'三年十月丁酉晦日有食之',''),
6:(None,'D',HT,'十一月丁卯晦日有食之','Lại một cặp hai tháng liền trong Hán thư. Lần sau không có thật.'),
7:(None,'D',HT,'後四年四月丙辰晦日有食之','Hán thư cũng chép, nhưng hôm ấy không nơi nào có nhật thực.'),
8:((-153,4,5),'C',HT,'景帝三年二月壬午晦日有食之','Ở Trường An, mặt trời mọc lên đã mẻ một chút. Ở Hà Nội lúc ấy còn đêm.'),
9:(None,'D','','','Năm ấy không có nhật thực nào thấy được ở Trường An hay Hà Nội.'),
10:(None,'D',HT,'中二年九月甲戌晦日有食之','Có một nhật thực thật, nhưng ở tháng sau và vào ban đêm của cả Trường An lẫn Hà Nội.'),
11:((-146,11,10),'A',HT,'三年九月戊戌晦日有食之幾盡',''),
12:(None,'D','','','Năm ấy không có nhật thực nào thấy được ở Trường An hay Hà Nội.'),
13:((-143,9,8),'A',HT,'六年七月辛亥晦日有食之','Mặt trời mọc lên đã khuyết gần hết.'),
14:((-142,8,28),'A',HT,'後元年七月乙巳先晦一日日有食之',''),
15:(None,'D',HT,'武帝建元二年二月丙戌朔日有食之','Hán thư ghi mồng một tháng 2. Cả hai ngày đều không có nhật thực.'),
16:((-137,11,1),'A',HT,'三年九月丙子晦日有食之',''),
17:((-133,8,19),'A',HT,'元光元年…七月癸未先晦一日日有食之',''),
18:((-126,4,6),'A',HT,'元朔二年二月乙巳晦日有食之',''),
19:((-121,7,9),'A',HT,'元狩元年五月乙巳晦日有食之',''),
20:((41,4,19),'A','Hậu Hán thư, Ngũ hành chí','十七年二月乙未晦日有蝕之','Mã Viện năm ấy nhận lệnh đem quân sang đánh Hai Bà Trưng.'),
21:((547,2,6),'A','Nam sử, Lương bản kỷ','太清元年春正月己亥朔日有蝕之',''),
22:((993,2,24),'A',TS,'淳化四年二月己未朔日有食之','Chỉ kịp mẻ một góc thì mặt trời lặn. Ở Khai Phong, mặt trời lặn trước khi khuyết.'),
23:((998,5,28),'C',TS,'咸平元年五月戊午朔日有食之','Cả Khai Phong cũng không thấy. Có lẽ nhà Tống chép theo lịch tính sẵn, rồi sử ta chép lại.'),
24:((998,10,23),'C',TS,'咸平元年十月丙戌朔日有食之','Khai Phong thấy mẻ một chút, Hoa Lư và Thăng Long thì bóng trăng trượt ngay bên ngoài.'),
25:((1028,3,29),'C',TS,'天聖六年三月丙申朔日有食之','Khai Phong thấy lúc rạng đông, còn Thăng Long vẫn là đêm. Hai ngày sau Lý Thái Tổ mất.'),
26:((1040,2,15),'B',TS,'康定元年正月丙辰朔日有食之','Đúng tháng Giêng, nhưng mồng một là ngày Bính Thìn. Ngày Đinh Hợi là mồng một của tháng trước đó.'),
27:((1075,9,13),'C',TS,'熈寧八年八月庚寅朔日有食之雲陰不見','Tống sử nói rõ: mây che, không thấy. Ở Thăng Long thì bóng trăng không chạm tới. Vậy câu này không thể là điều có người ở đây nhìn thấy.'),
28:((1183,11,17),'B',TS,'淳熈十年十一月壬戌朔日食於心','Mồng một tháng 11 là Nhâm Tuất (壬戌), sử ta viết Nhâm Ngọ (壬午).'),
29:((1188,8,24),'B',TS,'淳熈十五年八月甲子朔日食於翼','Ngày Giáp Tý đúng, nhưng là tháng 8 chứ không phải tháng 7.'),
30:((1189,2,17),'A',TS,'淳熈十六年二月辛酉朔日有食之陰雲不見','Lâm An, kinh đô nhà Tống, bị mây che. Sử ta lại tả được màu: "đỏ như máu". Chi tiết ấy nghe như của người đã nhìn thấy.'),
31:(None,'D','','','Cả năm 1229 không có nhật thực nào thấy được ở Thăng Long hay Lâm An.'),
32:((1242,9,26),'A',TS,'淳祐二年九月庚辰朔日有食之',''),
33:((1249,5,14),'A',TS,'淳祐九年四月壬寅朔日有食之','Lần che kín nhất trong cả bộ sử. Mép dải nhật thực toàn phần đi sát Thăng Long; trong sai số của phép tính, có thể che hết hoặc còn sót một vành rất mỏng.'),
34:((1260,4,12),'A',TS,'景定元年三月戊辰朔日有食之',''),
35:((1275,6,25),'A',TS,'徳祐元年六月庚子朔日食既星見雞鶩皆歸','"Hết" là ở Lâm An: sao hiện, gà vịt về chuồng. Ở Thăng Long vẫn còn một lưỡi liềm mỏng.'),
36:((1287,11,7),'A',NS,'至元二十四年十月戊午朔日有食之','Quá mỏng, mắt thường gần như không nhận ra nếu không được báo trước.'),
37:((1289,3,23),'A',NS,'至元二十六年三月庚辰朔日有食之','Đại Đô (Bắc Kinh ngày nay) không thấy, Thăng Long thì thấy.'),
38:((1292,1,21),'A',NS,'至元二十九年正月甲午朔日有食之',''),
39:((1343,4,25),'A',NS,'至正三年四月丙申朔日有食之',''),
40:((1346,2,22),'A',NS,'至正六年二月庚戌朔日有食之',''),
41:((1347,2,11),'A',NS,'至正七年正月甲辰朔日有食之',''),
42:((1349,12,10),'C',NS,'至正九年十一月戊午朔日有食之','Lúc ấy ở cả Thăng Long lẫn Đại Đô đều là đêm. Nguyên sử cũng chép, có lẽ theo lịch tính sẵn.'),
43:((1351,5,26),'C',NS,'至正十一年五月己酉朔日有食之','Xảy ra trước khi mặt trời mọc ở cả hai kinh đô.'),
44:((1354,3,25),'A',NS,'至正十四年三月癸亥朔日有食之',''),
45:((1360,5,16),'C',NS,'至正二十年五月丁亥朔日有食之','Xảy ra vào ban đêm ở cả hai kinh đô.'),
46:((1369,6,5),'A',MS,'洪武二年五月甲午朔日有食之','Hai mươi tư ngày sau Trần Dụ Tông mất.'),
47:((1422,1,23),'A',MS,'永樂二十年正月己未朔日有食之',''),
48:((1434,6,7),'A','','','Thái sử báo đúng. Ở Bắc Kinh hôm ấy mặt trời không khuyết, và bản kỷ của Minh sử năm ấy không chép lần nào. Vậy lời báo này nhiều phần là do người ở Đông Kinh tự tính.'),
49:((1435,11,20),'A',MS,'宣德十年十一月戊辰朔日有食之','Lần thứ hai Bùi Thì Hanh báo trước, và lại đúng.'),
50:((1444,11,10),'A',MS,'正統九年十月丙午朔日有食之',''),
51:((1467,3,6),'A',MS,'成化三年二月丁酉朔日有食之',''),
52:(None,'D','','','Đầu năm 1505 không có nhật thực nào thấy được ở Thăng Long hay Bắc Kinh. Bản chữ Hán gõ 湖, mình đọc là 朔 (mồng một).'),
53:(None,'D','','','Cả năm 1511 không có nhật thực nào thấy được ở Thăng Long hay Bắc Kinh.'),
54:((1527,5,30),'F',MS,'嘉靖六年五月丁丑朔日有食之','Sử chép thật thà: báo mà không thấy. Tính lại thì mép bóng trăng trượt ngay sát Thăng Long, còn ở Bắc Kinh mặt trời khuyết gần ba phần mười.'),
55:((1587,10,2),'A',MS,'萬曆十五年九月丁亥朔日當食陰雲不見','Bắc Kinh bị mây che.'),
56:((1590,7,31),'A',MS,'萬曆十八年七月庚子朔日有食之',''),
57:((1594,5,20),'A',MS,'萬曆二十二年四月己酉朔日有食之','Khuyết chưa tới một phần mười, trời lại mưa: khó mà nhìn thấy. Có lẽ chép theo lịch tính sẵn.'),
58:((1596,9,22),'A',MS,'萬曆二十四年閏八月乙丑朔日有食之',''),
59:((1603,5,11),'A',MS,'萬曆三十一年四月丁亥朔日有食之',''),
60:((1615,3,29),'A',MS,'萬曆四十三年三月丁未朔日有食之',''),
61:((1631,10,25),'C',MS,'崇禎四年十月辛丑朔日有食之','Bắc Kinh thấy mẻ một chút, Thăng Long không thấy gì. Triều đình trai giới theo lời báo.'),
62:('n1632','E','','','Ngày rằm không thể có nhật thực. Nhưng đúng rằm ấy có nguyệt thực, đạt mức lớn nhất lúc khoảng 6 giờ sáng, đúng giờ Mão như sử ghi. Vậy 日食 ở đây là 月食 chép nhầm một chữ.'),
63:((1634,3,29),'A',MS,'崇禎七年三月丁亥朔日有食之',''),
64:((1637,1,26),'A',MS,'崇禎十年正月辛丑朔日有食之',''),
65:((1638,1,15),'A','','','Sử ghi ngày cuối tháng Chạp; tính theo thiên văn thì đó đã là ngày sóc.'),
66:((1665,1,16),'B','','','Mồng một tháng 11 (Mậu Tý) không có nhật thực. Nhật thực xảy ra đúng một tháng sau, mồng một tháng Chạp.'),
67:((1666,7,2),'A','','','Ở Bắc Kinh lần này gần như che kín.'),
68:((1669,4,30),'A','','','Sử nói "hết". Tính lại: trăng che 97% bề ngang, còn sót một vành mỏng.'),
69:((1671,9,3),'C','','','Mồng một tháng 8 là Kỷ Mão, không phải Kỷ Dậu. Hôm ấy Bắc Kinh thấy mẻ một chút, Thăng Long không thấy.'),
70:((1676,6,11),'A','','','Khuyết hơn nửa ngay lúc mặt trời sắp lặn.'),
71:((1676,12,5),'B','','','Nhật thực rơi vào tháng 11 theo phép tính, sử ghi tháng Chạp. Bắc Kinh không thấy.'),
72:((1691,2,28),'A','','',''),
73:((1692,2,17),'A','','',''),
74:((1697,4,21),'A','','','Theo phép tính thì đây là tháng 3 nhuận.'),
75:((1700,2,19),'C','','','Lúc ấy mặt trời chưa mọc ở Thăng Long. Bắc Kinh thấy một vết mẻ lúc rạng đông.'),
76:((1720,8,4),'A','','',''),
77:((1730,7,15),'B','','','Mồng một tháng 6 là Mậu Tuất (戊戌), sử viết Giáp Tuất (甲戌).'),
78:('n1730','E','','','Nhâm Tý là ngày rằm tháng ấy, mười bốn ngày sau nhật thực mồng một. Đêm đó có nguyệt thực thật. Vậy 日食 ở đây là 月食 chép nhầm một chữ.'),
79:((1731,7,4),'A','','','Bắc Kinh không thấy lần này.'),
80:((1731,12,29),'A','','','Mặt trời mọc lên đã khuyết một nửa.'),
81:((1735,10,16),'A','','',''),
82:((1746,3,22),'B','','','Mồng một tháng Giêng không có nhật thực. Lần duy nhất thấy được trong năm là mồng một tháng 3.'),
83:(None,'D','','','Đầu năm 1748 không có nhật thực nào thấy được ở Thăng Long hay Bắc Kinh.'),
84:((1751,5,25),'A','','',''),
85:((1752,11,6),'A','','','Bắc Kinh không thấy lần này.'),
86:((1765,8,16),'C','','','Xảy ra vào ban đêm.'),
87:((1770,5,25),'A','','',''),
88:('n1772','E','','','Đinh Mùi là ngày rằm tháng 9. Đêm đó có nguyệt thực toàn phần thật. Vậy 日食 ở đây là 月食 chép nhầm một chữ.'),
89:((1774,9,6),'A','','','Khuyết 96% bề ngang, lúc hơn 7 giờ sáng.'),
}
Q={'NK2':'Ngoại kỷ, quyển 2','NK3':'Ngoại kỷ, quyển 3','NK4':'Ngoại kỷ, quyển 4'}
for i in range(1,20): Q['BK%d'%i]='Bản kỷ, quyển %d'%i
for i in range(1,6): Q['TB%d'%i]='Tục biên, quyển %d'%i
W={'NK':'外紀卷之','BK':'本紀卷之','TB':'續編卷之'}; SO='〇一二三四五六七八九十'
def wiki(q):
    n=int(q[2:]); h=SO[n] if n<=10 else '十'+SO[n-10]
    return '大越史記全書/'+W[q[:2]]+h
def bes(jd0):
    """phan tu Bessel quanh jd0 (TT): da thuc bac 3 theo gio"""
    h=np.arange(-5,5.01,.5); J=jd0+h/24; s,m,g,d=frame(J)
    v=s-m; r=np.sqrt((v**2).sum(0)); dd=np.arcsin(v[2]/r); a=np.arctan2(v[1],v[0])
    al=np.arctan2(m[1],m[0]); dl=np.arcsin(m[2]/np.sqrt((m**2).sum(0))); rm=np.sqrt((m**2).sum(0))/RE
    x=rm*np.cos(dl)*np.sin(al-a); y=rm*(np.sin(dl)*np.cos(dd)-np.cos(dl)*np.sin(dd)*np.cos(al-a))
    z=rm*(np.sin(dl)*np.sin(dd)+np.cos(dl)*np.cos(dd)*np.cos(al-a))
    R=r/RE; ks=RS/RE; f1=np.arcsin((ks+K_)/R); f2=np.arcsin((ks-K_)/R)
    l1=(z+K_/np.sin(f1))*np.tan(f1); l2=(z-K_/np.sin(f2))*np.tan(f2)
    mu=np.unwrap(np.radians(g)-a); mu=np.degrees(mu); mu-=360*np.floor(mu[len(mu)//2]/360)
    P=lambda q,n,k=6: [round(float(c),k) for c in np.polyfit(h,q,n)[::-1]]
    return [P(x,3),P(y,3),P(np.degrees(dd),2,5),P(mu,1,5),P(l1,2),P(l2,2),round(float(np.tan(f1[10])),7),round(float(np.tan(f2[10])),7)]
K_=K_moon=0.2725076
def E(o):
    dT=float(ts.tt_jd(o['jd']).delta_t); ut=o['jd']-dT/86400
    y=cal(ut)[0]
    e=dict(d=list(cal(day(o['jd'])-.49)[:3]),ut=round(ut,5),b=bes(o['jd']),s=round(sigma(y)),m=round(o.get('mag',0),3))
    lo=[see(o['jd'],'TL',k*sigma(y))['mag'] for k in (-2,2)]; e['r']=[round(min(lo+[o.get('mag',0)]),2),round(max(lo+[o.get('mag',0)]),2)]
    return e
rec=[];ecl={}
L=[l.rstrip('\n').split('\t') for l in open(G+'ghi-chep.tsv') if l[0]!='#']; assert len(L)==90==len(K)
for n,l in enumerate(L):
    y,m,lp,ng,cc,q,nh,han,vi=l; d,k,src,tq,note=K[n]
    r=dict(y=int(y),nh=nh,q=Q[q],w=wiki(q),h=han,v=vi,k=k,src=src,tq=tq,n=note,cap=cap(int(y)))
    if isinstance(d,tuple):
        o=byday.get(d)
        assert o,('thieu',n,d)
        key='%d-%d-%d'%d; r['e']=key; ecl[key]=E(o)
        if k in 'AB': assert o.get('mag',0)>0,(n,d)
        else: assert o.get('mag',0)==0,(n,d,o['mag'])
    elif d: r['ng']={'n1632':[1632,10,28,.41],'n1730':[1730,7,29,.31],'n1772':[1772,10,11,1.65]}[d]
    rec.append(r)
used={r['e'] for r in rec if 'e' in r}
for o in cat:
    d=cal(day(o['jd'])-.49)[:3]
    if 968<=d[0]<=1789 and o.get('mag',0)>=.05 and '%d-%d-%d'%d not in ecl: ecl['%d-%d-%d'%d]=E(o)

json.dump(dict(rec=rec,ecl=ecl),open(G+'gop.json','w'),ensure_ascii=False)
open('../du-lieu.js','w').write('// Sinh bằng nguon/gop.py. rec: 90 lần sử chép; ecl: phần tử Bessel (đa thức theo giờ quanh giờ UT "ut")\nconst DL='+json.dumps(dict(rec=rec,ecl=ecl),ensure_ascii=False,separators=(',',':')).replace('},{','},\n{')+';\n')
from collections import Counter
print(Counter(r['k'] for r in rec),len(ecl),os.path.getsize('../du-lieu.js'))
for t in (.05,.1,.5,.9): 
    v=[k for k,e in ecl.items() if 968<=e['d'][0]<=1789 and e['m']>=t]; print(t,len(v),'su chep',sum(k in used for k in v))
print('im lang >.85:',sorted([(k,e['m'],e['r']) for k,e in ecl.items() if 968<=e['d'][0] and e['m']>=.88 and k not in used],key=lambda x:-x[1]))
print('bien do rong:',[(k,ecl[k]['m'],ecl[k]['r']) for k in used if ecl[k]['r'][1]-ecl[k]['r'][0]>.12 or (ecl[k]['m']==0 and ecl[k]['r'][1]>0) or (ecl[k]['m']>0 and ecl[k]['r'][0]==0)])
