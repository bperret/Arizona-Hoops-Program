// Load the data constants from index.html without running the page.
const fs=require('fs');
const dir=require('path').join(__dirname,'..');
const s=fs.readFileSync(dir+'/index.html','utf8');
const js=s.match(/<script>([\s\S]*?)<\/script>/g).pop().replace(/<\/?script>/g,'');
function grab(name){
  const re=new RegExp('^const '+name+'\\s*=\\s*','m'); const m=re.exec(js); if(!m) return undefined;
  let i=m.index+m[0].length, open=js[i], close={'[':']','{':'}','"':'"'}[open];
  if(open==='"'){const e=js.indexOf('"',i+1);return JSON.parse(js.slice(i,e+1));}
  let d=0,str=null;
  for(let j=i;j<js.length;j++){const c=js[j];
    if(str){ if(c==='\\'){j++;continue;} if(c===str)str=null; continue;}
    if(c==='"'||c==="'"||c==='`'){str=c;continue;}
    if(c===open)d++; else if(c===close){d--; if(d===0){return eval('('+js.slice(i,j+1)+')');}}
  }
}
module.exports={grab,js,s};
