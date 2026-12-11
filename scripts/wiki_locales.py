"""Wiki locale registry and shared presentation. Only actual reviewed document variants are generated."""
from html import escape
import re
from html.parser import HTMLParser

# Local source integration approves ES/EN parity. Publication still requires explicit build and deployment.
PROJECT_LOCALES={
"dentitrace":("en","es"),"wattswise":("en","es")}
APPROVED_LOCALES={
"dentitrace":("en","es"),"wattswise":("en","es")}
LOCALE_NAMES={
"en":"English","es":"Español","pt":"Português"}
GROUP_LABELS={
 "en":{"docs":"The Product","decisions":"Product & Architecture Decisions","engineering":"Engineering & AI Orchestration"},
 "es":{"docs":"El producto","decisions":"Decisiones de producto y arquitectura","engineering":"Ingeniería y coordinación de IA"}
}
ES={
"Use the product":"Utilizar el producto","Practical guides and tasks":"Guías y tareas prácticas","Understand the decisions":"Comprender las decisiones","Explore engineering evidence":"Explorar evidencias de ingeniería","Human direction, verification and cases":"Dirección humana, verificación y casos",
"Strategic Decisions":"Decisiones estratégicas","Studios 216 Wiki":"Wiki de Studios 216",
"Products":"Productos","Articles":"Artículos","About":"Acerca de","Contact":"Contacto","Skip to content":"Ir al contenido","Studios 216 home":"Inicio de Studios 216","Institutional navigation":"Navegación institucional","Wiki navigation":"Navegación del wiki","Search this wiki":"Buscar en el wiki","Find a topic...":"Buscar un tema...","Enable JavaScript for search.":"Activa JavaScript para buscar.","Search documents and section titles.":"Busca documentos y títulos de secciones.","Wiki documents":"Documentos del wiki","Breadcrumb":"Ruta de navegación","On this page":"En esta página","Adjacent documents":"Documentos anterior y siguiente","Overview":"Portada","Section overview":"Resumen de la sección","The Product":"El producto","The Decisions":"Las decisiones","The Engineering":"La ingeniería","Product & Architecture Decisions":"Decisiones de producto y arquitectura","Engineering & AI Orchestration":"Ingeniería y coordinación de IA","Product wiki · Engineering portfolio":"Wiki de producto · Portafolio de ingeniería","Open DentiTrace":"Abrir DentiTrace","Install on Google Play":"Instalar en Google Play","Product information":"Información del producto","FAQ":"Preguntas frecuentes","Pricing":"Precios","Terms":"Términos","Privacy":"Privacidad","Refund Policy":"Política de reembolsos","Data deletion":"Eliminación de datos","Quick project access":"Acceso rápido a proyectos","Capabilities and clinical workflows":"Capacidades y flujos clínicos","Electrical calculators and connected workflows":"Calculadoras eléctricas y flujos conectados","Rationale and trade-offs":"Fundamentos y compromisos de diseño","Development and case studies":"Desarrollo y casos de estudio","Design rationale and trade-offs":"Fundamentos y compromisos de diseño","Human direction, verification and evidence":"Dirección humana, verificación y evidencia","Documents":"Documentos","Design decisions":"Decisiones de diseño","Case studies":"Casos de estudio","documents":"documentos","decisions":"decisiones","case studies":"casos de estudio","Featured strategic decisions":"Decisiones estratégicas destacadas","Featured engineering cases":"Casos de ingeniería destacados","Strategic decisions":"Decisiones estratégicas","Product Design Decisions":"Decisiones de diseño de producto","Supporting Decisions":"Decisiones de apoyo","Case studies in priority order":"Casos de estudio por orden de prioridad","Engineering case studies":"Casos de estudio de ingeniería","Explore by project":"Explorar por proyecto","Featured decisions and engineering cases":"Decisiones y casos de ingeniería destacados","Start with the rationale behind key design choices, then explore how engineering challenges were addressed.":"Conoce los motivos de las principales decisiones de diseño y cómo se resolvieron los retos de ingeniería.","Product & Engineering Documentation":"Documentación de producto e ingeniería","Dental practice management: clinical continuity, patient records and coordinated work within the clinic.":"Gestión de clínicas dentales: continuidad clínica, historias de pacientes y trabajo coordinado dentro de la clínica.","Electrical engineering calculations: shared context, bidirectional power relationships and connected calculation tools.":"Cálculos de ingeniería eléctrica: contexto compartido, relaciones bidireccionales de potencia y herramientas de cálculo conectadas.","Explore the released product, the choices behind it, and the human-led engineering process.":"Conoce el producto publicado, las decisiones que lo sustentan y el proceso de ingeniería bajo dirección humana.","Explore the electrical calculation tools, the choices behind them, and the human-led engineering process.":"Conoce las herramientas de cálculo eléctrico, las decisiones que las sustentan y el proceso de ingeniería bajo dirección humana.","Scrollable table":"Tabla desplazable","Permanent link to this section":"Enlace permanente a esta sección",
"All":"Todas","Ordered by professional materiality; identifiers retain their original meaning.":"Ordenadas por relevancia profesional; los identificadores conservan su significado original.","Expand each step to explore its responsibility.":"Expande cada etapa para conocer su responsabilidad.","Explore the system components":"Explora los componentes del sistema","Expand a component to inspect its role.":"Expande un componente para conocer su función.","Coordinated domain responsibilities":"Responsabilidades coordinadas del dominio","Conceptual relationships, not an operational topology. The full explanation follows.":"Relaciones conceptuales, no una topología operativa. La explicación completa se encuentra a continuación.","Explore human-led engineering":"Explora la ingeniería bajo dirección humana","Retrospective synthesis of recorded practice; corrective iterations can return to earlier stages.":"Síntesis retrospectiva de prácticas registradas; las iteraciones correctivas pueden regresar a etapas anteriores.","Selected historical milestones":"Hitos históricos seleccionados","All metrics":"Todas las métricas","Controlled browser comparison":"Comparación controlada de navegador","Mixed-dentition fallback · 300 ms simulated latency per request.":"Respaldo de dentición mixta · 300 ms de latencia simulada por solicitud.","One sample per scenario; synthetic records and compiled bundles. Each bar pair uses its own scale. Not a statistical production benchmark.":"Una muestra por escenario; registros sintéticos y paquetes compilados. Cada par de barras utiliza su propia escala. No es un benchmark estadístico de producción.","v1.0.5 source":"fuente v1.0.5",
"Official $project_name information":"Información oficial de $project_name",
"Explore DentiTrace wiki":"Explorar el wiki de DentiTrace","Explore WattsWise wiki":"Explorar el wiki de WattsWise","DentiTrace wiki":"Wiki de DentiTrace","WattsWise wiki":"Wiki de WattsWise","DentiTrace Wiki":"Wiki de DentiTrace","WattsWise Wiki":"Wiki de WattsWise","Project portfolio / DentiTrace":"Portafolio de proyecto / DentiTrace","Project portfolio / WattsWise":"Portafolio de proyecto / WattsWise","Browse all decisions for DentiTrace":"Ver todas las decisiones de DentiTrace","Browse all decisions for WattsWise":"Ver todas las decisiones de WattsWise","Browse all engineering cases for DentiTrace":"Ver todos los casos de ingeniería de DentiTrace","Browse all engineering cases for WattsWise":"Ver todos los casos de ingeniería de WattsWise",
}
def locales(project, publication=False):
 return (APPROVED_LOCALES if publication else PROJECT_LOCALES)[project]
def hub_locales(projects, publication=False):
 return tuple(x for x in LOCALE_NAMES if all(x in locales(p,publication) for p in projects))
def prefix(locale):
 return "/wiki/" if locale=="en" else "/wiki/"+locale+"/"
def translate(label,locale):
 if locale=="en":return label
 if locale!="es":raise ValueError("Missing locale dictionary: "+locale)
 if label in ES:return ES[label]
 m=re.fullmatch(r"Explore (\d+) (decisions|case studies)",label)
 if m:return "Explora "+m[1]+" "+ES[m[2]]
 m=re.fullmatch(r"(\d+\.\d+)% reduction",label)
 if m:return m[1]+"% de reducción"
 if label.startswith("Human: "):
  return label.replace("Human: ","Responsabilidad humana: ",1).replace("AI-assisted: ","Asistencia de IA: ").replace("Control: ","Control: ")
 return label

class LocalizedShell(HTMLParser):
 """Only template/chrome and generated UI, not authored Markdown."""
 def __init__(self,locale):super().__init__(convert_charrefs=True);self.locale=locale;self.parts=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  for k in ("title","aria-label","placeholder"):
   if k in a:a[k]=translate(a[k],self.locale)
  self.parts.append("<"+tag+"".join(" "+k+('="'+escape(v,quote=True)+'"' if v is not None else "") for k,v in a.items())+">")
 def handle_endtag(self,tag):self.parts.append("</"+tag+">")
 def handle_startendtag(self,tag,attrs):self.handle_starttag(tag,attrs)
 def handle_data(self,d):
  s=d.strip();new=translate(s,self.locale)
  self.parts.append(escape(d.replace(s,new,1) if s and s!=new else d,quote=False))
 def handle_comment(self,d):self.parts.append("<!--"+d+"-->")
 def handle_decl(self,d):self.parts.append("<!"+d+">")
def shell(markup,locale):
 if locale=="en":return markup
 parser=LocalizedShell(locale);parser.feed(markup);parser.close();return "".join(parser.parts)
def switch(path,locale,variants):
 if len(variants)<2:return ""
 base=path.removeprefix(prefix(locale));label="Idioma del wiki" if locale=="es" else "Wiki language"
 return '<div class="wiki-language-switch" role="group" aria-label="'+label+'">'+''.join(
  '<a href="'+prefix(l)+base+'" lang="'+l+'" hreflang="'+l+'" data-wiki-lang="'+l+'" aria-label="'+LOCALE_NAMES[l]+'"'+(' aria-current="true"' if l==locale else '')+'>'+l.upper()+'</a>' for l in variants)+'</div>'
def alternate(path,locale,variants):
 if len(variants)<2:return ""
 base=path.removeprefix(prefix(locale))
 return ''.join('<link rel="alternate" hreflang="'+l+'" href="https://studios216.com'+prefix(l)+base+'">' for l in variants)+'<link rel="alternate" hreflang="x-default" href="https://studios216.com'+prefix("en")+base+'">'
