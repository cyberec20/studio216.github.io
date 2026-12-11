import assert from "node:assert/strict";
import vm from "node:vm";
import fs from "node:fs";
const runtime=fs.readFileSync(process.argv[2] || new URL("../assets/js/site-analytics.js",import.meta.url),"utf8");
const config={consent:{required:true,default:"denied"},providers:{ga4:{enabled:true,measurement_id:"G-SYNTHETIC"},clarity:{enabled:true,project_id:"synthetic"},meta_pixel:{enabled:true,pixel_id:"123456"}},events:{ga4:["product_impression","product_click","product_cta_click","external_product_visit"],clarity:["product_impression","product_click","product_cta_click","external_product_visit"],meta_pixel:["product_cta_click","external_product_visit"]}};
function fixture(choice=null,lang="en",path="/wiki/dentitrace/"){
 let saved=choice, reloads=0, observer;
 const nodes=new Map(), scripts=[], listeners=new Map(), order=[];
 function node(tag){
  const o={tag,children:[],dataset:{},attributes:{},append(...children){this.children.push(...children);for(const c of children)if(c.id)nodes.set(c.id,c);},appendChild(c){this.append(c);return c;},remove(){nodes.delete(this.id);},setAttribute(k,v){this.attributes[k]=v;},getAttribute(k){return this.attributes[k]??null;},addEventListener(){},closest(){return this;},parentNode:{insertBefore(c){scripts.push(c);}}};
  return o;
 }
 const card=node("a");card.dataset={analyticsImpression:"product_impression",analyticsEvent:"product_click",productId:"dentitrace",productName:"DentiTrace",analyticsPlacement:"products_catalog",analyticsDestination:"/dentitrace/"};card.attributes.href="/dentitrace/";
 const cta=node("a");cta.dataset={analyticsEvent:"product_cta_click",productId:"dentitrace",productName:"DentiTrace",analyticsPlacement:"dentitrace_wiki_header",analyticsDestination:"https://dentitrace.studios216.com/"};cta.attributes.href=cta.dataset.analyticsDestination;
 const pricing=node("a");pricing.dataset={...cta.dataset,analyticsEvent:"product_click",analyticsPlacement:"dentitrace_wiki_pricing",analyticsDestination:"https://dentitrace.studios216.com/pricing"};pricing.attributes.href=pricing.dataset.analyticsDestination;
 const legal=node("a");legal.attributes.href="https://dentitrace.studios216.com/privacy";legal.closest=()=>null;
 const doc={documentElement:{lang},readyState:"complete",head:node("head"),body:node("body"),createElement:node,getElementById:id=>nodes.get(id)||null,getElementsByTagName:()=>[node("script")],querySelectorAll:()=>[card],querySelector:()=>({getAttribute:()=> "https://studios216.com"+path}),addEventListener:(n,fn)=>{if(!listeners.has(n))listeners.set(n,[]);listeners.get(n).push(fn);}};
 doc.head.appendChild=c=>{scripts.push(c);return c;};
 class Observer{constructor(cb){this.cb=cb;this.observed=new Set();observer=this;}observe(e){this.observed.add(e);}unobserve(e){this.observed.delete(e);}fire(e,visible=true){if(this.observed.has(e))this.cb([{target:e,isIntersecting:visible,intersectionRatio:visible?1:0}]);}}
 const ctx={document:doc,localStorage:{getItem:()=>saved,setItem:(_,v)=>{saved=v;}},location:{pathname:path,origin:"https://studios216.com",href:"https://studios216.com"+path+"?untrusted=private-test",reload(){reloads++;order.push("reload");}},Studios216AnalyticsConfig:structuredClone(config),IntersectionObserver:Observer,URL,Set,Map,Date,Promise,console};
 ctx.window=ctx;vm.createContext(ctx);vm.runInContext(runtime,ctx);
 const ga=()=>Array.from(ctx.dataLayer||[],x=>Array.from(x));
 const fb=()=>Array.from(ctx.fbq?.queue||[],x=>Array.from(x));
 const cl=()=>Array.from(ctx.clarity?.q||[],x=>Array.from(x));
 const click=e=>{for(const f of listeners.get("click")||[])f({target:e});};
 return {ctx,scripts,ga,fb,cl,click,card,cta,pricing,legal,fire:(...a)=>observer.fire(...a),accept:()=>ctx.Studios216Analytics.setConsent("accepted"),reject:()=>ctx.Studios216Analytics.setConsent("rejected"),reloads:()=>reloads,order,saved:()=>saved};
}
let failures=0,rows=[];
function check(name,fn){try{fn();rows.push({name,status:"PASS"});}catch(e){failures++;rows.push({name,status:"FAIL",detail:e.message});}}
const event=(a,name)=>a.filter(x=>x[0]==="event"&&x[1]===name);
const meta=(a,name)=>a.filter(x=>x[0]==="trackCustom"&&x[1]===name);
check("initial denied, no Meta, no custom event",()=>{const f=fixture();assert.equal(f.ga()[0][2].analytics_storage,"denied");assert.equal(f.cl()[0][1].analytics_Storage,"denied");f.click(f.cta);assert.equal(event(f.ga(),"product_cta_click").length,0);assert.equal(f.scripts.length,2);assert.equal(f.fb().length,0);});
check("slow GA: config queued before consented click",()=>{const f=fixture("accepted");f.click(f.cta);const a=f.ga();assert.ok(a.findIndex(x=>x[0]==="config")>=0);assert.ok(a.findIndex(x=>x[0]==="config")<a.findIndex(x=>x[0]==="event"));assert.equal(event(a,"product_cta_click").length,1);});
check("accept while visible: once, not retroactive for invisible",()=>{const f=fixture();f.fire(f.card);assert.equal(event(f.ga(),"product_impression").length,0);f.accept();assert.equal(event(f.ga(),"product_impression").length,1);f.fire(f.card);f.accept();assert.equal(event(f.ga(),"product_impression").length,1);const g=fixture();g.fire(g.card);g.fire(g.card,false);g.accept();assert.equal(event(g.ga(),"product_impression").length,0);g.fire(g.card);assert.equal(event(g.ga(),"product_impression").length,1);});
check("accept: all providers once, legal zero, pricing not Meta",()=>{const f=fixture();f.accept();f.accept();assert.equal(f.scripts.length,3);f.click(f.legal);assert.equal(event(f.ga(),"product_cta_click").length,0);f.click(f.pricing);assert.equal(event(f.ga(),"product_click").length,1);assert.equal(meta(f.fb(),"product_click").length,0);f.click(f.cta);assert.equal(event(f.ga(),"product_cta_click").length,1);assert.equal(meta(f.fb(),"product_cta_click").length,1);assert.equal(event(f.cl(),"product_cta_click").length,1);});
check("reject: Meta not loaded, custom events blocked",()=>{const f=fixture();f.reject();f.click(f.cta);assert.equal(f.scripts.length,2);assert.equal(f.fb().length,0);assert.equal(event(f.ga(),"product_cta_click").length,0);assert.equal(f.saved(),"rejected");});
check("revoke: vendor command before reload, denied custom events",()=>{const f=fixture("accepted");f.reject();assert.equal(f.saved(),"rejected");assert.equal(f.reloads(),1);assert.ok(f.fb().some(x=>x[0]==="consent"&&x[1]==="revoke"));f.click(f.cta);assert.equal(meta(f.fb(),"product_cta_click").length,0);assert.equal(f.ga().filter(x=>x[0]==="consent").at(-1)[2].analytics_storage,"denied");});
check("return accepted/rejected and no duplicate script loads",()=>{for(const c of ["accepted","rejected"]){const f=fixture(c);assert.equal(f.scripts.length,c==="accepted"?3:2);assert.equal(f.saved(),c);f.click(f.cta);assert.equal(event(f.ga(),"product_cta_click").length,c==="accepted"?1:0);}});
check("closed payload and URL minimization",()=>{const f=fixture("accepted","es","/dentitrace/es/");f.ctx.Studios216Analytics.track("product_cta_click",{product_id:"dentitrace",product_name:"DentiTrace",placement:"dentitrace_es_hero",destination:"https://dentitrace.studios216.com/?private=synthetic#abc",unexpected:"synthetic-private"});const p=event(f.ga(),"product_cta_click")[0][2];assert.equal(p.destination,"https://dentitrace.studios216.com/");assert.ok(!Object.hasOwn(p,"unexpected"));assert.equal(p.page_language,"es");assert.equal(p.page_path,"/dentitrace/es/");});
check("immediate navigation: synchronous queue handoff, no preventDefault",()=>{const f=fixture("accepted");f.click(f.cta);assert.equal(event(f.ga(),"product_cta_click").length,1);assert.equal(meta(f.fb(),"product_cta_click").length,1);assert.equal(event(f.cl(),"product_cta_click").length,1);});
check("assessment routes disable session replay for all consent states, preserve other providers",()=>{
 const paths=["/es/herramientas/visualizacion-datos/","/tools/data-visualization/checklist/","/es/herramientas/visualizacion-datos/index.html","/tools/data-visualization/checklist/index.html","/tools/data-visualization/checklist"];
 for(const p of paths)for(const c of [null,"accepted","rejected"]){
  const f=fixture(c,p.startsWith("/es")?"es":"en",p);
  assert(!f.scripts.some(x=>String(x.src).includes("clarity.ms")));
  assert.equal(typeof f.ctx.clarity,"undefined");
  assert(f.scripts.some(x=>String(x.src).includes("googletagmanager")));
  f.accept();f.click(f.cta);
  assert(!f.scripts.some(x=>String(x.src).includes("clarity.ms")));
  assert.equal(f.cl().length,0);
  assert.equal(event(f.ga(),"product_cta_click").length,1);
  assert.equal(meta(f.fb(),"product_cta_click").length,1);
 }
});
console.log(JSON.stringify({mode:"isolated node VM; no network; mock DOM/provider queues",rows,failures},null,2));process.exitCode=failures?1:0;
