import assert from 'node:assert/strict';
import {rules,dimensions,selectedRules,groupQuestions,calculate,applies,CHARTS,TASKS,SUBTYPES,DASH_COMPONENTS,FEATURES,compatibility} from '../assets/visual-quality-lab/rules.js';
assert.equal(rules.length,77);
assert.equal(dimensions.length,8);
assert.equal(CHARTS.length,14);
assert.equal(TASKS.length,9);
const unique=new Set(rules.map(r=>r.id)); assert.equal(unique.size,77);
let n=0;
for(const chart of CHARTS)for(const task of TASKS)for(const medium of ['web','report','slides'])for(const depth of ['quick','full']){
 const ctx={chart,task,medium,depth,purpose:'inform',audience:'general',subtype:'simple',components:chart==='dashboard'?['table','heatmap']:[]};
 const selected=selectedRules(ctx); assert(selected.length>0);const eligible=rules.filter(r=>applies(r,ctx));assert(eligible.filter(r=>r.critical).every(r=>selected.includes(r)));if(depth==='full')assert.deepEqual(selected,eligible);
 const groups=groupQuestions(ctx); assert.equal(groups.flat().length,selected.length);
 assert(groups.every(g=>g.length<=6));
 const answers=Object.fromEntries(selected.map(r=>[r.id,2]));
 const score=calculate(ctx,answers);assert.equal(score.remaining,0);assert.equal(score.pct,100);
 assert.equal(score.selectedCount,selected.length);
 n++;
}
assert.equal(n,756);
const ctx={chart:'bar',task:'compare',medium:'slides',depth:'quick',purpose:'inform',audience:'general',subtype:'simple',components:[]};
const active=selectedRules(ctx); const answers=Object.fromEntries(active.map(r=>[r.id,2]));
const firstCritical=active.find(r=>r.critical);assert(firstCritical);
answers[firstCritical.id]=0;const rated=calculate(ctx,answers);
assert(rated.critical.includes(firstCritical.id));assert(rated.pct<100);
console.log('PASS: 77/77 unique rules, 8 dimensions, 756/756 context combinations, score and critical gates.');

import {readFileSync,existsSync} from 'node:fs';
const relatedCoursesForLab=[
 {id:'course-tvd',image:'/assets/products/tecnicas-visualizacion-datos.png',es:'/tecnicas-visualizacion-datos/es/',en:'/tecnicas-visualizacion-datos/'},
 {id:'course-scd',image:'/assets/products/storytelling-con-datos.jpg',es:'/storytelling-con-datos/es/',en:'/storytelling-con-datos/'}
];
for(const [locale,path] of [['es','es/herramientas/visualizacion-datos/index.html'],['en','tools/data-visualization/checklist/index.html']]){
 const source=readFileSync(new URL('../'+path,import.meta.url),'utf8');
 for(const card of relatedCoursesForLab){
  const pattern=new RegExp('<a\\b[^>]*id="'+card.id+'"[^>]*>[\\s\\S]*?<\\/a>','g');
  const found=[...source.matchAll(pattern)];assert.equal(found.length,1,locale+' '+card.id);
  const body=found[0][0];
  assert(body.includes('article-product-promo__image'));
  assert(body.includes('src="'+card.image+'"'));
  assert(body.includes('alt="')&&body.includes('loading="lazy"'));
  assert(body.includes('data-analytics-impression="product_impression"'));
  assert(body.includes('data-analytics-destination="'+card[locale]+'"'));
  assert(existsSync(new URL('..'+card.image,import.meta.url)),card.image);
 }
}
console.log('PASS: course promotion images and localized metadata (4 cards).');

const localizedArticleTitlesForLab=[
 ['rail-articles','Artículos de Studios216 →','Studios216 articles →'],
 ['rail-article-1','De Excel a WattsWise →','From Spreadsheets to WattsWise →'],
 ['rail-article-2','Triángulo de potencia →','Bidirectional Power Triangle →']
];
const localizeAppSource=readFileSync(new URL('../assets/visual-quality-lab/app.js',import.meta.url),'utf8');
for(const [locale,file] of [['es','es/herramientas/visualizacion-datos/index.html'],['en','tools/data-visualization/checklist/index.html']]){
 const markup=readFileSync(new URL('../'+file,import.meta.url),'utf8');
 for(const [id,es,en] of localizedArticleTitlesForLab){
  const label=locale==='es'?es:en;
  assert(markup.includes('data-localize="'+id+'"'),locale+' missing localization: '+id);
  assert(markup.includes('>'+label+'</a>'),locale+' wrong article title: '+id);
  assert(localizeAppSource.includes("'"+id+"':['"+es+"','"+en+"']"),'translation missing: '+id);
 }
}
console.log('PASS: three article-rail links have ES/EN initial and dynamic labels.');

const clean={chart:'bar',subtype:'simple',components:[],componentSubtypes:{},task:'compare',purpose:'inform',medium:'web',audience:'general',depth:'full',delivery:'unknown',features:[]};
const ratedRules=selectedRules(clean),all=Object.fromEntries(ratedRules.map(r=>[r.id,2]));
const nSelected=ratedRules.length,crit=ratedRules.filter(r=>r.critical).map(r=>r.id);
assert.equal(calculate(clean,all).diagnostic,'no-critical-flag');
const partial=calculate(clean,{...all,'INT-05':1});
assert.equal(partial.score,2*nSelected-1);assert.deepEqual(partial.criticalPartial,['INT-05']);assert.equal(partial.diagnostic,'critical-partial');assert.equal(partial.coverage,100);
const fail=calculate(clean,{...all,'INT-05':1,'INT-06':0});assert.equal(fail.diagnostic,'critical-failure');assert.deepEqual(fail.critical,['INT-06']);assert.deepEqual(fail.criticalPartial,['INT-05']);
const na=calculate(clean,Object.fromEntries(ratedRules.map(r=>[r.id,r.critical?'na':2])));
assert.equal(na.pct,100);assert.equal(na.coverage,Math.round((nSelected-crit.length)/nSelected*100));assert.equal(na.diagnostic,'pending');assert.deepEqual(na.criticalUnverified,crit);
const naNonCritical=calculate(clean,{...all,'PUR-01':'na'});assert.equal(naNonCritical.coverage,100);assert.equal(naNonCritical.excludedNA,1);
const unknown=calculate(clean,Object.fromEntries(ratedRules.map(r=>[r.id,'ne'])));assert.equal(unknown.pct,null);assert.equal(unknown.coverage,0);assert.equal(unknown.diagnostic,'pending');
const allNA=calculate(clean,Object.fromEntries(ratedRules.map(r=>[r.id,'na'])));assert.equal(allNA.pct,null);assert.equal(allNA.coverage,0);assert.equal(allNA.diagnostic,'pending');
const incomplete=calculate(clean,{});assert.equal(incomplete.remaining,nSelected);assert.deepEqual(incomplete.criticalUnverified,crit);
assert.throws(()=>calculate(clean,{...all,'INT-05':3}),/Invalid score/);
assert.equal(Object.values(partial.byDimension).reduce((a,x)=>a+x.evaluated,0),nSelected);
assert.equal(Object.values(na.byDimension).reduce((a,x)=>a+x.applicable,0),nSelected);
const has=(ctx,id)=>selectedRules({...clean,...ctx}).some(r=>r.id===id);
assert(has({chart:'scatter',subtype:'bubble'},'SCA-03'));assert(!has({chart:'scatter',subtype:'scatter'},'SCA-03'));
assert(has({chart:'bar',subtype:'likert'},'LIK-01'));assert(!has({chart:'bar',subtype:'simple'},'LIK-01'));
assert(has({chart:'area',subtype:'stacked100'},'AREA-02'));assert(!has({chart:'area',subtype:'simple'},'AREA-02'));
assert(has({chart:'dot',subtype:'paired'},'DOT-02'));assert(!has({chart:'dot',subtype:'single'},'DOT-02'));
assert(has({chart:'gantt'},'GNT-01'));assert(has({chart:'range'},'RNG-01'));
assert(has({purpose:'explore'},'NAR-05'));assert(!has({purpose:'explore'},'PUR-03'));
assert(has({medium:'slides',delivery:'standalone'},'MED-05'));assert(!has({medium:'slides',delivery:'standalone'},'MED-01'));
assert(has({medium:'slides',delivery:'live'},'MED-01'));assert(!has({medium:'slides',delivery:'live'},'MED-05'));
assert(has({features:['interactive']},'ACC-03'));assert(!has({features:[]},'ACC-03'));
assert(has({features:['rates']},'INT-07'));assert(!has({features:[]},'INT-07'));
assert(has({chart:'dashboard',components:['bar','line'],componentSubtypes:{bar:'stacked',line:'basic'}},'BAR-04'));
assert(!has({chart:'dashboard',components:['bar','line'],componentSubtypes:{bar:'simple',line:'basic'}},'BAR-04'));
assert(!has({chart:'dashboard',components:['bar','line'],componentSubtypes:{bar:'simple',line:'basic'}},'LIN-02'));
assert(has({chart:'dashboard',components:['bar','line'],componentSubtypes:{bar:'simple',line:'unknown'}},'LIN-02'));
assert(has({chart:'dashboard',components:['scatter'],componentSubtypes:{scatter:'multiple'}},'SCA-03'));
assert(!has({chart:'dashboard',components:['bar'],componentSubtypes:{bar:'unknown'}},'LIN-02'));
assert(!has({chart:'dashboard',components:['bar'],componentSubtypes:{bar:'unknown'}},'PIE-01'));
for(const r of rules){assert(r.title.es&&r.title.en&&r.tip.es&&r.tip.en&&r.sourceMechanisms?.length,r.id);}
let subcases=0;
for(const chart of CHARTS.filter(c=>c!=='dashboard'))for(const subtype of [...(SUBTYPES[chart]||[]),'unknown','multiple'])for(const purpose of ['inform','explore','persuade'])for(const medium of ['web','slides','report'])for(const delivery of ['live','standalone','both','unknown'])for(const features of [[],FEATURES])for(const depth of ['quick','full']){
 const ctx={...clean,chart,subtype,purpose,medium,delivery,features,depth};
 const s=selectedRules(ctx),eligible=rules.filter(r=>applies(r,ctx));assert(eligible.filter(r=>r.critical).every(r=>s.includes(r)));if(depth==='full')assert.deepEqual(s,eligible);
 assert(groupQuestions(ctx).every(g=>g.length<=6));
 const a=Object.fromEntries(s.map(r=>[r.id,2]));const z=calculate(ctx,a);assert.equal(z.pct,100);assert.equal(z.coverage,100);subcases++;
}
let dashboardCases=0,maxQuick=0,maxFull=0;
for(let mask=1;mask<(1<<DASH_COMPONENTS.length);mask++)for(const depth of ['quick','full']){
 const components=DASH_COMPONENTS.filter((c,i)=>mask&(1<<i));
 const ctx={...clean,chart:'dashboard',components,componentSubtypes:Object.fromEntries(components.map(c=>[c,'unknown'])),features:FEATURES,depth};
 const eligible=rules.filter(r=>applies(r,ctx)),selected=selectedRules(ctx);
 assert(eligible.filter(r=>r.critical).every(r=>selected.includes(r)));if(depth==='full')assert.deepEqual(selected,eligible);
 if(depth==='quick')maxQuick=Math.max(maxQuick,selected.length);else maxFull=Math.max(maxFull,selected.length);
 dashboardCases++;
}
assert(maxQuick>22&&maxFull>34);
console.log('PASS additional route, scoring, source and coverage oracles; '+subcases+' subtype contexts, '+dashboardCases+' dashboard subsets; max quick/full '+maxQuick+'/'+maxFull+'.');
