// node dibujar.js tiempos.json desde hasta fps salida.mp4
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const [,,datos,a,b,fps,sal]=process.argv;
(async()=>{const G=JSON.parse(fs.readFileSync(datos)),n=await chromium.launch({args:['--allow-file-access-from-files']}),p=await n.newPage();let mal;p.on('pageerror',e=>mal=e);
await p.goto('file://'+path.join(__dirname,'teatro.html'));await p.evaluate(g=>prepara(g),G);
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',fps,'-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','22','-threads','1',sal],{stdio:['pipe','inherit','inherit']});
for(let i=+a;i<+b;i++){const x=Buffer.from(await p.evaluate(t=>foto(t),i/fps+1e-4),'base64');if(mal)throw mal;if(!f.stdin.write(x))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();const k=await new Promise(r=>f.on('close',r));await n.close();process.exit(k)})().catch(e=>{console.error(e);process.exit(1)});
