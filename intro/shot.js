const {chromium}=require('playwright');(async()=>{const [,,mode,...a]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/i.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(2500);
if(mode=='s'){for(const t of a){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`s${t}.png`})}}
else{const [s,e,fps,dir]=a;for(let i=+s;i<+e;i++){await p.evaluate(t=>render(t),i/+fps);await p.screenshot({path:`${dir}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:96})}}
await b.close()})()
