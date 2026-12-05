"use strict";
document.documentElement.classList.add("js");
const narrow=matchMedia("(max-width: 760px)"), rail=document.querySelector(".rail details");
if(rail&&narrow.matches)rail.open=false;
const input=document.getElementById("wiki-search"), results=document.getElementById("search-results"), status=document.getElementById("search-status");
if(input&&results&&status&&Array.isArray(window.WIKI_SEARCH)){
  const render=()=>{
    const terms=input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    results.replaceChildren();
    if(!terms.length){status.textContent="Search documents and section titles.";return;}
    const scored=window.WIKI_SEARCH.map(r=>({r,score:terms.every(t=>r.text.toLowerCase().includes(t))?terms.reduce((n,t)=>n+(r.title.toLowerCase().includes(t)?5:1),0):0})).filter(x=>x.score).sort((a,b)=>b.score-a.score||a.r.title.localeCompare(b.r.title));
    status.textContent=scored.length+" matching sections";
    for(const {r} of scored.slice(0,20)){
      const li=document.createElement("li"),a=document.createElement("a"),small=document.createElement("small");a.href=r.url;a.textContent=r.title;small.textContent=r.page;a.append(small);li.append(a);results.append(li);
    }
  };
  input.addEventListener("input",render);input.addEventListener("keydown",e=>{if(e.key==="Escape"){input.value="";render();}});render();
}
for(const box of document.querySelectorAll("[data-record-filter]")){
  const btns=[...box.querySelectorAll("button[data-filter]")],items=[...box.querySelectorAll("[data-category]")];
  for(const b of btns)b.addEventListener("click",()=>{for(const other of btns)other.setAttribute("aria-pressed",String(other===b));for(const item of items)item.hidden=b.dataset.filter!=="all"&&item.dataset.category!==b.dataset.filter;});
}
for(const box of document.querySelectorAll("[data-chart]")){
  const buttons=[...box.querySelectorAll("button[data-measure]")],rows=[...box.querySelectorAll("[data-metric]")];
  for(const b of buttons)b.addEventListener("click",()=>{for(const other of buttons)other.setAttribute("aria-pressed",String(other===b));for(const row of rows)row.hidden=b.dataset.measure!=="all"&&row.dataset.metric!==b.dataset.measure;});
}
