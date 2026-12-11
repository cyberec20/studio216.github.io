import {SCHEMA, LEGACY_SCHEMA, REVISED_IDS, FEATURES, dimensions, rules, CHARTS, TASKS, SUBTYPES, DASH_COMPONENTS, compatibility, applies, selectedRules, groupQuestions, calculate} from './rules.js?v=0.5.0';
import {enrichAssessment, buildAIMarkdown} from './handoff.js?v=0.5.0';
const $=id=>document.getElementById(id);
const STORAGE='studios216.visual-quality-lab.public.v0.4';
const LEGACY_STORAGE='studios216.visual-quality-lab.public.v0.3';
const i18n={
 es:{title:"Laboratorio de calidad de visualización de datos",intro:"Evalúa tus gráficos, tablas y dashboards con una lista de comprobación gratuita y adaptativa. Identifica deficiencias críticas, descubre cuánto has podido evaluar y encuentra acciones concretas para mejorar la comunicación de tus datos.",start:'Configura tu evaluación',task:'¿Qué quieres mostrar con los datos?',purpose:'¿Qué deseas lograr al comunicarlo?',subtype:'Tipo de gráfico',components:'Gráficos que contiene el dashboard',depth:'Profundidad',chart:'¿Qué formato estás evaluando?',medium:'¿Dónde se utilizará?',audience:'¿Quién lo consultará?',begin:'Comenzar evaluación →',phase:'AUTOEVALUACIÓN',step:'Paso',of:'de',progress:'Avance del cuestionario',back:'← Anterior',next:'Siguiente →',results:'Ver diagnóstico →',tip:'¿Por qué importa? ¿Qué puedo mejorar?',yes:'Cumple',partial:'Parcial',no:'No cumple',na:'No aplica',ne:'No sé evaluarlo',critical:'Revisión importante',unanswered:'Responde todos los criterios para continuar. Usa «No puedo evaluarlo» cuando no tengas información.',save:'Guardar en este navegador',saved:'Borrador guardado solamente en este navegador.',restore:'Recuperar borrador guardado',reset:'Reiniciar',resetConfirm:'¿Quieres eliminar esta evaluación y el borrador guardado?',report:'Tu diagnóstico de mejora',reportIntro:'Autoevaluación orientativa de lo que has observado; no es una inspección automática del gráfico.',score:'Cumplimiento observado',coverage:'Cobertura evaluada',risk:'Riesgos críticos',unverified:'Aspectos críticos sin verificar',none:'Sin evidencia suficiente',noneRisk:'Ninguno marcado',barTitle:'Resultados por dimensión',needs:'Prioridades de mejora',noIssues:'No se marcaron mejoras en los criterios evaluados.',severe:'Hay un problema crítico que conviene corregir antes de publicar o decidir.',unknown:'Algunos criterios no pudieron evaluarse. El porcentaje resume solo los criterios puntuados.',naNote:'N/A se excluye del cálculo; «No puedo evaluarlo» queda pendiente y reduce cobertura.',json:'Descargar JSON',txt:'Descargar plan TXT',pdf:'Imprimir / Guardar PDF',again:'Nueva evaluación',note:'Las respuestas no se envían a ningún servidor.',author:'Conocer al autor →',course:'Explorar curso →',headArticles:'Artículos',headProducts:'Productos',headAbout:'Acerca de',choiceLabel:'Elegiste',testOnly:'Autoevaluación gratuita. Tus respuestas permanecen en tu navegador; no se envían a nuestros servidores.',needMore:'Realiza la evaluación antes de calcular resultados.',downloadDetails:'Se guardarán la configuración, respuestas y puntuaciones, sin información personal.',dimensions:'dimensiones',criteria:'criterios aplicables',groupNote:'Una pantalla puede reunir criterios de varias dimensiones; sus resultados seguirán separados.',groupCount:'preguntas de esta pantalla',compat:'Revisa la relación entre tu objetivo y el gráfico elegido. No significa que sea incorrecto.',alt:'Alternativas que podrías comparar',matched:'Combinación orientativa apropiada',componentHint:'Selecciona solamente los gráficos que contiene tu dashboard. No suponemos que haya barras, pastel o líneas.',why:'Qué riesgo evita',verify:'Cómo comprobar la mejora',action:'Acción propuesta',taskMismatch:'Alternativas para explorar',scope:'Las preguntas se ajustan al gráfico, la tarea analítica y el medio. Esta es una autoevaluación, no inspección automática.'},
 en:{title:"Data visualization quality lab: review your charts",intro:"Evaluate your charts, tables and dashboards with a free, adaptive data visualization checklist. Identify critical issues, understand how much you have assessed, and get practical steps to improve the way your data communicates.",start:'Set up your assessment',task:'What do you want to show with the data?',purpose:'What do you want to achieve by communicating it?',subtype:'Chart subtype',components:'Dashboard components',depth:'Assessment depth',chart:'Which format are you assessing?',medium:'Where will it be used?',audience:'Who is the intended audience?',begin:'Start assessment →',phase:'SELF-ASSESSMENT',step:'Step',of:'of',progress:'Questionnaire completion',back:'← Previous',next:'Next →',results:'View report →',tip:'Why does it matter? What could improve?',yes:'Meets',partial:'Partly',no:'Does not meet',na:'Not applicable',ne:'Cannot assess',critical:'Important review',unanswered:'Answer each applicable criterion to continue. Choose “Cannot assess” if you lack information.',save:'Save in this browser',saved:'Draft saved only in this browser.',restore:'Restore saved draft',reset:'Start over',resetConfirm:'Delete this assessment and its saved draft?',report:'Your improvement report',reportIntro:'An indicative self-assessment based on what you observed, not an automated visual inspection.',score:'Observed compliance',coverage:'Assessed coverage',risk:'Critical risks',unverified:'Unverified critical criteria',none:'Insufficient evidence',noneRisk:'None flagged',barTitle:'Scores by dimension',needs:'Top improvement priorities',noIssues:'No improvements were flagged in scored criteria.',severe:'A critical issue was identified; address it before using the chart for decisions.',unknown:'Some criteria could not be assessed. The percentage describes scored criteria only.',naNote:'N/A is excluded; “Cannot assess” remains pending and lowers coverage.',json:'Download JSON',txt:'Download TXT plan',pdf:'Print / Save PDF',again:'Start a new assessment',note:'Your answers are not sent to a server.',author:'About the author →',course:'Explore course →',headArticles:'Articles',headProducts:'Products',headAbout:'About',choiceLabel:'Selected',testOnly:'Free self-assessment. Answers remain in your browser and are not sent to our servers.',needMore:'Complete the questionnaire before scoring.',downloadDetails:'Your settings, answers, and scores will be saved without personal details.',dimensions:'dimensions',criteria:'applicable criteria',groupNote:'One screen may include several dimensions; their results remain distinct.',groupCount:'questions on this screen',compat:'Check the fit between your goal and the chart. This does not automatically make it wrong.',alt:'Alternatives worth comparing',matched:'Plausible chart–task fit',componentHint:'Select only the charts your dashboard actually contains. We do not assume it has bars, pies or lines.',why:'What can go wrong',verify:'How to verify the improvement',action:'Suggested action',taskMismatch:'Alternatives to explore',scope:'Questions adapt to your chart, analysis task, and medium. This is self-assessment, not automated visual inspection.'}
};
const options={
 depth:[['quick','Esencial · más breve','Essentials · shorter'],['full','Completo · más detallado','Full · more detailed']],
 chart:[['bar','Barras','Bar charts'],['line','Líneas / tendencias','Line / time series'],['pie','Pastel / dona','Pie / donut'],['scatter','Dispersión / relaciones','Scatter / relationships'],['histogram','Histograma','Histogram'],['waterfall','Cascada / waterfall','Waterfall'],['heatmap','Mapa de calor','Heatmap'],['slope','Cambio entre dos momentos','Slopegraph'],['table','Tabla de valores','Table of values'],['area','Área / áreas apiladas','Area / stacked area'],['dot','Puntos / puntos pareados','Dot / paired dot'],['range','Rangos e intervalos','Ranges and intervals'],['gantt','Cronograma Gantt','Gantt schedule'],['dashboard','Dashboard','Dashboard']],
 task:[['compare','Comparar cantidades / categorías','Compare quantities / categories'],['trend','Mostrar cambios en el tiempo','Show a time trend'],['composition','Explicar partes de un total','Explain parts of a whole'],['relationship','Explorar relación entre variables','Explore variable relationships'],['distribution','Analizar una distribución','Analyze a distribution'],['change','Explicar cambios acumulados','Explain cumulative changes'],['exact','Consultar valores precisos','Look up exact values'],['schedule','Mostrar períodos de actividades','Show activity periods'],['range','Comparar rangos o intervalos','Compare ranges or intervals']],
 purpose:[['explore','Explorar patrones','Explore patterns'],['inform','Explicar un hallazgo','Explain an insight'],['persuade','Respaldar una decisión','Support a decision']],
 medium:[['slides','Presentación','Presentation'],['report','Informe / documento','Report / document'],['web','Web / interactivo','Web / interactive']],
 audience:[['general','Público general','General audience'],['technical','Equipo técnico','Technical team'],['executive','Dirección / gerencia','Executives / management']]
};
let assessmentIdentity=null;
const state={lang:document.body.dataset.initialLang==='en'?'en':'es',phase:'setup',step:0,context:{chart:'bar',subtype:'simple',components:[],componentSubtypes:{},features:[],delivery:'unknown',task:'compare',purpose:'inform',medium:'slides',audience:'general',depth:'quick'},answers:{}};
const extra={
 es:{features:'Características presentes (marca solo las que correspondan)',delivery:'¿Cómo se utilizará la presentación?',live:'Exposición en vivo',standalone:'Lectura autónoma',both:'Ambas',unknown:'Todavía no lo sé',multiple:'Varias variantes',featureHint:'Estas opciones activan comprobaciones específicas; si no conoces un subtipo, selecciona «Todavía no lo sé».',criticalPartial:'Deficiencias críticas parciales',criticalFailure:'Incumplimientos críticos',diagnostic:'Estado diagnóstico',pending:'Comprobaciones pendientes',fullFindings:'Todas las acciones y comprobaciones',evaluated:'evaluados',selected:'seleccionados',eligible:'pertinentes al contexto',legacy:'Borrador anterior recuperado. Revisa los criterios nuevos o reformulados; los resultados de distintas rúbricas no son directamente comparables.',allComponents:'Evalúa todas las visualizaciones de cada familia seleccionada; marca el peor cumplimiento conocido o No sé evaluarlo si falta evidencia.',statusFailure:'Corrección crítica prioritaria',statusPartial:'Deficiencia crítica parcial: revisar antes de decidir',statusPending:'Evaluación con comprobaciones pendientes',statusClear:'Sin deficiencias críticas declaradas',naNote:'No aplica no suma puntos. Un N/A no crítico se excluye de cobertura; un N/A crítico permanece pendiente. No sé evaluarlo reduce cobertura. El resultado es autodeclarado, no una certificación.',quickNote:'Esencial prioriza todos los criterios críticos; puede superar 22. Completo incluye todos los pertinentes.',noData:'Sin criterios puntuados',notComparable:'Rúbrica 0.4: no compares porcentajes directamente con evaluaciones de otras versiones.'},
 en:{features:'Features present (select only those that apply)',delivery:'How will the presentation be used?',live:'Live presentation',standalone:'Standalone reading',both:'Both',unknown:'Not sure yet',multiple:'Multiple variants',featureHint:'These options activate specific checks; if a subtype is unknown, choose “Not sure yet”.',criticalPartial:'Partial critical deficiencies',criticalFailure:'Critical failures',diagnostic:'Diagnostic status',pending:'Checks pending',fullFindings:'All actions and checks',evaluated:'assessed',selected:'selected',eligible:'relevant to context',legacy:'Earlier draft recovered. Review new or revised criteria; scores from different rubrics are not directly comparable.',allComponents:'Assess all visuals in each selected family; choose the worst known compliance or Cannot assess if evidence is missing.',statusFailure:'Critical correction required',statusPartial:'Partial critical deficiency: review before deciding',statusPending:'Assessment has pending checks',statusClear:'No critical deficiencies reported',naNote:'Not applicable earns no points. Noncritical N/A is excluded from coverage; critical N/A remains pending. Cannot assess reduces coverage. This is self-reported, not certification.',quickNote:'Essentials retains all critical criteria; it may exceed 22. Full includes all relevant criteria.',noData:'No scored criteria',notComparable:'Rubric 0.4: do not directly compare percentages with other rubric versions.'}
};
const t=k=>extra[state.lang][k]||i18n[state.lang][k]||k;
const featureLabels={rates:['Tasas / porcentajes con denominador','Rates / percentages with denominators'],panels:['Paneles comparables','Comparable panels'],interactive:['Filtros / interacción','Filters / interaction'],dynamic:['Datos que se actualizan','Updating data'],uncertainty:['Rangos / incertidumbre','Ranges / uncertainty'],sensitive:['Datos sensibles o de grupos pequeños','Sensitive or small-group data']};
const loc=pair=>pair[state.lang==='es'?0:1];
const diagnosis=res=>t(({'critical-failure':'statusFailure','critical-partial':'statusPartial','pending':'statusPending','no-critical-flag':'statusClear'})[res.diagnostic]);
let migrated=false;
function invalidate(){state.answers={};assessmentIdentity=null;migrated=false;}
function focusScreen(){const h=$('section-title');h.setAttribute('tabindex','-1');h.focus({preventScroll:true});}

const valLabel=(field,v)=>{const x=(options[field]||[]).find(o=>o[0]===v);return x?(state.lang==='es'?x[1]:x[2]):v};
const activeDimensions=()=>dimensions.filter(d=>selectedRules(state.context).some(q=>q.dimension===d.id));
const dimById=Object.fromEntries(dimensions.map(d=>[d.id,d]));
function textStatic(){document.documentElement.lang=state.lang;$('main-title').textContent=t('title');$('intro').textContent=t('intro');$('header-articles').textContent=t('headArticles');$('header-products').textContent=t('headProducts');$('header-about').textContent=t('headAbout');$('header-articles').href=state.lang==='es'?'/articles/es/':'/articles/en/';$('rail-articles').href=$('header-articles').href;$('author-link').textContent=t('author');$('course-tvd').href=state.lang==='es'?'/tecnicas-visualizacion-datos/es/':'/tecnicas-visualizacion-datos/';$('course-scd').href=state.lang==='es'?'/storytelling-con-datos/es/':'/storytelling-con-datos/';document.title=state.lang==="es"?"Checklist de visualización de datos | Studios216":"Data Visualization Quality Checklist | Studios216";
 const bits={
 "lab-eyebrow":["STUDIOS216 · LABORATORIO DE VISUALIZACIÓN DE DATOS", "STUDIOS216 · DATA VISUALIZATION LAB"],
 "lab-free":["GRATIS", "FREE"],
 "lab-cta":["Configurar mi evaluación →", "Set up my assessment →"],
 "lab-privacy":["Gratis · Sin cuenta · Respuestas en tu navegador", "Free · No account · Answers stay in your browser"],
 "lab-head":["Cómo funciona la lista de comprobación visual", "How the data visualization checklist works"],
 "lab-a":["01 · Define el contexto", "01 · Define the context"],
 "lab-ap":["Elige qué quieres comunicar, a quién y en qué formato. Comparar categorías o explicar una tendencia requiere criterios distintos.", "Choose what to communicate, to whom and in which format. Comparing categories or explaining a trend calls for different criteria."],
 "lab-b":["02 · Revisa con criterio", "02 · Review with purpose"],
 "lab-bp":["Revisa integridad, claridad y atención visual. Si un criterio requiere comprobación, déjalo pendiente: la cobertura reflejará lo que has podido evaluar.", "Review integrity, clarity and visual attention. If a criterion needs verification, leave it pending: coverage reflects what you could assess."],
 "lab-c":["03 · Decide qué mejorar", "03 · Decide what to improve"],
 "lab-cp":["Revisa los resultados y decide qué mejorar. Descarga el plan completo en TXT, JSON o Markdown, o imprime el informe en PDF. Cada hallazgo ofrece orientación; también puedes llevar el prompt Markdown a una IA externa.", "Review the results and decide what to improve. Download the complete plan in TXT, JSON or Markdown, or print the report to PDF. Each finding provides guidance; you can also take the Markdown prompt to an external AI."],
 "lab-method":["¿Qué evalúa el laboratorio?", "What does the lab evaluate?"],
 "lab-methodtext":["El laboratorio reúne 77 criterios en ocho dimensiones y 14 familias de visualización, entre ellas barras, líneas, dispersión, mapas de calor, áreas, puntos pareados, rangos y cronogramas Gantt. Las preguntas se adaptan a la tarea analítica, audiencia, medio, subtipo de gráfico y características pertinentes. Esencial conserva los controles críticos aplicables; Completa incluye todos los criterios pertinentes.", "The lab has 77 criteria across eight dimensions and 14 visualization families, including bar and line charts, scatterplots, heatmaps, area charts, paired dots, ranges and Gantt charts. Questions adapt to your analytical task, audience, medium, chart subtype and relevant features. Essentials retains applicable critical checks; Full includes all relevant criteria."],
 "lab-score":["Cómo interpretar la evaluación", "How to interpret the assessment"],
 "lab-scoretext":["El cumplimiento observado mide únicamente las respuestas puntuadas. La cobertura indica la proporción de criterios seleccionados que pudiste evaluar, excluyendo los N/A no críticos. Un criterio crítico parcialmente cumplido sigue siendo prioritario; los desconocidos o N/A críticos requieren comprobación. Una puntuación alta no demuestra que un gráfico sea correcto.", "Observed compliance measures only scored answers. Coverage shows the proportion of selected criteria you could assess, excluding noncritical N/A answers. A partially met critical criterion remains a priority; unknown or critical N/A answers require verification. Even a high score does not establish that a chart is accurate."],
 "lab-ai":["Lleva tus hallazgos a tu IA preferida", "Take your findings to your preferred AI"],
 "lab-aip":["Lleva el prompt Markdown a ChatGPT, Claude o Gemini. Si necesitas revisar el original, compártelo directamente con la IA externa que elijas.", "Take the Markdown prompt to ChatGPT, Claude or Gemini. If you need to review the original, share it directly with your chosen external AI."],
 "lab-boundary":["Esta es una autoevaluación educativa, no una inspección automática del gráfico ni una certificación técnica. Tus respuestas permanecen en tu navegador; la grabación de sesiones está desactivada en esta herramienta. Verifica las mejoras sobre el original.", "This is an educational self-assessment, not automated chart inspection or technical certification. Your answers stay in your browser; session replay is disabled on this tool. Verify improvements against the original."],
 "lab-close":["Vuelve a tu visualización con un propósito: que la forma ayude a comprender los datos.", "Return to your visualization with a purpose: let its form help people understand the data."],
 "lab-role":["Ingeniero · Autor · Instructor", "Engineer · Author · Instructor"],
 'skip':['Ir a la evaluación','Skip to assessment'],
 'rail-author':['AUTOR','AUTHOR'],'rail-course':['CURSO RELACIONADO','RELATED COURSE'],
 'rail-next':['SIGUIENTE PASO','NEXT STEP'],'rail-deeper':['PROFUNDIZA','EXPLORE MORE'],
 "rail-description":["Desarrolla criterio para elegir, corregir y mejorar tus gráficos.", "Develop judgment for choosing, correcting and improving your charts."],
 "rail-story-description":["Integra tus hallazgos en una presentación, desde la planificación hasta el ensayo.", "Integrate findings into a presentation, from planning through rehearsal."],
 "rail-notice":["Profundiza a tu ritmo con los recursos relacionados.", "Explore related resources at your own pace."],
 'rail-data-title':['Técnicas de Visualización de Datos','Data Visualization Techniques'],
 'rail-story-title':['Storytelling con datos','Storytelling with Data'],
 'rail-course-cta':['Explorar curso →','Explore course →'],
 'rail-articles':['Artículos de Studios216 →','Studios216 articles →'],
 'rail-article-1':['De Excel a WattsWise →','From Spreadsheets to WattsWise →'],
 'rail-article-2':['Triángulo de potencia →','Bidirectional Power Triangle →'],
 'rail-articles-title':['Otros artículos sobre datos e ingeniería','More articles on data and engineering'],
 'rail-article-text':['Ejemplos y análisis para profundizar.','Examples and deeper analysis.'],
 'footer-notice':['Autoevaluación educativa orientativa, no inspección automática ni certificación técnica.','Educational self-assessment, not automatic visual inspection or technical certification.'],
 'privacy-label':['Privacidad','Privacy']
 };
 document.querySelectorAll('[data-localize]').forEach(e=>{let pair=bits[e.dataset.localize];if(pair)e.textContent=pair[state.lang==='es'?0:1];});
 for(const [id,alts,labels] of [
  ['course-tvd',['Portada del curso Técnicas de Visualización de Datos','Técnicas de Visualización de Datos course cover'],['Técnicas de Visualización de Datos','Data Visualization Techniques']],
  ['course-scd',['Portada del curso Storytelling con datos','Storytelling con datos course cover'],['Storytelling con datos','Storytelling with Data']]
 ]){
   const node=$(id),langIndex=state.lang==='es'?0:1;
   node.querySelector('img').alt=alts[langIndex];
   node.setAttribute('aria-label',labels[langIndex]);
   node.dataset.analyticsDestination=node.getAttribute('href');
 }
 let toolsLink=$('head-tools');
 if(!toolsLink){
   toolsLink=document.createElement('a');
   toolsLink.id='head-tools';
   $('site-nav').insertBefore(toolsLink,$('site-nav').querySelector('.lang-toggle'));
 }
 toolsLink.textContent=state.lang==='es'?'Herramientas':'Tools';
 toolsLink.href=state.lang==='es'?'/es/herramientas/':'/tools/';
 $('site-nav').setAttribute('aria-label',state.lang==='es'?'Navegación principal':'Main navigation');
 $('rail-article-1').href=state.lang==='es'?'/articles/es/de-excel-a-wattswise-en-216-horas/':'/articles/en/from-spreadsheets-to-wattswise-in-216-hours/';
 $('rail-article-2').href=state.lang==='es'?'/articles/es/triangulo-de-potencia-bidireccional/':'/articles/en/bidirectional-power-triangle/';
}
function button(label,id,primary=false){return `<button class="btn${primary?' primary':''}" id="${id}" type="button">${label}</button>`;}
function navBar(title,phase,current,total,pct){$('section-title').textContent=title;$('phase-label').textContent=phase;$('step-count').textContent=`${t('step')} ${current} ${t('of')} ${total}`;$('progress-label').textContent=t('progress');$('progress-percent').textContent=`${pct}%`;$('progress-bar').style.width=`${pct}%`;}
function chartLabel(value){const found=options.chart.find(x=>x[0]===value);return found?found[state.lang==='es'?1:2]:value;}
const subtypeLabels={
 simple:['Simple','Simple'],grouped:['Barras agrupadas','Grouped bars'],stacked:['Apilado','Stacked'],stacked100:['Apiladas al 100 %','100% stacked'],
 basic:['Serie observada','Observed series'],forecast:['Incluye pronóstico','Includes forecast'],pie:['Pastel','Pie'],donut:['Dona','Donut'],scatter:['Puntos','Points'],bubble:['Burbujas','Bubble chart'],likert:['Encuestas / Likert','Survey / Likert'],single:['Puntos individuales','Single dots'],paired:['Puntos pareados','Paired dots']
};
function renderSetup(){
 navBar(t('start'),'STUDIOS216 · VISUAL QUALITY LAB',1,1,0);
 const renderSelect=key=>`<div class="field"><label for="${key}">${t(key)}</label><select id="${key}">${options[key].map(x=>`<option value="${x[0]}"${state.context[key]===x[0]?' selected':''}>${state.lang==='es'?x[1]:x[2]}</option>`).join('')}</select></div>`;
 $('screen').innerHTML=`<p class="screen-intro">${t('scope')}</p>${renderSelect('chart')}<div id="chart-details"></div>${['task','purpose','medium','audience','depth'].map(renderSelect).join('')}<div id="delivery-details"></div><div id="feature-details"></div><p class="hint">${t('quickNote')}</p><div id="context-advice"></div><div class="notice">${t('testOnly')}</div><div class="small-actions" id="restore-actions"></div>`;
 function renderDependent(){
   const chart=state.context.chart;
   const choices=SUBTYPES[chart]||[];
   const opts=(values,selected)=>values.map(x=>'<option value="'+x+'"'+(selected===x?' selected':'')+'>'+ (['unknown','multiple'].includes(x)?t(x):loc(subtypeLabels[x]))+'</option>').join('');
   if(choices.length){
     if(![...choices,'unknown','multiple'].includes(state.context.subtype))state.context.subtype='unknown';
     $('chart-details').innerHTML='<div class="field"><label for="subtype">'+t('subtype')+'</label><select id="subtype">'+opts([...choices,'unknown','multiple'],state.context.subtype)+'</select></div>';
     $('subtype').addEventListener('change',e=>{state.context.subtype=e.target.value;invalidate();renderAdvisory();});
   } else if(chart==='dashboard'){
     $('chart-details').innerHTML='<fieldset class="components"><legend>'+t('components')+'</legend><p class="hint">'+t('allComponents')+'</p><div class="component-grid">'+DASH_COMPONENTS.map(c=>'<label class="component-option"><input type="checkbox" value="'+c+'" '+(state.context.components.includes(c)?'checked':'')+'><span>'+chartLabel(c)+'</span></label>').join('')+'</div><div id="component-types"></div></fieldset>';
     const renderTypes=()=>{
       $('component-types').innerHTML=state.context.components.filter(c=>SUBTYPES[c]?.length).map(c=>'<div class="field"><label for="component-'+c+'">'+chartLabel(c)+' · '+t('subtype')+'</label><select id="component-'+c+'" data-component="'+c+'">'+opts([...SUBTYPES[c],'unknown','multiple'],state.context.componentSubtypes[c]||'unknown')+'</select></div>').join('');
       $('component-types').querySelectorAll('select').forEach(sel=>sel.addEventListener('change',()=>{state.context.componentSubtypes[sel.dataset.component]=sel.value;invalidate();renderAdvisory();}));
     };
     $('chart-details').querySelectorAll('input[type="checkbox"]').forEach(box=>box.addEventListener('change',()=>{
       state.context.components=Array.from($('chart-details').querySelectorAll('input:checked')).map(input=>input.value);
       state.context.componentSubtypes=Object.fromEntries(state.context.components.filter(c=>SUBTYPES[c]?.length).map(c=>[c,state.context.componentSubtypes[c]||'unknown']));
       invalidate();renderTypes();renderAdvisory();
     }));
     renderTypes();
   } else $('chart-details').innerHTML='';
   $('delivery-details').innerHTML=state.context.medium==='slides'?'<div class="field"><label for="delivery">'+t('delivery')+'</label><select id="delivery">'+['unknown','live','standalone','both'].map(v=>'<option value="'+v+'"'+(state.context.delivery===v?' selected':'')+'>'+t(v)+'</option>').join('')+'</select></div>':'';
   if($('delivery'))$('delivery').addEventListener('change',e=>{state.context.delivery=e.target.value;invalidate();renderAdvisory();});
   $('feature-details').innerHTML='<fieldset class="components"><legend>'+t('features')+'</legend><p class="hint">'+t('featureHint')+'</p><div class="component-grid">'+FEATURES.map(v=>'<label class="component-option"><input type="checkbox" value="'+v+'" '+(state.context.features.includes(v)?'checked':'')+'><span>'+loc(featureLabels[v])+'</span></label>').join('')+'</div></fieldset>';
   $('feature-details').querySelectorAll('input').forEach(box=>box.addEventListener('change',()=>{
     state.context.features=Array.from($('feature-details').querySelectorAll('input:checked')).map(x=>x.value);invalidate();renderAdvisory();
   }));
   renderAdvisory();
 }
 function renderAdvisory(){
   const mismatch=compatibility(state.context);
   $('context-advice').innerHTML=mismatch?`<div class="advice" role="note"><strong>${t('compat')}</strong><p>${t('alt')}: ${mismatch.alternatives.map(chartLabel).join(' · ')}</p></div>`:'';
 }
 for(const key of Object.keys(options)){$(key).addEventListener('change',e=>{
   state.context[key]=e.target.value;
   invalidate();
    if(key==='chart'){state.context.subtype='unknown';renderDependent();}else if(key==='medium')renderDependent();else renderAdvisory();
 });}
 renderDependent();
 const saved=readDraft();if(saved){$('restore-actions').innerHTML=button(t('restore'),'restore');$('restore').addEventListener('click',()=>{Object.assign(state,saved);assessmentIdentity=null;migrated=Boolean(saved.migrated);render();});}
 $('actions').innerHTML=`<span></span>${button(t('begin'),'next',true)}`;
 $('next').addEventListener('click',()=>{
   if(state.context.chart==='dashboard'&&!state.context.components.length){
     $('context-advice').innerHTML=`<div class="alert" role="alert">${state.lang==='es'?'Selecciona al menos un componente.':'Choose at least one dashboard component.'}</div>`;return;
   }
   state.phase='questions';state.step=0;render();focusScreen();
 });
}

function renderQuestions(){
 const groups=groupQuestions(state.context);
 if(!groups.length){state.phase='setup';render();return;}
 state.step=Math.min(Math.max(state.step,0),groups.length-1);
 const questions=groups[state.step];
 const calc=calculate(state.context,state.answers);
 const progress=Math.round(calc.answered/calc.selectedCount*100);
 const startDim=dimById[questions[0].dimension].title[state.lang];
 const endDim=dimById[questions[questions.length-1].dimension].title[state.lang];
 const heading=startDim===endDim?startDim:`${startDim} · ${endDim}`;
 navBar(heading,t('phase'),state.step+1,groups.length,progress);
 const vals=[[2,t('yes'),''],[1,t('partial'),''],[0,t('no'),'low'],['na',t('na'),'na'],['ne',t('ne'),'ne']];
 let lastDim='';
 const cards=questions.map(q=>{
   const showDim=q.dimension!==lastDim;
   lastDim=q.dimension;
   const part=showDim?`<div class="dimension-caption"><span>${dimById[q.dimension].title[state.lang]}</span></div>`:'';
   return `${part}<article class="question" data-question="${q.id}"><div class="question-top"><h3 id="question-${q.id}">${q.title[state.lang]}</h3><span class="question-id">${q.id}</span></div>${q.critical?`<div class="critical">⚑ ${t('critical')}</div>`:''}<div class="choices" role="group" aria-labelledby="question-${q.id}">${vals.map(([v,label,cls])=>`<button type="button" class="choice ${cls}" data-answer="${q.id}" data-value="${v}" aria-pressed="${state.answers[q.id]===v}" ${v==='ne'?`title="${state.lang==='es'?'No puedo evaluarlo':'I cannot assess this'}"`:''}>${label}</button>`).join('')}</div><details class="help"><summary>${t('tip')}</summary>${q.problem?`<p><strong>${t('why')}:</strong> ${q.problem[state.lang]}</p>`:''}<p><strong>${t('action')}:</strong> ${q.tip[state.lang]}</p>${q.verify?`<p><strong>${t('verify')}:</strong> ${q.verify[state.lang]}</p>`:''}</details></article>`;
 }).join('');
 $('screen').innerHTML=`<p class="screen-intro compact-intro"><strong>${questions.length} ${t('groupCount')}</strong> · ${state.lang==='es'?'Responde según tu gráfico real.':'Answer using the chart you actually have.'} <span class="group-note">${t('groupNote')}</span></p>${cards}<div id="feedback" aria-live="polite"></div><div class="notice">${t('naNote')}</div>`;
 if(migrated)$('screen').insertAdjacentHTML('afterbegin','<div class="notice" role="status">'+t('legacy')+'</div>');
 $('screen').querySelectorAll('[data-answer]').forEach(b=>b.addEventListener('click',()=>{
   let v=b.dataset.value;
   v=['0','1','2'].includes(v)?Number(v):v;
   state.answers[b.dataset.answer]=v;
   const parent=b.closest('.question');
   parent.querySelectorAll('[data-answer]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
   const pct=Math.round(calculate(state.context,state.answers).answered/calc.selectedCount*100);
   $('progress-percent').textContent=`${pct}%`;
   $('progress-bar').style.width=`${pct}%`;
   $('feedback').innerHTML='';
 }));
 $('actions').innerHTML=`${button(t('back'),'back')}<div class="small-actions">${button(t('save'),'save')}${button(state.step===groups.length-1?t('results'):t('next'),'next',true)}</div>`;
 $('back').addEventListener('click',()=>{
   if(state.step===0)state.phase='setup';
   else state.step--;
   render();focusScreen();
 });
 $('save').addEventListener('click',()=>{
   try{
     localStorage.setItem(STORAGE,JSON.stringify({schema:SCHEMA,lang:state.lang,phase:state.phase,step:state.step,context:state.context,answers:state.answers}));
     $('feedback').innerHTML=`<div class="notice">${t('saved')}</div>`;
   }catch(_){$('feedback').innerHTML='<div class="alert">Storage unavailable / Almacenamiento no disponible.</div>';}
 });
 $('next').addEventListener('click',()=>{
   if(!questions.every(q=>Object.hasOwn(state.answers,q.id))){
     $('feedback').innerHTML=`<div class="alert" role="alert">${t('unanswered')}</div>`;
     $('feedback').scrollIntoView({behavior:'smooth',block:'nearest'});
     return;
   }
   if(state.step===groups.length-1)state.phase='results';
   else state.step++;
   render();focusScreen();
 });
}

function fmt(v){return v===null?t('none'):`${v}%`;}
function reportPayload(){
 const result=calculate(state.context,state.answers);
 if(result.remaining)throw new Error('Assessment incomplete');
 if(!assessmentIdentity){
  const id=typeof crypto!=='undefined'&&crypto.randomUUID?crypto.randomUUID():
   'vql-'+Date.now().toString(36)+'-'+Math.random().toString(36).slice(2,11);
  assessmentIdentity={id,created_at:new Date().toISOString()};
 }
 const base={schema:SCHEMA,assessment_id:assessmentIdentity.id,created_at:assessmentIdentity.created_at,language:state.lang,
  context:{...state.context,components:state.context.chart==='dashboard'?[...state.context.components]:[],componentSubtypes:state.context.chart==='dashboard'?{...state.context.componentSubtypes}:{},features:[...state.context.features]},
  chart_task_advisory:compatibility(state.context),answers:{...state.answers},
  result:{selected_count:result.selectedCount,answered_count:result.answered,not_applicable:result.na,
    not_evaluable:result.unknown,points_earned:result.score,points_possible_evaluated:result.max,
    observed_percentage:result.pct,coverage_percentage:result.coverage,
    critical_rule_ids:result.critical,critical_partial_ids:result.criticalPartial,critical_unverified_ids:result.criticalUnverified,diagnostic:result.diagnostic,eligible_count:result.eligibleCount,coverage_base:result.selectedCount-result.excludedNA,excluded_noncritical_na:result.excludedNA,
    by_dimension:result.byDimension}};
 const labels={chart:valLabel('chart',state.context.chart),task:valLabel('task',state.context.task),
  purpose:valLabel('purpose',state.context.purpose),medium:valLabel('medium',state.context.medium),
  audience:valLabel('audience',state.context.audience),depth:valLabel('depth',state.context.depth)};
 if(SUBTYPES[state.context.chart]?.length)
  labels.subtype=subtypeLabels[state.context.subtype]?.[state.lang==='es'?0:1]||t(state.context.subtype);
 if(state.context.chart==='dashboard')labels.components=state.context.components.map(c=>chartLabel(c)+(SUBTYPES[c]?.length?' · '+(subtypeLabels[state.context.componentSubtypes[c]]?loc(subtypeLabels[state.context.componentSubtypes[c]]):t(state.context.componentSubtypes[c]||'unknown')):''));
 labels.features=state.context.features.map(v=>loc(featureLabels[v]));if(state.context.medium==='slides')labels.delivery=t(state.context.delivery);
 return enrichAssessment(base,selectedRules(state.context),dimensions,state.lang,labels);
}

const handoffText={
 es:{
  title:'Convierte tu diagnóstico en mejoras reales',
  description:'Descarga una guía con instrucciones y hallazgos específicos de tu evaluación. Puedes utilizarla en ChatGPT, Claude, Gemini u otra IA compatible. Son herramientas externas; esta página no incluye una IA que edite gráficos.',
  first:'1. Prompt de mejora (.md)',firstDescription:'Guía autosuficiente con todos los hallazgos, prioridades, recomendaciones y comprobaciones.',
  second:'2. Resultados de evaluación (.json)',secondDescription:'Respuestas y puntuaciones estructuradas que comparten el ID del archivo Markdown.',
  third:'3. Tu gráfico o archivo original',thirdDescription:'Adjunta a tu IA el Excel, dashboard, presentación, gráfico, código o dataset cuando quieras que trabaje sobre la visualización. No se sube nada aquí.',
  flow:'¿Cómo utilizarlos?',flowText:'Abre ChatGPT, Claude, Gemini u otra IA compatible y comparte el Markdown. Puedes añadir el JSON para mayor detalle. Para editar un gráfico, adjunta el archivo original directamente a esa IA. Pide una copia mejorada que conserve datos, fórmulas y funcionalidades.',
  caution:'Sin gráfico ni datos, la IA puede orientar, pero no debería afirmar que corrigió el archivo. Evita compartir información confidencial sin autorización.',
  downloads:'Descargas de tu evaluación',md:'Prompt IA · MD',json:'Resultados · JSON',pdf:'Informe · PDF',txt:'Resumen · TXT',
  noUpload:'Studios216 no recibe tu archivo original ni envía las respuestas a una IA.'
 },
 en:{
  title:'Turn your assessment into real improvements',
  description:'Download a guide with instructions and findings specific to your assessment. Use it with ChatGPT, Claude, Gemini, or another compatible AI. These services are external; this page does not include an AI that edits charts.',
  first:'1. Improvement prompt (.md)',firstDescription:'Self-contained guide with every finding, priority, recommendation, and verification step.',
  second:'2. Assessment results (.json)',secondDescription:'Structured answers and scores with the same assessment ID as the Markdown.',
  third:'3. Your original chart or file',thirdDescription:'Attach your Excel workbook, dashboard, presentation, chart, code, or dataset directly to your AI if you want changes to the visualization. Nothing is uploaded here.',
  flow:'How to use them',flowText:'Open ChatGPT, Claude, Gemini, or another compatible AI and share the Markdown. You can add the JSON for more detail. To edit a chart, attach the original file directly to that AI. Request an improved copy that preserves data, formulas, and features.',
  caution:'Without the chart or data, the AI can guide you but should not claim it edited your file. Avoid sharing confidential information without authorization.',
  downloads:'Your assessment downloads',md:'AI prompt · MD',json:'Results · JSON',pdf:'Report · PDF',txt:'Summary · TXT',
  noUpload:'Studios216 does not receive your original file or send answers to any AI.'
 }
};
function renderHandoffPanel(){
 const c=handoffText[state.lang];
 const item=(number,title,description)=>'<div class="handoff-item"><span class="handoff-item__icon" aria-hidden="true">'+number+'</span><div><h4>'+title+'</h4><p>'+description+'</p></div></div>';
 const option=(id,label,extra='')=>'<button type="button" id="'+id+'" class="handoff-download '+extra+'">'+label+'</button>';
 return '<section class="ai-handoff" aria-labelledby="ai-handoff-title">'+
  '<div class="ai-handoff__eyebrow">STUDIOS216 · VISUAL QUALITY LAB</div>'+
  '<h3 id="ai-handoff-title">'+c.title+'</h3><p class="ai-handoff__intro">'+c.description+'</p>'+
  '<div class="handoff-items">'+item('01',c.first,c.firstDescription)+item('02',c.second,c.secondDescription)+item('03',c.third,c.thirdDescription)+'</div>'+
  '<div class="handoff-guide"><h4>'+c.flow+'</h4><p>'+c.flowText+'</p><p class="handoff-guide__caution">'+c.caution+'</p></div>'+
  '<p class="handoff-no-upload">'+c.noUpload+'</p></section>'+
  '<section class="handoff-download-panel" aria-labelledby="handoff-download-title"><h3 id="handoff-download-title">'+c.downloads+'</h3>'+
  '<div class="handoff-download-grid">'+option('md',c.md,'handoff-download--primary')+option('json',c.json)+option('pdf',c.pdf)+option('txt',c.txt,'handoff-download--secondary')+'</div></section>';
}

function renderResults(){const res=calculate(state.context,state.answers);if(res.remaining){state.phase='questions';state.step=Math.max(0,groupQuestions(state.context).findIndex(g=>g.some(q=>!Object.hasOwn(state.answers,q.id))));render();return;}
navBar(t('report'),'STUDIOS216 · DATA QUALITY REPORT',groupQuestions(state.context).length,groupQuestions(state.context).length,100);
const scoreLabel=res.pct===null?t('noData'):fmt(res.pct);
const top=res.recommendations;
const payload=reportPayload();
const rows=dimensions.map(d=>{
 const x=res.byDimension[d.id];if(!x.selected)return '';
 const val=x.total?Math.round(x.scored/x.total*100):null;
 return '<div class="dimension-row"><div><span>'+d.title[state.lang]+'</span><small class="dimension-coverage">'+x.evaluated+'/'+x.applicable+' '+t('evaluated')+' · '+(x.coverage===null?'—':fmt(x.coverage))+(val===null?' · '+t('noData'):'')+'</small></div><div class="scorebar" aria-hidden="true">'+(val===null?'':'<span style="width:'+val+'%"></span>')+'</div><strong>'+(val===null?'—':fmt(val))+'</strong></div>';
}).join('');
const finding=(rule,value)=>'<article class="finding"><p class="key">'+(rule.critical?t('critical')+' · ':'')+rule.id+' · '+(value===1?t('partial'):value===0?t('no'):value==='na'?t('na'):t('ne'))+'</p><h4>'+rule.title[state.lang]+'</h4>'+(rule.problem?'<p><strong>'+t('why')+':</strong> '+rule.problem[state.lang]+'</p>':'')+'<p><strong>'+t('action')+':</strong> '+rule.tip[state.lang]+'</p>'+(rule.verify?'<p><strong>'+t('verify')+':</strong> '+rule.verify[state.lang]+'</p>':'')+'</article>';
const recs=top.map(a=>finding(a.rule,a.value)).join('')||'<p class="muted">'+t('noIssues')+'</p>';
const pending=selectedRules(state.context).filter(q=>state.answers[q.id]==='ne'||(q.critical&&state.answers[q.id]==='na')).map(q=>finding(q,state.answers[q.id])).join('');
const contextSummary=Object.values(payload.context_labels).flat().join(' · ');
const answeredLabel=state.lang==='es'?'respondidos':'answered';
const advisory=compatibility(state.context);
$('screen').innerHTML='<div class="report-content"><div class="report-only"><h1 class="report-print-title">Studios216 — '+t('report')+'</h1><p>'+t('reportIntro')+'</p></div><p class="screen-intro">'+t('reportIntro')+'</p><p class="report-context">'+contextSummary+'<br>ID: '+payload.assessment_id+' · '+payload.created_at+'<br>'+t('notComparable')+'</p><div class="stats"><div class="stat"><strong>'+scoreLabel+'</strong><span>'+t('score')+'</span></div><div class="stat"><strong>'+fmt(res.coverage)+'</strong><span>'+res.max/2+'/'+(res.selectedCount-res.excludedNA)+' · '+t('coverage')+'</span></div><div class="stat critical-summary"><dl><div><dt>'+t('criticalFailure')+'</dt><dd>'+res.critical.length+'</dd></div><div><dt>'+t('criticalPartial')+'</dt><dd>'+res.criticalPartial.length+'</dd></div><div><dt>'+t('unverified')+'</dt><dd>'+res.criticalUnverified.length+'</dd></div></dl></div></div><div class="'+(res.diagnostic==='no-critical-flag'?'notice':'alert')+' diagnostic" role="status"><strong>'+t('diagnostic')+': '+diagnosis(res)+'</strong><p>'+res.answered+'/'+res.selectedCount+' '+answeredLabel+' · '+res.eligibleCount+' '+t('eligible')+' · '+res.excludedNA+' '+(state.lang==='es'?'N/A no críticos excluidos':'noncritical N/A excluded')+'</p></div>'+(res.critical.length?'<div class="alert">'+t('severe')+' ('+res.critical.join(', ')+')</div>':'')+(res.criticalPartial.length?'<div class="alert">'+t('criticalPartial')+': '+res.criticalPartial.join(', ')+'</div>':'')+(res.criticalUnverified.length?'<div class="alert">'+t('unverified')+': '+res.criticalUnverified.join(', ')+'</div>':'')+(advisory?'<div class="advice"><strong>'+t('taskMismatch')+'</strong><p>'+advisory.alternatives.map(chartLabel).join(' · ')+'</p></div>':'')+'<h3 class="result-title">'+t('barTitle')+'</h3>'+rows+'<h3 class="result-title">'+t('fullFindings')+'</h3>'+recs+(pending?'<h3 class="result-title">'+t('pending')+'</h3>'+pending:'')+'<div class="notice report-note">'+t('naNote')+'</div></div>';
$('screen').insertAdjacentHTML('beforeend',renderHandoffPanel());
$('actions').innerHTML=button(t('again'),'reset');$('md').addEventListener('click',()=>download('studios216-ai-improvement-prompt.md',buildAIMarkdown(reportPayload()),'text/markdown'));
$('json').addEventListener('click',()=>download('studios216-visual-diagnostic.json',JSON.stringify(reportPayload(),null,2),'application/json'));
$('txt').addEventListener('click',()=>download('studios216-improvement-plan.txt',buildAIMarkdown(reportPayload()).replace(/^#{1,3} /gm,'').replace(/\*\*/g,''),'text/plain'));
$('pdf').addEventListener('click',()=>window.print());$('reset').addEventListener('click',()=>{if(window.confirm(t('resetConfirm'))){try{localStorage.removeItem(STORAGE);localStorage.removeItem(LEGACY_STORAGE);}catch(_){}state.phase='setup';state.step=0;state.answers={};assessmentIdentity=null;migrated=false;render();}});}
function download(name,content,mime){const blob=new Blob([content],{type:mime+';charset=utf-8'});const href=URL.createObjectURL(blob);const a=document.createElement('a');a.href=href;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(href),1000);}
function readDraft(){try{
 const current=localStorage.getItem(STORAGE),raw=current||localStorage.getItem(LEGACY_STORAGE);
 const x=JSON.parse(raw||'null');if(!x||![SCHEMA,LEGACY_SCHEMA].includes(x.schema)||!['es','en'].includes(x.lang)||!['setup','questions','results'].includes(x.phase))return null;
 const legacy=x.schema===LEGACY_SCHEMA;
 if(!x.context||!Object.keys(options).every(k=>options[k].some(o=>o[0]===x.context[k])))return null;
 const c=x.context;
 if(!Array.isArray(c.components)||c.components.some(v=>!DASH_COMPONENTS.includes(v)))return null;
 const context=Object.fromEntries(Object.keys(options).map(k=>[k,c[k]]));
 context.components=[...new Set(c.components)];
 context.subtype=[...(SUBTYPES[c.chart]||[]),'unknown','multiple'].includes(c.subtype)?c.subtype:'unknown';
 context.delivery=['live','standalone','both','unknown'].includes(c.delivery)?c.delivery:'unknown';
 context.features=legacy?(c.chart==='dashboard'&&c.medium==='web'?['interactive']:[]):(Array.isArray(c.features)?[...new Set(c.features.filter(v=>FEATURES.includes(v)))]:[]);
 context.componentSubtypes=Object.fromEntries(context.components.filter(v=>SUBTYPES[v]?.length).map(v=>[v,!legacy&&[...SUBTYPES[v],'unknown','multiple'].includes(c.componentSubtypes?.[v])?c.componentSubtypes[v]:'unknown']));
 if(!x.answers||typeof x.answers!=='object'||Array.isArray(x.answers))return null;
 const allowed=new Set(selectedRules(context).map(r=>r.id));
 const answers=Object.fromEntries(Object.entries(x.answers).filter(([id,v])=>allowed.has(id)&&[0,1,2,'na','ne'].includes(v)&&(!legacy||!REVISED_IDS.includes(id))));
 return {lang:x.lang,phase:legacy?'questions':x.phase,step:legacy?Math.max(0,groupQuestions(context).findIndex(g=>g.some(r=>!Object.hasOwn(answers,r.id)))):Math.max(0,Number.isInteger(x.step)?x.step:0),context,answers,migrated:legacy};
 }catch(_){return null;}}
function render(){textStatic();document.querySelectorAll('[data-lang]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.lang===state.lang)));if(state.phase==='setup')renderSetup();else if(state.phase==='results')renderResults();else renderQuestions();}
document.querySelectorAll('[data-lang]').forEach(b=>b.addEventListener('click',()=>{if(state.lang!==b.dataset.lang){state.lang=b.dataset.lang;render();}}));
render();
