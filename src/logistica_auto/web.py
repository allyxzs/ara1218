"""Trilingual page for ARA 1218 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1218 — Logistics Assistant</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 8% -10%,#5a3d05,transparent),radial-gradient(800px 500px at 110% 110%,#3d2a04,transparent),#171106;color:#fff7e0}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,244,214,.08);border:1px solid rgba(245,197,66,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ffe9b0;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#f5c542,#f59e0b);color:#2a1c02}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#e8cf96;max-width:740px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.15fr 1fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,244,214,.06);border:1px solid rgba(245,197,66,.28);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.tags{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}
.tag{position:relative;cursor:pointer;border:2px dashed rgba(245,197,66,.55);border-radius:16px;padding:20px 16px 14px 34px;background:linear-gradient(150deg,rgba(245,197,66,.16),rgba(255,255,255,.04))}
.tag:before{content:"";position:absolute;left:11px;top:16px;width:13px;height:13px;border-radius:50%;background:#171106;border:2px solid #f5c542}
.tag.sel{border-color:#f5c542;box-shadow:0 0 0 2px rgba(245,197,66,.45),0 10px 30px rgba(245,158,11,.25)}
.tag b{display:block;font-size:16px;line-height:1.3}.tag .big{font-size:30px;font-weight:800;color:#f5c542}
.tag small{color:#e8cf96;display:block;line-height:1.5}
.barcode{height:22px;margin-top:10px;border-radius:4px;background:repeating-linear-gradient(90deg,#ffe9b0 0 3px,transparent 3px 6px,#ffe9b0 6px 7px,transparent 7px 12px);opacity:.55}
.rank{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:11px 14px;border-radius:14px;background:rgba(255,244,214,.06);margin-top:9px}
.rank .bar{flex:1 1 120px;height:12px;border-radius:999px;background:rgba(255,255,255,.12);overflow:hidden}
.rank .bar i{display:block;height:100%;background:linear-gradient(90deg,#f59e0b,#f5c542)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px}
.kpi{background:rgba(255,244,214,.06);border:1px solid rgba(245,197,66,.25);border-radius:20px;padding:16px}
.kpi b{font-size:28px;display:block;color:#f5c542}.kpi span{color:#e8cf96;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
ol.steps{line-height:1.9;padding-left:22px;color:#ffefc4}
textarea{width:100%;min-height:150px;border-radius:16px;border:1px solid rgba(245,197,66,.4);background:#100a02;color:#fff7e0;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#f5c542,#f59e0b);color:#2a1c02;cursor:pointer;margin-top:12px}
.note{color:#d9bd7d;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1218</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="tags"></h2><div class="tags" id="tags"></div>
<p class="note" data-i18n="taghint"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="tasks"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="saveableweek"></span><b id="k-week">–</b></div>
<div class="kpi"><span data-i18n="saveablemonth"></span><b id="k-month">–</b></div>
<div class="kpi"><span data-i18n="coverage"></span><b id="k-cov">–</b></div></div>
<h2 data-i18n="ranking"></h2><div id="ranking"></div>
<h2 data-i18n="checklist"></h2><div id="checklist"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Logistics Assistant",subtitle:"Golden automation tags for your repetitive logistics tasks: estimate saveable hours, score what to automate first and get a checklist — private and offline.",tags:"Automation tags",taghint:"Click a tag to see its suggested automation checklist.",indicators:"Plan indicators",tasks:"Tasks",saveableweek:"Saveable h/week",saveablemonth:"Saveable h/month",coverage:"Coverage",ranking:"Priority ranking",checklist:"Suggested checklist",try:"Plan your tasks",tryhint:"Paste JSON like the example ({\\"tasks\\":[{\\"name\\":...,\\"minutesPerRun\\":6,\\"runsPerWeek\\":120,\\"automatablePct\\":90,\\"errorRatePct\\":4}]}) and plan locally.",analyze:"Build plan",limits:"Honest limits: this plans and estimates automation locally from the numbers you provide. It executes no integration and does not replace professional process analysis.",perweek:"h/week saveable",score:"score",high:"high priority",medium:"medium priority",low:"low priority",errorsavoided:"errors avoided/week",step_map_inputs:"Map inputs, outputs and owners of the task",step_define_rules:"Write the decision rules and exceptions down",step_validate_data:"Add data validation for the frequent errors",step_prototype:"Prototype the automation on real examples",step_run_parallel:"Run manual and automated side by side",step_keep_human_review:"Keep a human review step for the non-automatable part",step_monitor_errors:"Monitor error rate after go-live",step_document:"Document the flow and train the team",ok:"Plan updated.",err:"Invalid JSON or tasks."},
pt:{title:"Assistente de Logística",subtitle:"Etiquetas douradas de automação para suas tarefas repetitivas de logística: estime horas economizáveis, pontue o que automatizar primeiro e receba um checklist — privado e offline.",tags:"Etiquetas de automação",taghint:"Clique numa etiqueta para ver o checklist de automação sugerido.",indicators:"Indicadores do plano",tasks:"Tarefas",saveableweek:"Economizável h/semana",saveablemonth:"Economizável h/mês",coverage:"Cobertura",ranking:"Ranking de prioridade",checklist:"Checklist sugerido",try:"Planeje suas tarefas",tryhint:"Cole JSON como o exemplo ({\\"tasks\\":[{\\"name\\":...,\\"minutesPerRun\\":6,\\"runsPerWeek\\":120,\\"automatablePct\\":90,\\"errorRatePct\\":4}]}) e planeje localmente.",analyze:"Gerar plano",limits:"Limites honestos: isto planeja e estima automação localmente a partir dos números que você fornece. Não executa nenhuma integração nem substitui análise de processo profissional.",perweek:"h/semana economizáveis",score:"score",high:"prioridade alta",medium:"prioridade média",low:"prioridade baixa",errorsavoided:"erros evitados/semana",step_map_inputs:"Mapear entradas, saídas e responsáveis da tarefa",step_define_rules:"Escrever as regras de decisão e as exceções",step_validate_data:"Adicionar validação de dados para os erros frequentes",step_prototype:"Prototipar a automação com exemplos reais",step_run_parallel:"Rodar manual e automatizado lado a lado",step_keep_human_review:"Manter revisão humana na parte não automatizável",step_monitor_errors:"Monitorar a taxa de erros após a entrada em produção",step_document:"Documentar o fluxo e treinar a equipe",ok:"Plano atualizado.",err:"JSON ou tarefas inválidos."},
es:{title:"Asistente de Logística",subtitle:"Etiquetas doradas de automatización para tus tareas repetitivas de logística: estima horas ahorrables, puntúa qué automatizar primero y recibe una lista de pasos — privado y sin conexión.",tags:"Etiquetas de automatización",taghint:"Haz clic en una etiqueta para ver su lista de pasos sugerida.",indicators:"Indicadores del plan",tasks:"Tareas",saveableweek:"Ahorrable h/semana",saveablemonth:"Ahorrable h/mes",coverage:"Cobertura",ranking:"Ranking de prioridad",checklist:"Lista de pasos sugerida",try:"Planifica tus tareas",tryhint:"Pega JSON como el ejemplo ({\\"tasks\\":[{\\"name\\":...,\\"minutesPerRun\\":6,\\"runsPerWeek\\":120,\\"automatablePct\\":90,\\"errorRatePct\\":4}]}) y planifica localmente.",analyze:"Crear plan",limits:"Límites honestos: esto planifica y estima la automatización localmente a partir de los números que aportas. No ejecuta ninguna integración ni sustituye el análisis de procesos profesional.",perweek:"h/semana ahorrables",score:"puntuación",high:"prioridad alta",medium:"prioridad media",low:"prioridad baja",errorsavoided:"errores evitados/semana",step_map_inputs:"Mapear entradas, salidas y responsables de la tarea",step_define_rules:"Escribir las reglas de decisión y las excepciones",step_validate_data:"Añadir validación de datos para los errores frecuentes",step_prototype:"Prototipar la automatización con ejemplos reales",step_run_parallel:"Ejecutar manual y automatizado en paralelo",step_keep_human_review:"Mantener revisión humana en la parte no automatizable",step_monitor_errors:"Monitorear la tasa de errores tras la puesta en marcha",step_document:"Documentar el flujo y formar al equipo",ok:"Plan actualizado.",err:"JSON o tareas no válidos."}};
let lang=localStorage.getItem("ara1218-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
function esc(s){return String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-week").textContent=d.saveable_hours_per_week;
 document.getElementById("k-month").textContent=d.saveable_hours_per_month;
 document.getElementById("k-cov").textContent=d.coverage_pct+"%";
 document.getElementById("tags").innerHTML=d.ranking.map((r,i)=>
  '<div class="tag'+(i===sel?" sel":"")+'" data-i="'+i+'"><b>#'+r.rank+" "+esc(r.name)+'</b>'+
  '<span class="big">'+r.saveable_hours_per_week+'</span> <small>'+t.perweek+" · "+t[r.tier]+'</small>'+
  '<small>'+t.score+" "+r.score+" · "+r.errors_avoidable_per_week+" "+t.errorsavoided+'</small>'+
  '<div class="barcode"></div></div>').join("");
 const max=Math.max(...d.ranking.map(r=>r.score),1);
 document.getElementById("ranking").innerHTML=d.ranking.map(r=>
  '<div class="rank"><strong>#'+r.rank+" "+esc(r.name)+'</strong><span class="bar"><i style="width:'+
  Math.round(r.score/max*100)+'%"></i></span><span>'+t.score+" "+r.score+"</span></div>").join("");
 const cur=d.ranking[sel];
 document.getElementById("checklist").innerHTML="<strong>"+esc(cur.name)+'</strong><ol class="steps">'+
  cur.steps.map(s=>"<li>"+t["step_"+s]+"</li>").join("")+"</ol>";
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1218-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/plan",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({tasks:[{name:"Shipping label printing",minutesPerRun:6,runsPerWeek:120,automatablePct:90,errorRatePct:4},{name:"Freight invoice checking",minutesPerRun:12,runsPerWeek:40,automatablePct:75,errorRatePct:10}]},null,2);
apply();
</script></body></html>
"""
