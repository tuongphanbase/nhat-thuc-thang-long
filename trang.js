/* Nhật thực Thăng Long. Mọi hình mặt trời trên trang đều tính tại chỗ từ các yếu tố Bessel trong du-lieu.js. */
(function(){
'use strict';
const $=s=>document.querySelector(s), RAD=Math.PI/180;
const NOI={TL:[21.036,105.84],TA:[34.31,108.86],LD:[34.73,112.6],KK:[32.05,118.78],KP:[34.8,114.35],LA:[30.25,120.17],DD:[39.92,116.4]};
const GIO=['Tý','Sửu','Dần','Mão','Thìn','Tỵ','Ngọ','Mùi','Thân','Dậu','Tuất','Hợi'];
const LOAI={A:'Có thấy thật',B:'Có thấy, sử lệch ngày',C:'Thăng Long không thấy',D:'Không có nhật thực nào',E:'Nguyệt thực chép nhầm',F:'Báo mà không ứng'};
const capCua=y=>y<25?'TA':y<300?'LD':y<600?'KK':y<1127?'KP':y<1276?'LA':y<1368?'DD':y<1421?'KK':'DD';
const tenCap=(c,y)=>({TA:'Trường An',LD:'Lạc Dương',KK:y<600?'Kiến Khang':'Nam Kinh',KP:'Khai Phong',LA:'Lâm An',DD:y<1368?'Đại Đô':'Bắc Kinh'})[c];
const tenTL=y=>y<1010?'Hà Nội':'Thăng Long';
const nam=y=>y>0?'năm '+y:'năm '+(1-y)+' trước Công nguyên';
const namNgan=y=>y>0?''+y:(1-y)+' TCN';
const ngay=d=>`ngày ${d[2]} tháng ${d[1]} ${nam(d[0])}`;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* ---- thiên văn ---- */
function pt(c,h){let s=0;for(let i=c.length-1;i>=0;i--)s=s*h+c[i];return s}
/* h: số giờ tính từ mốc e.ut (giờ quốc tế). Trả về độ khuyết, độ cao, góc giờ, vị trí mặt trăng so với mặt trời */
function xem(e,noi,h){
  const b=e.b,[la,lo]=NOI[noi],f=la*RAD;
  const x=pt(b[0],h),y=pt(b[1],h),d=pt(b[2],h)*RAD,H=(pt(b[3],h)+lo)*RAD;
  const u=Math.atan(.99664719*Math.tan(f)),rs=.99664719*Math.sin(u),rc=Math.cos(u);
  const xi=rc*Math.sin(H),eta=rs*Math.cos(d)-rc*Math.cos(H)*Math.sin(d),ze=rs*Math.sin(d)+rc*Math.cos(H)*Math.cos(d);
  const U=x-xi,V=y-eta,m=Math.hypot(U,V),L1=pt(b[4],h)-ze*b[6],L2=pt(b[5],h)-ze*b[7],S=(L1+L2)/2;
  const alt=Math.asin(Math.sin(f)*Math.sin(d)+Math.cos(f)*Math.cos(d)*Math.cos(H))/RAD;
  const q=Math.atan2(Math.sin(H),Math.tan(f)*Math.cos(d)-Math.sin(d)*Math.cos(H)),P=Math.atan2(U,V)-q;
  let hg=H/RAD%360;if(hg>180)hg-=360;if(hg<-180)hg+=360;
  return{mag:(L1-m)/(L1+L2),k:(L1-L2)/(L1+L2),dx:-Math.sin(P)*m/S,dy:-Math.cos(P)*m/S,alt,H:hg};
}
const nho=new Map();
/* lúc khuyết nhiều nhất khi mặt trời còn trên chân trời, và khoảng giờ đáng xem */
function tomtat(k,noi){
  const id=k+noi;if(nho.has(id))return nho.get(id);
  const e=DL.ecl[k];let t={mag:0,h:null},gan={mag:-9,h:0},a=null,z=null;
  const thu=(h)=>{const o=xem(e,noi,h);if(o.mag>gan.mag)gan={mag:o.mag,h};if(o.mag>0){if(a===null||h<a)a=h;if(z===null||h>z)z=h;if(o.alt>-.833&&o.mag>t.mag)t={mag:o.mag,h}}};
  for(let h=-4.5;h<=4.5;h+=.05)thu(h);
  const c=t.h!==null?t.h:gan.h;for(let h=c-.05;h<=c+.05;h+=.004)thu(h);
  const o=a!==null?{a:a-.12,z:z+.12}:{a:gan.h-1.2,z:gan.h+1.2};
  o.thay=t.mag>0;o.mag=t.mag;o.h=o.thay?t.h:gan.h;o.dem=!o.thay&&xem(e,noi,o.h).alt<-.833;
  nho.set(id,o);return o;
}
const giodp=(e,noi,h)=>(((e.ut+.5)%1)*24+h+NOI[noi][1]/15+48)%24;
function hhmm(t){let p=Math.round(t*60)%1440;return String(p/60|0).padStart(2,'0')+':'+String(p%60).padStart(2,'0')}
const canh=t=>'giờ '+GIO[Math.floor(((t+1)%24)/2)];
const pc=m=>m>=1?'che kín':Math.max(1,Math.round(m*100))+'%';

/* ---- hình mặt trời ---- */
let so=0;
function dia(k,noi,them){
  const e=DL.ecl[k],t=tomtat(k,noi||'TL'),o=xem(e,noi||'TL',t.h),id='c'+(++so);
  let s=`<circle class="d-tr" r="16"/>`;
  if(t.thay)s+=`<clipPath id="${id}"><circle r="16.3"/></clipPath><circle class="d-mg" clip-path="url(#${id})" r="0"/>`.replace(/<circle class="d-mg"[^>]*>/,`<g clip-path="url(#${id})"><circle class="d-mg" cx="${(o.dx*16).toFixed(2)}" cy="${(o.dy*16).toFixed(2)}" r="${(o.k*16).toFixed(2)}"/></g>`);
  if(them==='quang')s='<circle r="20.5" fill="#f7b733" opacity=".22"/><circle r="18" fill="#ffe9b3" opacity=".85"/>'+s;
  if(them==='co')s+='<circle class="d-vg" r="19.5"/>';
  return `<svg viewBox="-22 -22 44 44" aria-hidden="true">${s}</svg>`;
}
const rong='<svg viewBox="-22 -22 44 44" aria-hidden="true"><circle class="d-rg" r="17"/></svg>';
const tron='<svg viewBox="-22 -22 44 44" aria-hidden="true"><circle class="d-tr" r="16"/></svg>';
function trang(m){const id='c'+(++so),y=3.7-2*Math.min(m,1.8);return `<svg viewBox="-22 -22 44 44" aria-hidden="true"><clipPath id="${id}"><circle r="16"/></clipPath><circle r="16" fill="#efe7d2"/><g clip-path="url(#${id})"><circle cx="${(y*11.5).toFixed(1)}" cy="${(-y*11.1).toFixed(1)}" r="43" fill="#6b2413"/></g></svg>`}
function hinhRec(r){return r.ng?trang(r.ng[3]):r.k==='D'?tron:(r.k==='C'||r.k==='F')?rong:dia(r.e)}

/* ---- sổ sách ---- */
const REC=DL.rec, theoE=new Map();
REC.forEach((r,i)=>{r.i=i;if(r.e)theoE.set(r.e,r)});
const khoa=Object.keys(DL.ecl).sort((a,b)=>DL.ecl[a].ut-DL.ecl[b].ut);
const coSu=khoa.filter(k=>theoE.has(k));
const viki=w=>'https://zh.wikisource.org/wiki/'+encodeURI(w);
function lich(d){return d[0]>1582||(d[0]===1582&&(d[1]>10||(d[1]===10&&d[2]>14)))?'lịch Gregorius':'lịch Julius'}
function cauNoi(k,noi,ten){
  const e=DL.ecl[k],t=tomtat(k,noi);
  if(t.thay){const g=giodp(e,noi,t.h),m=noi==='TL'?e.m:t.mag;
    let s=m>=1?`mặt trời bị che kín hoặc gần kín lúc ${hhmm(g)}`:`mặt trời khuyết ${pc(m)} bề ngang lúc ${hhmm(g)}`;
    if(m<1&&noi==='TL'&&Math.round(e.r[0]*100)!==Math.round(e.r[1]*100))s+=` (trong sai số: ${Math.round(e.r[0]*100)} đến ${Math.min(100,Math.round(e.r[1]*100))}%)`;
    if(m<.1)s+=', rất khó thấy bằng mắt thường';
    return `${ten}: ${s}.`}
  return t.dem?`${ten}: lúc ấy mặt trời ở dưới chân trời, không thấy gì.`:`${ten}: bóng trăng không chạm tới, mặt trời tròn nguyên.`;
}

/* ---- sân trời ---- */
const st={k:'1434-6-7',noi:'TL',h:0};
const svg=$('#canh'),thanh=$('#gio');
const pha=(a,b,t)=>{t=Math.max(0,Math.min(1,t));const f=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));const x=f(a),y=f(b);return '#'+x.map((v,i)=>Math.round(v+(y[i]-v)*t).toString(16).padStart(2,'0')).join('')};
function mai(cx,y,w,h,t){return `M${cx-w-9} ${y-11}Q${cx-w*.7} ${y-3} ${cx-t} ${y-h}H${cx+t}Q${cx+w*.7} ${y-3} ${cx+w+9} ${y-11}Q${cx+w+2} ${y+3} ${cx+w-12} ${y+4}H${cx-w+12}Q${cx-w-2} ${y+3} ${cx-w-9} ${y-11}Z`}
const hop=(x,y,w,h)=>`M${x} ${y}h${w}v${h}h${-w}Z`;
function cau(x,y,h,ng){let s=`M${x-2} ${y}Q${x+ng*4} ${y-h*.5} ${x-1} ${y-h}h3Q${x+ng*4+4} ${y-h*.5} ${x+3} ${y}Z`;for(const a of [-160,-130,-95,-60,-25,10]){const r=a*RAD,dx=Math.cos(r)*24,dy=Math.sin(r)*18;s+=`M${x} ${y-h}q${dx*.5-2} ${dy-9} ${dx} ${dy+5}q${-dx*.4} ${-9} ${-dx} ${-dy-5}Z`}return s}
/* cổng thành hai tầng mái, tháp nhiều tầng, hàng cau: hình gợi ý, không phải phục dựng */
function bongThanh(W,Y,H,o){
  const c=W/2,z=W<700?.62:1,s=[];
  let p=hop(-10,Y-26,W+20,H-Y+40);
  if(o==='TL'){
    p+=`M${c-120*z} ${Y+20}L${c-104*z} ${Y-66*z}H${c+104*z}L${c+120*z} ${Y+20}Z`;
    p+=hop(c-74*z,Y-92*z,148*z,30*z)+mai(c,Y-90*z,96*z,26*z,56*z)+hop(c-46*z,Y-128*z,92*z,20*z)+mai(c,Y-124*z,66*z,26*z,34*z);
    const x=W*.86;for(let i=0;i<7;i++){const w=(34-i*3.6)*z,y=Y-24-i*21*z;p+=hop(x-w*.72,y-20*z,w*1.44,20*z)+mai(x,y-17*z,w*.98,7*z,w*.7)}p+=`M${x-3} ${Y-168*z}L${x} ${Y-205*z}L${x+3} ${Y-168*z}Z`;
    [.07,.105,.16,.72].forEach((f,i)=>p+=cau(W*f,Y-20,(70+i%3*18)*z,i%2?1:-1));
    s.push(`<path d="M${c-15*z} ${Y+20}v${-44*z}a${15*z} ${15*z} 0 0 1 ${30*z} 0v${44*z}Z" fill="var(--cong)"/>`);
  }else{
    for(let x=0;x<W;x+=26)p+=hop(x,Y-38,15,16);
    p+=`M${c-190*z} ${Y+20}L${c-172*z} ${Y-60*z}H${c+172*z}L${c+190*z} ${Y+20}Z`+hop(c-130*z,Y-88*z,260*z,32*z)+mai(c,Y-86*z,156*z,26*z,120*z)+hop(c-104*z,Y-116*z,208*z,14*z)+mai(c,Y-112*z,126*z,32*z,84*z);
    [-1,1].forEach(d=>{const x=c+d*W*.36;p+=hop(x-40*z,Y-62*z,80*z,50*z)+mai(x,Y-60*z,56*z,24*z,30*z)});
    s.push([-60,0,60].map(d=>`<path d="M${c+d*z-13*z} ${Y+20}v${-40*z}a${13*z} ${13*z} 0 0 1 ${26*z} 0v${40*z}Z" fill="var(--cong)"/>`).join(''));
  }
  return `<path d="${p}" fill="#1b1a17"/>`+s.join('');
}
let khungW=0,khungH=0;
function dungKhung(){
  khungW=svg.clientWidth||1000;khungH=svg.clientHeight||480;
  svg.setAttribute('viewBox',`0 0 ${khungW} ${khungH}`);
  const Y=khungH-44;let sao='',r=7;for(let i=0;i<70;i++){r=(r*16807)%2147483647;const x=r%khungW;r=(r*16807)%2147483647;sao+=`<circle cx="${x}" cy="${r%Math.round(Y*.85)}" r="${i%5?1.1:1.9}"/>`}
  svg.innerHTML=`<defs><linearGradient id="g-troi" x1="0" y1="0" x2="0" y2="1"><stop offset="0"/><stop offset="1"/></linearGradient><clipPath id="g-mt"><circle/></clipPath></defs><rect id="v-troi" width="100%" height="100%" fill="url(#g-troi)"/><g id="v-sao" fill="#ffe9b3">${sao}</g><g id="v-mt"><circle id="v-quang"/><circle id="v-dia"/><g clip-path="url(#g-mt)"><circle id="v-tr"/></g><circle id="v-vien" fill="none" stroke="#1b1a17" stroke-width="1.5" stroke-dasharray="3 6"/></g><g id="v-thanh">${bongThanh(khungW,Y,khungH,st.noi==='TL'?'TL':'cap')}</g>`;
}
function ve(){
  const e=DL.ecl[st.k],noi=st.noi==='TL'?'TL':capCua(e.d[0]),o=xem(e,noi,st.h),W=khungW,H=khungH,Y=H-44;
  const R=Math.max(46,Math.min(104,W*.13,H*.19)),tren=W<760?104:26;
  const cx=W/2+W*.40*Math.max(-1.1,Math.min(1.1,o.H/100)),cy=Y-26-(o.alt/90)*(Y-26-R-tren)-(o.alt>0?R*.55*Math.min(1,o.alt/8):0);
  const dem=Math.max(0,Math.min(1,(4-o.alt)/14)),toi=Math.pow(Math.max(0,Math.min(1,(o.mag-.55)/.45)),2.2)*.82;
  let t1=pha('#f7b733','#c2571c',(14-o.alt)/14),t2=pha('#ffd980','#f39a3c',(16-o.alt)/16);
  t1=pha(pha(t1,'#17151f',dem),'#1d140b',toi);t2=pha(pha(t2,'#573420',dem),'#7a4313',toi);
  const g=svg.querySelectorAll('#g-troi stop');g[0].setAttribute('stop-color',t1);g[1].setAttribute('stop-color',t2);
  svg.style.setProperty('--cong',t2);
  $('#v-sao').setAttribute('opacity',Math.max(dem>.6?(dem-.6)*2.2:0,o.mag>.98?.8:0).toFixed(2));
  const dat=(id,a)=>{const n=$(id);for(const k in a)n.setAttribute(k,typeof a[k]==='number'?a[k].toFixed(2):a[k])};
  $('#v-mt').setAttribute('visibility',o.alt<-7?'hidden':'visible');
  dat('#v-quang',{cx,cy,r:R*1.13,fill:pha('#ffe7ad','#ff9d45',(12-o.alt)/12),opacity:.55*(1-toi)});
  dat('#v-dia',{cx,cy,r:R,fill:pha('#fff8e2','#ffcf7a',(12-o.alt)/12)});
  dat('#g-mt circle',{cx,cy,r:R+.6});
  const m={cx:cx+o.dx*R,cy:cy+o.dy*R,r:o.k*R};dat('#v-tr',m);$('#v-tr').setAttribute('fill','#1b1a17');dat('#v-vien',m);
  $('#v-vien').setAttribute('stroke',dem>.5||toi>.35?'#ffe9b3':'#1b1a17');$('#v-vien').setAttribute('opacity',o.mag>-.4?.55:0);
  const gio=giodp(e,noi,st.h);
  const tt=o.alt<-.833?'mặt trời ở dưới chân trời':o.mag<=0?'mặt trời tròn nguyên':o.mag>=1?'che kín':`khuyết ${pc(o.mag)} bề ngang`;
  $('#dongho').textContent=`${hhmm(gio)}, ${canh(gio)}, ${tt}`;
  thanh.setAttribute('aria-valuetext',$('#dongho').textContent);
}
function datH(h){const t=pham();st.h=Math.max(t.a,Math.min(t.z,h));thanh.value=Math.round((st.h-t.a)/(t.z-t.a)*1000);ve()}
const pham=()=>tomtat(st.k,st.noi==='TL'?'TL':capCua(DL.ecl[st.k].d[0]));
function dungLai(){
  dung();const e=DL.ecl[st.k],y=e.d[0],c=capCua(y),r=theoE.get(st.k),noi=st.noi==='TL'?'TL':c,t=pham(),ten=st.noi==='TL'?tenTL(y):tenCap(c,y);
  $('#ten-tl').textContent=tenTL(y);$('#ten-cap').textContent=tenCap(c,y);
  dungKhung();datH(t.h);
  const kl=t.thay?(t.mag>=1?'che kín mặt trời':`khuyết nhiều nhất ${pc(noi==='TL'?e.m:t.mag)}`):t.dem?'đang là đêm':'không khuyết';
  const D=ngay(e.d);$('#nhan').innerHTML=`<b>${ten}, ${kl}</b>${D[0].toUpperCase()+D.slice(1)}`;
  svg.setAttribute('aria-label',`${ten}, ${ngay(e.d)}: ${kl}`);
  const tinh=`<p class="bat">Tính lại</p><p>${cauNoi(st.k,'TL',tenTL(y))}</p><p>${cauNoi(st.k,c,tenCap(c,y))}</p>`;
  $('#ke').innerHTML=r?`<div><p class="bat">Sử chép, ${esc(r.nh)}</p><p class="han" lang="zh-Hant">${esc(r.h)}</p><p>${esc(r.v)}</p></div><div><h3>${LOAI[r.k]}</h3>${tinh}${r.n?`<p class="bat">Nhận xét</p><p>${esc(r.n)}</p>`:''}</div>`
    :`<div><p class="bat">Sử chép</p><h3>Không có câu nào</h3><p>Đại Việt sử ký toàn thư không ghi nhật thực vào ngày này.</p></div><div>${tinh}</div>`;
  document.querySelectorAll('.mt[aria-current]').forEach(n=>n.removeAttribute('aria-current'));
  const n=document.querySelector(`.mt[data-k="${st.k}"]`);if(n)n.setAttribute('aria-current','true');
}
function mo(k,cuon){st.k=k;st.noi='TL';$('input[name=noi][value=TL]').checked=true;dungLai();try{history.replaceState(null,'','#'+k)}catch(_){}
  if(cuon){$('#troi').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});$('#chay').focus({preventScroll:true})}}
let raf=0,truocT=0;
function dung(){cancelAnimationFrame(raf);raf=0;$('#chay').textContent='Cho chạy';$('#chay').setAttribute('aria-pressed','false')}
function chay(){
  if(raf){dung();return}
  const t=pham();if(st.h>=t.z-.01)datH(t.a);else if(Math.abs(st.h-t.h)<.02)datH(t.a);
  $('#chay').textContent='Dừng';$('#chay').setAttribute('aria-pressed','true');truocT=0;
  const v=(t.z-t.a)/11000;
  const buoc=n=>{if(truocT)datH(st.h+(n-truocT)*v);truocT=n;if(st.h>=t.z-.001){dung();return}raf=requestAnimationFrame(buoc)};
  raf=requestAnimationFrame(buoc);
}
$('#chay').addEventListener('click',chay);
thanh.addEventListener('input',()=>{dung();const t=pham();st.h=t.a+thanh.value/1000*(t.z-t.a);ve()});
document.querySelectorAll('input[name=noi]').forEach(n=>n.addEventListener('change',()=>{st.noi=n.value;dungLai()}));
function ke(d){const u=DL.ecl[st.k].ut,l=d>0?coSu.find(k=>DL.ecl[k].ut>u+1):[...coSu].reverse().find(k=>DL.ecl[k].ut<u-1);mo(l||(d>0?coSu[0]:coSu[coSu.length-1]))}
$('#truoc').addEventListener('click',()=>ke(-1));$('#sau').addEventListener('click',()=>ke(1));
let rs=0;addEventListener('resize',()=>{cancelAnimationFrame(rs);rs=requestAnimationFrame(()=>{if(svg.clientWidth!==khungW||svg.clientHeight!==khungH){dungKhung();ve()}})});
document.addEventListener('click',ev=>{const n=ev.target.closest('[data-k]');if(n)mo(n.dataset.k,true)});

/* ---- tám thế kỷ ---- */
const trongKhoang=khoa.filter(k=>DL.ecl[k].d[0]>=968&&DL.ecl[k].d[0]<=1789);
const ro=trongKhoang.filter(k=>DL.ecl[k].m>=.1),lon=trongKhoang.filter(k=>DL.ecl[k].m>=.9);
const thayRec=k=>theoE.has(k)&&'AB'.includes(theoE.get(k).k);
$('#so-thay').textContent=ro.length;$('#so-ghi').textContent=ro.filter(thayRec).length+' lần';
$('#so-lon').textContent=lon.length;$('#so-lon-ghi').textContent=lon.filter(thayRec).length;
(function(){
  let h='',tk=0;
  for(const k of trongKhoang){const e=DL.ecl[k],r=theoE.get(k);if(!r&&e.m<.1)continue;
    const c=Math.floor((e.d[0]-1)/100)+1;if(c!==tk){if(tk)h+='</div></div>';h+=`<div class="tk"><h3>Thế kỷ ${c}</h3><div class="day">`;tk=c}
    const mat=r&&'CF'.includes(r.k);
    h+=`<button type="button" class="mt${r?' co':''}" data-k="${k}" aria-label="Năm ${e.d[0]}, ${mat?'Thăng Long không thấy':e.m>=1?'che kín':'khuyết '+pc(e.m)}, ${r?'sử có ghi':'sử không ghi'}">${mat?rong:dia(k,'TL',r?'co':'')}${e.d[0]}</button>`}
  $('#hang').innerHTML=h+'</div></div>';
})();

/* ---- năm chuyện ---- */
const nut=(k,s)=>`<button type="button" data-k="${k}">${s}</button>`;
$('#ds-chuyen').innerHTML=[
 [dia('1434-6-7'),'Quan thiên văn báo có vượn đen ăn mặt trời, và báo đúng','先是太史裴時亨密奏，五月初一日有黑猿精啖日',
  `Năm 1434, Thái sử Bùi Thì Hanh tâu kín với vua Lê Thái Tông rằng mồng một tháng 5 sẽ có nhật thực. Tính lại, chiều hôm ấy ở Thăng Long mặt trời khuyết ${pc(DL.ecl['1434-6-7'].m)} bề ngang. Bắc Kinh thì không thấy gì, và bản kỷ của Minh sử năm ấy cũng không chép. Nhiều phần đây là lời báo do người ở Đông Kinh tự tính. Năm sau ông báo lần nữa, lại đúng.`,nut('1434-6-7','Xem năm 1434')+nut('1435-11-20','Xem năm 1435')],
 [rong,'Nhật thực năm 1075: Khai Phong bị mây che, Thăng Long không có gì để thấy','八月庚寅朔，日有食之，雲陰不見',
  'Câu chữ Hán này là của Tống sử: mây che, không thấy. Toàn thư ghi cùng ngày ấy, bỏ mất chuyện mây. Tính lại thì bóng trăng không chạm tới Thăng Long. Vậy câu trong sử ta không thể do người ở đây nhìn trời mà viết, chắc là chép lại từ sách phương Bắc.',nut('1075-9-13','Xem năm 1075')],
 [trang(.41),'Ba lần "nhật thực" vào đêm rằm thật ra là nguyệt thực','九月望，卯時，日食',
  'Nhật thực không thể xảy ra ngày rằm. Nhưng các năm 1632, 1730 và 1772, đúng ngày rằm sử ghi đều có nguyệt thực thật. Lần 1632 còn đúng cả giờ Mão. Hai chữ 月 (mặt trăng) và 日 (mặt trời) viết rất giống nhau. Chưa rõ nhầm từ bản khắc hay từ bản gõ trên mạng.',''],
 [rong,'Năm 1527, báo có nhật thực mà không ứng','五月初一日，司天奏日食，不驗',
  'Sử chép thẳng là lời báo sai. Tính lại, Bắc Kinh thấy mặt trời khuyết gần ba phần mười, còn mép bóng trăng trượt ngay sát Thăng Long. Người tính lịch chỉ hụt một chút.',nut('1527-5-30','Xem năm 1527')],
 [dia('1249-5-14','TL','quang'),'Năm 1249, mặt trời suýt tắt hẳn','夏四月，壬寅，朔日食',
  'Đây là lần che kín nhất trong cả bộ sử, dưới thời Trần Thái Tông. Mép dải nhật thực toàn phần đi sát Thăng Long. Bảng ΔT mới cho kết quả che vừa kín, máy tính của NASA cho kết quả còn sót một vành cực mỏng. Sử chỉ viết đúng hai chữ: nhật thực.',nut('1249-5-14','Xem năm 1249')]
].map(c=>`<article class="cau">${c[0]}<div><h3>${c[1]}</h3><blockquote class="han" lang="zh-Hant">${c[2]}</blockquote><p>${c[3]}</p>${c[4]}</div></article>`).join('');

/* ---- sổ 90 lần ---- */
let loai='';
$('#loc').innerHTML=[['','Tất cả']].concat(Object.entries(LOAI)).map(([k,t])=>`<button type="button" data-l="${k}" aria-pressed="${!k}">${t} (${k?REC.filter(r=>r.k===k).length:REC.length})</button>`).join('');
function chiTiet(r){
  const c=r.cap,y=r.y;let t='';
  if(r.e){const e=DL.ecl[r.e];const D=ngay(e.d);t=`<p>${D[0].toUpperCase()+D.slice(1)}, ${lich(e.d)}.</p><p>${cauNoi(r.e,'TL',tenTL(y))}</p><p>${cauNoi(r.e,c,tenCap(c,y))}</p>`}
  else if(r.ng)t=`<p>Đêm rằm ấy, ${ngay(r.ng)}, có nguyệt thực ${r.ng[3]>=1?'toàn phần':'một phần, khuyết '+Math.round(r.ng[3]*100)+'% bề ngang'}. Không có nhật thực.</p>`;
  else t='<p>Không tìm thấy nhật thực nào khớp với tháng này ở Hà Nội hay kinh đô Trung Hoa.</p>';
  return `<div class="trong"><div><h4>Sử chép</h4><p class="han" lang="zh-Hant">${esc(r.h)}</p><p>${esc(r.v)}</p><p><a href="${viki(r.w)}">${esc(r.q)}, bản chữ Hán</a></p></div><div><h4>Tính lại</h4>${t}${r.e?`<button type="button" data-k="${r.e}">Dựng lại bầu trời</button>`:''}</div><div>${r.tq?`<h4>${esc(r.src)}</h4><p class="han" lang="zh-Hant">${esc(r.tq)}</p>`:''}${r.n?`<h4>Nhận xét</h4><p>${esc(r.n)}</p>`:''}${!r.tq&&!r.n?'<h4>Sử Trung Hoa</h4><p>Chưa có câu đối chiếu.</p>':''}</div></div>`;
}
const boDau=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase();
function veDs(){
  const q=boDau($('#tim').value).split(/[\s,;]+/).filter(Boolean);
  const l=REC.filter(r=>(!loai||r.k===loai)&&q.every(t=>(' '+boDau(namNgan(r.y)+' '+r.nh)).includes(' '+t)||boDau(r.nh).includes('('+t)));
  $('#dem').textContent=l.length?`Đang hiện ${l.length} lần.`:'Không có lần nào khớp. Thử một năm khác hoặc xóa ô tìm.';
  $('#ds').innerHTML=l.map(r=>`<details class="r k-${r.k}" data-i="${r.i}"><summary>${hinhRec(r)}<span class="nam">${namNgan(r.y)}</span><span class="cau-ngan">${esc(r.v)}<span class="doi">${esc(r.nh)}</span></span><span class="kq">${LOAI[r.k]}${r.e&&'AB'.includes(r.k)?', '+pc(DL.ecl[r.e].m):''}</span></summary></details>`).join('');
}
$('#ds').addEventListener('toggle',ev=>{const d=ev.target;if(d.open&&!d.querySelector('.trong'))d.insertAdjacentHTML('beforeend',chiTiet(REC[d.dataset.i]))},true);
$('#loc').addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b)return;loai=b.dataset.l;$('#loc').querySelectorAll('button').forEach(n=>n.setAttribute('aria-pressed',n===b));veDs()});
$('#tim').addEventListener('input',veDs);veDs();

/* ---- sử im lặng ---- */
$('#ds-lang').innerHTML=lon.filter(k=>!theoE.has(k)).map(k=>{const e=DL.ecl[k],t=tomtat(k,'TL');return `<button type="button" class="lon" data-k="${k}">${dia(k)}<b>${e.d[0]}</b>${e.d[2]} tháng ${e.d[1]}, ${hhmm(giodp(e,'TL',t.h))}<br>khuyết ${pc(e.m)}</button>`}).join('');

/* ---- mở trang ---- */
const dau=decodeURIComponent(location.hash.slice(1));
if(DL.ecl[dau])st.k=dau;
dungLai();
if(DL.ecl[dau])requestAnimationFrame(()=>$('#troi').scrollIntoView());
window.NT={xem,tomtat,giodp,hhmm,mo,st};
})();
