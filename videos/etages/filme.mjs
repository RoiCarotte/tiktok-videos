// EP=<épisode> node filme.mjs stills t1,t2,... | node filme.mjs video debut fin sortie.mp4
import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';import {spawn} from 'child_process';
const {chromium}=createRequire('/opt/npm-tools/node_modules/playwright/')('playwright');
const T={'.html':'text/html','.js':'text/javascript','.json':'application/json'},rac=process.cwd();
const srv=http.createServer((q,s)=>{const f=path.join(rac,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);s.end();return}s.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});s.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('console',m=>{if(m.type()==='error'||m.type()==='warning')console.log(m.text().slice(0,400))});p.on('pageerror',e=>console.log('ERREUR',e.message));
await p.goto(`http://localhost:${srv.address().port}/scene.html?ep=${process.env.EP}`);await p.waitForFunction('window.pret===1',null,{timeout:90000});
const [,,mode,a,z,out]=process.argv,S=process.env.EP,img=async t=>Buffer.from((await p.evaluate(t=>image(t),t)).split(',')[1],'base64');
if(mode==='stills'){console.log(JSON.stringify(await p.evaluate('infos')));let i=0;const d=Date.now();for(const t of a.split(','))fs.writeFileSync(`st${S}_${String(i++).padStart(2,'0')}.jpg`,await img(+t));console.log('ms/image',(Date.now()-d)/i)}
else{const f=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
  for(let i=+a;i<+z;i++)if(!f.stdin.write(await img(i/30)))await new Promise(r=>f.stdin.once('drain',r));f.stdin.end();const c=await new Promise(r=>f.on('close',r));if(c)process.exit(1)}
await b.close();srv.close();
