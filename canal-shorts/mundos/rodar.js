// node rodar.js carpeta tiempos.json escala fps desde hasta salida.mp4   ·   ... escala hoja salida.jpg t1,t2,...   ·   ... escala foto salida.jpg t (sin subtítulos, para la miniatura)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const [,,car,datos,esc,...R]=process.argv,D=__dirname+'/';
const lee=f=>fs.readFileSync(D+f,'utf8');
(async()=>{const G=JSON.parse(fs.readFileSync(datos)),w=Math.round(1080*esc/2)*2,h=Math.round(1920*esc/2)*2,com=lee('comun.glsl');
const peli=fs.readFileSync(path.join(car,'pelicula.js'),'utf8'),ME=(peli.match(/^\/\/ mundos: (.*)$/m)||[,'cielo monstruo tunel lunas ojo'])[1].split(' '),Fu={};
for(const m of ME)Fu[m]=m=='monstruo'?com+'\n#define MONSTRUO\n'+lee('cielo.glsl'):com+(['cielo','tunel','lunas','ojo'].includes(m)?lee(m+'.glsl'):lee('cabeza.glsl')+lee(m+'.glsl')+lee('marco.glsl'));
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']}),p=await b.newPage();let mal;p.on('pageerror',e=>mal=e);await p.goto('file://'+D+'mundos.html');
await p.addScriptTag({content:(/^\/\/ mundos:/m.test(peli)?lee('ayudas.js'):'')+peli});await p.addScriptTag({content:lee('letras.js')});await p.evaluate(([f,w,h,G])=>prepara(f,w,h).then(()=>arranca(G)),[Fu,w,h,G]);
const foto=(t,q)=>p.evaluate(([t,q])=>{cuadro(t);return K.toDataURL('image/jpeg',q).split(',')[1]},[t,q]);
if(R[0]=='foto'){fs.writeFileSync(R[1],Buffer.from(await p.evaluate(t=>{const x=guia(t);pinta(x.capas,x.mez,x.post,1);return K.toDataURL('image/jpeg',.93).split(',')[1]},+R[2]),'base64'));await b.close();return}
if(R[0]=='hoja'){const I=[];for(const t of R[2].split(',')){const a=Date.now();I.push(await foto(+t,.85));process.stdout.write(t+':'+(Date.now()-a)+' ')}
 const n=Math.min(8,I.length),q=await b.newPage({viewport:{width:270*n,height:480*Math.ceil(I.length/n)}});await q.setContent('<body style="margin:0;font-size:0">'+I.map(i=>`<img width=270 height=480 src="data:image/jpeg;base64,${i}">`).join(''));await q.waitForTimeout(400);await q.screenshot({path:R[1],type:'jpeg',quality:90});await b.close();return}
const [fps,a,z,sal]=R,f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',fps,'-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','17','-threads','2',sal],{stdio:['pipe','inherit','inherit']});
for(let i=+a;i<+z;i++){const x=Buffer.from(await foto(i/fps+1e-4,.96),'base64');if(mal)throw mal;if(!f.stdin.write(x))await new Promise(r=>f.stdin.once('drain',r));if(i%60==0)console.log(i)}
f.stdin.end();const k=await new Promise(r=>f.on('close',r));await b.close();process.exit(k)})().catch(e=>{console.error(e.message.slice(0,900));process.exit(1)});
