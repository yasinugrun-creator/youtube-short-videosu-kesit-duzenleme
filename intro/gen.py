import json,os
ic={k:open(f'ic/{k}.svg').read().split(' d="')[1].split('"')[0] for k in('youtube','kick','instagram')}
v=json.load(open('videos.json')) if os.path.exists('videos.json') else [dict(thumb='',title=f'ÖRNEK VİDEO BAŞLIĞI {i+1}',meta='1 B görüntüleme • 1 ay önce',dur='12:34') for i in range(18)]
IG=os.environ.get('IG','yugrun')
open('i.html','w').write('''<!doctype html><meta charset=utf8><style>
@font-face{font-family:R;src:url(Rb.ttf);font-weight:100 900}@font-face{font-family:P;src:url(P.ttf)}
*{box-sizing:border-box;margin:0}body{width:1920px;height:1080px;overflow:hidden;background:#0f0f0f;font-family:R;color:#f1f1f1;position:relative}
#g{position:absolute;left:24px;top:0;width:1872px;display:grid;grid-template-columns:repeat(3,1fr);gap:0 18px;filter:blur(1.2px) brightness(.8);will-change:transform}
.c{height:500px}.t{height:344px;border-radius:16px;background:linear-gradient(135deg,#333,#555) center/cover;position:relative}
.d{position:absolute;right:10px;bottom:10px;background:#000c;border-radius:6px;padding:3px 8px;font-size:20px;font-weight:600}
h3{font-size:27px;line-height:34px;margin:14px 30px 6px 0;font-weight:700;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;height:auto}.m{font-size:22px;color:#aaa}
#gl{position:absolute;left:405px;top:200px;width:1110px;height:624px;border-radius:14px}
#f{position:absolute;left:405px;top:200px;width:1110px;height:624px;background:#00ff00;border:7px solid #fff;border-radius:14px}
#b{position:absolute;left:0;top:870px;width:1920px;height:160px}
.p{position:absolute;left:50%;top:80px;display:flex;align-items:center;gap:20px;background:#0b0b0b;border-radius:60px;height:100px;padding:0 44px 0 14px;font:46px P;white-space:nowrap}
.i{width:72px;height:72px;border-radius:20px;display:grid;place-items:center}
.r{position:absolute;top:80px;border-radius:50%;width:100px;height:100px;background:#fff;display:grid;place-items:center}
#s{position:absolute;left:960px;top:80px;width:350px;height:100px;border-radius:14px;display:flex;align-items:center;justify-content:center;gap:16px;font:42px P}
.k{position:absolute;border-radius:50%}
</style><div id=g></div><div id=gl></div><div id=f></div><div id=b>
<div class=p id=kk style="box-shadow:-6px 6px 0 #9146ff"><div class=i style="background:#fff"><svg width=48 viewBox="0 0 24 24" fill=#0b0b0b><path d="KICK"/></svg></div>yugrun</div>
<div class=p id=ig style="box-shadow:-6px 6px 0 #ff2e74"><div class=i style="background:linear-gradient(45deg,#feda75,#fa7e1e 25%,#d62976 55%,#962fbf 80%,#4f5bd5)"><svg width=50 viewBox="0 0 24 24" fill=#fff><path d="INSTA"/></svg></div>IGNAME</div>
<div class=r id=l><svg width=58 viewBox="0 0 24 24"><path d="M1 21h4V9H1v12zm22-11c0-1.1-.9-2-2-2h-6.31l.95-4.57.03-.32c0-.41-.17-.79-.44-1.06L14.17 1 7.59 7.59C7.22 7.95 7 8.45 7 9v10c0 1.100.9 2 2 2h9c.83 0 1.54-.5 1.84-1.22l3.02-7.05c.09-.23.14-.47.14-.73v-2z"/></svg></div>
<div id=s><svg width=58 viewBox="0 0 24 24"><path d="YT"/></svg><span></span></div>
<div class=r id=n><svg width=60 viewBox="0 0 24 24"><path d="M12 22c1.1 0 2-.9 2-2h-4c0 1.100.89 2 2 2zm6-6v-5c0-3.070-1.640-5.640-4.500-6.320V4c0-.83-.67-1.500-1.500-1.500s-1.500.67-1.500 1.500v.68C7.630 5.360 6 7.920 6 11v5l-2 2v1h16v-1l-2-2z"/></svg></div>
<div id=pt></div><svg id=cu style="position:absolute;filter:drop-shadow(0 3px 3px #0008)" width=54 viewBox="0 0 24 24"><path d="M4 1l15 12-6.500.8 3.600 7.200-3 1.500-3.500-7.300L4 19z" fill=#fff stroke=#111 stroke-width=1.300 /></svg></div>
<script>const V=DATA,D=20,$=i=>document.getElementById(i);
const rows=Math.ceil(V.length/3),H=rows*500,n=[];for(let r=0;r<rows*2+4;r++)for(let c=0;c<3;c++)n.push(V[((r%rows)*3+c)%V.length]);
n.forEach(v=>{const e=document.createElement('div');e.className='c';e.innerHTML='<div class=t><div class=d></div></div><h3></h3><div class=m></div>';if(v.thumb)e.querySelector('.t').style.backgroundImage=`url(${v.thumb})`;const d=e.querySelector('.d');v.dur?d.textContent=v.dur:d.remove();e.querySelector('h3').textContent=v.title;e.querySelector('.m').textContent=v.meta;$('g').append(e)});
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),eo=x=>1-(1-cl(x))**3,bk=x=>{x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2},io=x=>{x=cl(x);return x*x*(3-2*x)};
const vis=(t,a,b)=>t<a||t>b?0:Math.min(bk((t-a)/.45),1-io((t-b+.3)/.3));
const click=(t,a)=>1-.13*Math.max(0,1-Math.abs(t-a)/.12);
window.render=t=>{
 $('g').style.transform=`translateY(${-(t/D*H)}px)`; // tam tur: kusursuz dongu
 const pu=.75+.25*Math.sin(t*Math.PI*2/2.5),h=(t/D*360*1+265)%360;
 $('gl').style.boxShadow=`0 0 0 6px hsl(${h=285+25*Math.sin(t/D*Math.PI*2)},100%,60%),0 0 ${40*pu}px 14px hsl(${h},100%,55%),0 0 ${110*pu}px 20px hsla(${h},100%,50%,.7)`;
 for(const [id,a,b] of [['kk',.8,5],['ig',5.4,9.600]]){const s=vis(t,a,b);$(id).style.transform=`translate(-50%,-50%) scale(${s})`;$(id).style.opacity=s>0?1:0}
 const A=10.200,B=18.600,L=12,S=14,N=16,s=(d)=>vis(t,A+d,B+d*.5);
 const like=t>=L,sub=t>=S,bel=t>=N;
 $('l').style.cssText+=`;left:715px;transform:translate(-50%,-50%) scale(${s(0)*click(t,L)})`;$('l').firstChild.style.fill=like?'#1778f2':'#8a8a8a';
 $('s').style.cssText+=`;transform:translate(-50%,-50%) scale(${s(.12)*click(t,S)});background:${sub?'#cc0000':'#fff'};color:${sub?'#fff':'#111'}`;
 $('s').firstChild.style.fill=sub?'#fff':'#f00';$('s').lastChild.textContent=sub?'TEŞEKKÜRLER':'ABONE OL';$('s').style.fontSize=sub?'32px':'42px';
 $('n').style.cssText+=`;left:1205px;transform:translate(-50%,-50%) scale(${s(.24)*click(t,N)})`;$('n').firstChild.style.fill=bel?'#ffa800':'#8a8a8a';
 $('n').firstChild.style.transform=`rotate(${bel?26*Math.sin((t-N)*26)*Math.exp(-(t-N)*2.200):0}deg)`;
 const K=[[A+.8,1330,230],[L-.2,725,95],[L+.4,725,95],[S-.2,1050,100],[S+.4,1050,100],[N-.2,1215,95],[N+.5,1215,95],[N+1.300,1400,260]];let x=1330,y=260;
 for(let i=0;i<K.length-1;i++)if(t>=K[i][0]){const p=io((t-K[i][0])/(K[i+1][0]-K[i][0]));x=K[i][1]+(K[i+1][1]-K[i][1])*p;y=K[i][2]+(K[i+1][2]-K[i][2])*p}
 const cv=t>A+.8&&t<N+1.300?1:0;$('cu').style.cssText+=`;left:${x}px;top:${y}px;opacity:${cv};transform:scale(${Math.min(click(t,L),click(t,S),click(t,N))})`;
 let o='';for(const [T,cx,col] of [[L,715,'#1778f2'],[S,960,'#ff2b2b'],[N,1205,'#ffa800']]){const p=(t-T)/.7;if(p>0&&p<1)for(let i=0;i<12;i++){const a=i*Math.PI/6+.2,q=eo(p),z=13*(1-p),R=(cx==960?85+130*q:50+70*q);o+=`<div class=k style="left:${cx+Math.cos(a)*R*(cx==960?1.500:1)-z/2}px;top:${80+Math.sin(a)*R*(cx==960?.55:1)-z/2}px;width:${z}px;height:${z}px;background:${col}"></div>`}}$('pt').innerHTML=o;
};render(0)</script>'''.replace('KICK',ic['kick']).replace('INSTA',ic['instagram']).replace('YT',ic['youtube']).replace('IGNAME',IG).replace('DATA',json.dumps(v,ensure_ascii=False).replace('<','\\u003c')).replace("let o=''","let o=''").replace('const pu','let pu').replace(',h=(t/D*360*1+265)%360',',h'))
