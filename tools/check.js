// Lie-detector checks. Run: node tools/check.js (add --save once per new edition). Exit 1 on any failure.
// Vercel runs this before every deploy. A failure stops the deploy and the old version stays live.
// Each check is something that must be 100% true if the data is right.
const {grab,js,s}=require('./load.js'),{repeats,unscored}=require('./repeat.js'),smoke=require('./smoke.js');
const G=grab('G'),TEAM=grab('TEAM'),P=grab('P'),SCOUT=grab('SCOUT'),EDITION=grab('EDITION'),NEWS=grab('NEWS'),RUMORS=grab('RUMORS'),ERAS=grab('ERAS'),SAGA=grab('SAGA');
const fails=[],warns=[];const fail=m=>fails.push(m),warn=m=>warns.push(m);
const done=G.filter(g=>g.s),todo=G.filter(g=>!g.s);
const W=done.filter(g=>g.s[0]>g.s[1]).length,L=done.length-W,REC=`${W}-${L}`;
// 1. Box rows add up to the final score, and no impossible rows.
for(const g of done){
  if(!g.lsu){ if(!g.note) fail(`${g.o}: score but no box rows and no note`); continue; }
  const pts=r=>2*r[0]+r[2]+r[4];
  if(pts(g.lsu)!==g.s[0]||pts(g.opp)!==g.s[1]) fail(`${g.o}: box ${pts(g.lsu)}-${pts(g.opp)} vs score ${g.s}`);
  for(const r of [g.lsu,g.opp]) if(r[0]>r[1]||r[2]>r[3]||r[4]>r[5]||r[2]>r[0]||r[6]>r[7]) fail(`${g.o}: impossible box row ${r}`);
}
// 2. TEAM points match the games.
const ppg=done.reduce((a,g)=>a+g.s[0],0)/done.length, opg=done.reduce((a,g)=>a+g.s[1],0)/done.length;
if(Math.abs(ppg-TEAM.lsu.pts)>0.05) fail(`TEAM.lsu.pts ${TEAM.lsu.pts} vs games ${ppg.toFixed(1)}`);
if(Math.abs(opg-TEAM.opp.pts)>0.05) fail(`TEAM.opp.pts ${TEAM.opp.pts} vs games ${opg.toFixed(1)}`);
// 3. Win chance agrees with the projected score.
for(const g of todo) if(g.wp!=null&&g.pj&&g.pj[0]!==g.pj[1]&&(g.wp>50)!==(g.pj[0]>g.pj[1])) fail(`${g.o}: wp ${g.wp} but pj ${g.pj}`);
// 4. Every game this week has a scouting report.
for(const g of todo.filter(g=>{const t=g.t||g.day;return t&&new Date(t)<new Date(EDITION.weekEnd)})){
  const o=g.o.replace(/^(at|vs\.?) /,'').replace(/^No\. \d+ /,''); if(!SCOUT.find(s=>s.o===o)) fail(`no SCOUT for this week's game ${g.o}`);
}
// 5. Records typed by hand match the games. Lloyd was 148-36 before this season.
const row=SAGA.flatMap(b=>b.r||[]).find(r=>r[0]==='2026-27'),lloyd=ERAS.home.find(e=>e[0]==='Tommy Lloyd');
if(!row||row[2]!==REC) fail(`Legend says ${row&&row[2]}; the games say ${REC}`);
if(!lloyd||lloyd[1]!==`${148+W}-${36+L}`) fail(`Lloyd's record says ${lloyd&&lloyd[1]}; should be ${148+W}-${36+L}`);
// 6. NEWS newest first.
const md=s=>{const m={Nov:10,Dec:11,Jan:0,Feb:1,Mar:2}[s.slice(0,3)];return (m<6?100:0)+m*31+parseInt(s.replace(/\D+/g,' ').trim())};
for(let i=1;i<NEWS.length;i++) if(md(NEWS[i][0])>md(NEWS[i-1][0])) fail(`NEWS out of order at ${i}: ${NEWS[i-1][0]} then ${NEWS[i][0]}`);
// 7. Content rules.
if(/KenPom/i.test(JSON.stringify([NEWS,RUMORS,SCOUT]))) fail('KenPom is cited; this app uses NET and Torvik');
if(RUMORS.length>6) fail(`RUMORS has ${RUMORS.length}; max 6`);
for(const r of RUMORS) if(!/^https:\/\//.test(r.u)) fail(`rumor without link: ${r.t}`);
// 8. Finished games have scores.
const u=unscored(G,EDITION); u.fails.forEach(fail); u.warns.forEach(warn);
// 9. The writing is new, not only the numbers. Cover and Storylines copy is in the page's HTML.
const sec=id=>(s.match(new RegExp('<section class="page[^"]*" id="p-'+id+'"[\\s\\S]*?</section>'))||[''])[0],cov=sec('cover'),sto=sec('story');
const pick=(h,re)=>(h.match(re)||['',''])[1],cards=[...cov.matchAll(/<div class="card"><h3>[\s\S]*?<\/h3><p>([\s\S]*?)<\/p>/g)].map(m=>m[1]);
repeats(EDITION,{headline:pick(cov,/<h2 id="h-cover"[^>]*>([\s\S]*?)<\/h2>/),deck:pick(cov,/<h2 id="h-cover"[\s\S]*?<\/h2>\s*<p>([\s\S]*?)<\/p>/),'card 1':cards[0],'card 2':cards[1],'card 3':cards[2],'lead story':pick(sto,/<h3[^>]*>[\s\S]*?<\/h3>\s*<p>([\s\S]*?)<\/p>/)},RUMORS.map(r=>r.t),process.argv.includes('--save')).forEach(fail);
// 10. Every page opens without an error.
smoke(require('path').join(__dirname,'..'),['cover','schedule','roster','stats','tourney','style','legend','story','future','history','guide']).then(b=>{ b.forEach(fail);
console.log(`record ${REC}, ${done.length} played, ${todo.length} left`);
warns.forEach(w=>console.log('WARN',w)); fails.forEach(f=>console.log('FAIL',f));
console.log(fails.length?`${fails.length} failed`:'all checks pass'); process.exit(fails.length?1:0);
});
