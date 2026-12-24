import http from 'http';import fs from 'fs';import{spawn}from'child_process';
const[dir,out,arg]=process.argv.slice(2);const base='build/film';fs.mkdirSync(out,{recursive:true});
const J=arg?1:4;let done=0;const kids=[];
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);
 if(q.method==='POST'){const c=[];q.on('data',d=>c.push(d));q.on('end',()=>{const b=Buffer.concat(c);if(u==='/done'){console.log(b.toString());r.end();if(++done===J){kids.forEach(k=>k.kill());setTimeout(()=>process.exit(0),300)}}else if(u==='/err'){console.log('ERR',b.toString());r.end()}else{const n=u.slice(3);fs.writeFileSync(`${out}/${/^\d+$/.test(n)?n.padStart(5,'0'):n}.jpg`,b);r.end()}});return}
 const f=base+u;if(!f.startsWith(base)||!fs.existsSync(f)){r.statusCode=404;return r.end()}
 r.setHeader('content-type',f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream');fs.createReadStream(f).pipe(r)}).listen(0,()=>{const p=srv.address().port;
 for(let i=0;i<J;i++){const u=`http://localhost:${p}/page.html?dir=${dir}&`+(arg?`list=${arg}`:`a=${i}&st=${J}`);
 const k=spawn('google-chrome',['--headless=new','--no-sandbox','--no-proxy-server','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-timer-throttling',`--user-data-dir=build/film/prof${p}_${i}`,'--enable-logging=stderr','--window-size=900,1100',u],{stdio:['ignore','ignore','pipe']});
 k.stderr.on('data',d=>{for(const l of d.toString().split('\n'))if(/CONSOLE/.test(l)&&!/GPU stall|GL Driver/.test(l))console.log(l.slice(0,300))});kids.push(k)}});
