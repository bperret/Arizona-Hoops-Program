// Opens index.html in jsdom (no real browser), visits every page and returns a list of problems.
// It catches crashes and bad text. It cannot see layout: use a real browser for that.
const fs=require('fs'),path=require('path'),vm=require('vm');
const {JSDOM,VirtualConsole}=require('jsdom');
module.exports=async function smoke(dir,pages){
  const bad=[];
  let html=fs.readFileSync(path.join(dir,'index.html'),'utf8');
  // Syntax first, so a typo gives a clear message.
  const js=/<script(?![^>]*\b(?:src|type)=)[^>]*>([\s\S]*?)<\/script>/g;
  for(const m of html.matchAll(js)) try{new vm.Script(m[1])}catch(e){bad.push('script will not run: '+e.message)}
  html=html.replace(/<script src="([\w./-]+\.js)"><\/script>/g,(_,f)=>'<script>'+fs.readFileSync(path.join(dir,f),'utf8')+'</script>');
  if(bad.length) return bad;
  const vc=new VirtualConsole(); vc.on('jsdomError',e=>{ if(!/Not implemented|Could not load|Could not parse CSS/.test(e.message)) bad.push('page error: '+(e.detail&&e.detail.message||e.message)); });
  const dom=new JSDOM(html,{url:'https://check.local/#'+pages[0],runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){
    w.scrollTo=()=>{}; w.matchMedia=w.matchMedia||(()=>({matches:false,addEventListener(){},addListener(){}}));
    w.SVGElement.prototype.getComputedTextLength=()=>0; w.HTMLElement.prototype.scrollIntoView=()=>{}; w.IntersectionObserver=class{observe(){}unobserve(){}disconnect(){}}; w.ResizeObserver=w.IntersectionObserver;
  }});
  const w=dom.window,wait=ms=>new Promise(r=>setTimeout(r,ms)); await wait(300);
  for(const p of pages){
    w.location.hash='#'+p; await wait(60);
    const el=w.document.getElementById('p-'+p);
    if(!el){bad.push(`page "${p}" is missing`);continue;}
    if(!el.classList.contains('on')) bad.push(`page "${p}" did not open`);
    const t=el.textContent; if(t.trim().length<80) bad.push(`page "${p}" is nearly empty`);
    const j=t.match(/.{0,30}(undefined|\bNaN\b|\[object Object\]|\{REC\}|\{ALL\}).{0,20}/); if(j) bad.push(`page "${p}" shows bad text: ${j[0].trim()}`);
  }
  w.close(); return bad;
};
