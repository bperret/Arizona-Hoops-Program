// Recompute TEAM (per-game averages) from every finished game's box rows in G.
// Usage: node tools/team_avg.js            -> prints the new TEAM line
//        node tools/team_avg.js --write    -> replaces the TEAM line in index.html
// Box rows: FG,FGA,3P,3PA,FT,FTA,ORB,TRB,AST,STL,BLK,TOV,PF
const fs=require("fs"),path=require("path");
const f=path.join(__dirname,"..","index.html");let s=fs.readFileSync(f,"utf8");
const a=s.indexOf("const G=[");const b=s.indexOf("\n];",a);const G=eval(s.slice(a+8,b+3));
const d=G.filter(g=>g.s&&g.lsu&&g.opp);
const t=k=>{const R=d.map(g=>g[k]);const S=i=>R.reduce((x,y)=>x+y[i],0),n=d.length,pts=d.reduce((x,g)=>x+g.s[k=="lsu"?0:1],0);const f1=v=>(+v.toFixed(1)).toFixed(1);
return `{pts:${f1(pts/n)},fg:${f1(100*S(0)/S(1))},tp:${f1(100*S(2)/S(3))},ft:${f1(100*S(4)/S(5))},reb:${f1(S(7)/n)},ast:${f1(S(8)/n)},stl:${f1(S(9)/n)},blk:${f1(S(10)/n)},tov:${f1(S(11)/n)}}`};
const line="const TEAM={lsu:"+t("lsu")+",opp:"+t("opp")+"};";
console.log(`${d.length} games with box rows\n${line}`);
const twoP=k=>{let f=0,fa=0,t3=0,ta=0;d.forEach(g=>{f+=g[k][0];fa+=g[k][1];t3+=g[k][2];ta+=g[k][3]});return (100*(f-t3)/(fa-ta)).toFixed(1)};
console.log(`2-point %: team ${twoP("lsu")}, opponents ${twoP("opp")}`);
if(process.argv.includes("--write")){const i=s.indexOf("const TEAM={"),j=s.indexOf("\n",i);s=s.slice(0,i)+line+s.slice(j);fs.writeFileSync(f,s);console.log("written")}
