// Checks that a new edition has new writing, and that finished games have scores.
// tools/editions.json keeps a fingerprint of each edition's copy. Save it once per edition: node tools/check.js --save
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const file=path.join(__dirname,'editions.json');
const fp=s=>crypto.createHash('sha1').update(String(s).replace(/<[^>]+>/g,' ').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim()).digest('hex').slice(0,10);
module.exports={
  // copy = {headline, deck, "card 1".., "lead story"}; rumors = titles
  repeats(edition,copy,rumors,save){
    const all=fs.existsSync(file)?JSON.parse(fs.readFileSync(file,'utf8')):{},out=[];
    const now={copy:Object.fromEntries(Object.entries(copy).map(([k,v])=>[k,fp(v)])),rumors:rumors.map(fp)};
    for(const [k,v] of Object.entries(copy)) if(!v||!String(v).trim()) out.push(`could not find the ${k}`);
    if(save){all[edition.date]=now;fs.writeFileSync(file,JSON.stringify(all,null,1)+'\n');}
    if(!all[edition.date]) out.push(`edition ${edition.date} has no saved fingerprint; run node tools/check.js --save`);
    const prev=Object.keys(all).filter(d=>d<edition.date).sort().pop();
    if(prev){
      for(const k in now.copy) if(all[prev].copy[k]===now.copy[k]) out.push(`the ${k} is the same as in the ${prev} edition`);
      const same=now.rumors.filter(r=>all[prev].rumors.includes(r)).length; if(same>2) out.push(`${same} rumors repeat from the ${prev} edition; max 2`);
    }
    return out;
  },
  // A game that ended before this edition's date must have a score. A later one only warns, so a small fix can still ship.
  unscored(G,edition,now=Date.now()){
    const fails=[],warns=[],ed=new Date(edition.weekEnd).getTime()-7*864e5;
    for(const g of G) if(!g.s&&g.t){const t=new Date(g.t).getTime(); if(t+4*36e5>now) continue; (t<ed?fails:warns).push(`${g.d} ${g.o}: finished, but no score`);}
    return {fails,warns};
  }
};
