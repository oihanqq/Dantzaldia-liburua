const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const g=JSON.parse(fs.readFileSync(process.argv[2])),fps=+process.argv[3],b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage();
await p.goto('file://'+path.join(__dirname,'escena.html'));await p.evaluate(g=>prepara(g),g);const n=Math.ceil(g.dur*fps);
for(let i=0;i<n;i+=15)for(const f of await p.evaluate(([a,b,f])=>lote(a,b,f),[i,Math.min(n,i+15),fps]))if(!process.stdout.write(Buffer.from(f,'base64')))await new Promise(r=>process.stdout.once('drain',r));
await b.close()})().catch(e=>{console.error(e);process.exit(1)});
