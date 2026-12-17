"""Trilingual workbench page (EN default, PT, ES)."""
import json
I18N = {'en': {'title': 'Museum Atelier', 'subtitle': 'An educational workbench: museum-inspired projects scored for your audience, time, group and materials — private and offline.', 'bench': 'Workbench — best project', 'ranking': 'All projects by score', 'try': 'Plan your workshop', 'tryhint': 'Paste a brief JSON ({audience, minutes, group_size, materials, themes}) and plan locally.', 'run': 'Plan', 'limits': "Honest limits: generic project templates. Adapt to your museum's collection, space, safety and accessibility; supervise tools for the age group. It does not replace educators or mediation teams.", 'score': 'score', 'minutes': 'minutes', 'facilitators': 'facilitators', 'ready': 'ready projects', 'missing': 'missing', 'none': 'nothing missing', 'steps': 'timed steps', 'difficulty': 'difficulty', 'ideal': 'ideal', 'matched': 'matched themes', 'ok': 'Plan updated.', 'err': 'Invalid brief JSON.', 'object-detectives': 'Object Detectives', 'mosaic-tile': 'Mosaic Tile', 'miniature-gallery': 'Miniature Gallery', 'shadow-theatre': 'Shadow Theatre', 'sound-map': 'Sound Map', 'textile-banner': 'Textile Banner', 'observe': 'Observe the collection', 'sketch': 'Sketch details', 'hypothesize': 'Hypothesize its story', 'present': 'Present to the group', 'design': 'Design your piece', 'make': 'Make it', 'build': 'Build it', 'curate': 'Curate the mini-gallery', 'story': 'Invent the story', 'perform': 'Perform', 'listen': 'Listen to the space', 'map': 'Draw the sound map'}, 'pt': {'title': 'Ateliê de Museus', 'subtitle': 'Uma bancada educativa: projetos inspirados em museus pontuados para seu público, tempo, grupo e materiais — privado e offline.', 'bench': 'Bancada — melhor projeto', 'ranking': 'Todos os projetos por pontuação', 'try': 'Planeje sua oficina', 'tryhint': 'Cole um briefing JSON ({audience, minutes, group_size, materials, themes}) e planeje localmente.', 'run': 'Planejar', 'limits': 'Limites honestos: modelos genéricos de projeto. Adapte ao acervo, espaço, segurança e acessibilidade do seu museu; supervisione ferramentas conforme a idade. Não substitui educadores nem equipes de mediação.', 'score': 'pontuação', 'minutes': 'minutos', 'facilitators': 'facilitadores', 'ready': 'projetos prontos', 'missing': 'faltando', 'none': 'nada faltando', 'steps': 'passos cronometrados', 'difficulty': 'dificuldade', 'ideal': 'ideal', 'matched': 'temas combinados', 'ok': 'Plano atualizado.', 'err': 'JSON de briefing inválido.', 'object-detectives': 'Detetives de Objetos', 'mosaic-tile': 'Azulejo em Mosaico', 'miniature-gallery': 'Galeria em Miniatura', 'shadow-theatre': 'Teatro de Sombras', 'sound-map': 'Mapa Sonoro', 'textile-banner': 'Estandarte Têxtil', 'observe': 'Observar o acervo', 'sketch': 'Desenhar detalhes', 'hypothesize': 'Levantar hipóteses da história', 'present': 'Apresentar ao grupo', 'design': 'Projetar sua peça', 'make': 'Fazer', 'build': 'Construir', 'curate': 'Curar a minigaleria', 'story': 'Inventar a história', 'perform': 'Apresentar a cena', 'listen': 'Escutar o espaço', 'map': 'Desenhar o mapa sonoro'}, 'es': {'title': 'Taller de Museos', 'subtitle': 'Una mesa educativa: proyectos inspirados en museos puntuados para tu público, tiempo, grupo y materiales — privado y sin conexión.', 'bench': 'Mesa — mejor proyecto', 'ranking': 'Todos los proyectos por puntuación', 'try': 'Planifica tu taller', 'tryhint': 'Pega un briefing JSON ({audience, minutes, group_size, materials, themes}) y planifica localmente.', 'run': 'Planificar', 'limits': 'Límites honestos: modelos genéricos de proyecto. Adapta a la colección, el espacio, la seguridad y la accesibilidad de tu museo; supervisa herramientas según la edad. No sustituye a educadores ni equipos de mediación.', 'score': 'puntuación', 'minutes': 'minutos', 'facilitators': 'facilitadores', 'ready': 'proyectos listos', 'missing': 'faltan', 'none': 'no falta nada', 'steps': 'pasos cronometrados', 'difficulty': 'dificultad', 'ideal': 'ideal', 'matched': 'temas coincidentes', 'ok': 'Plan actualizado.', 'err': 'JSON de briefing no válido.', 'object-detectives': 'Detectives de Objetos', 'mosaic-tile': 'Azulejo en Mosaico', 'miniature-gallery': 'Galería en Miniatura', 'shadow-theatre': 'Teatro de Sombras', 'sound-map': 'Mapa Sonoro', 'textile-banner': 'Estandarte Textil', 'observe': 'Observar la colección', 'sketch': 'Dibujar detalles', 'hypothesize': 'Formular hipótesis de su historia', 'present': 'Presentar al grupo', 'design': 'Diseñar tu pieza', 'make': 'Hacerla', 'build': 'Construirla', 'curate': 'Curar la minigalería', 'story': 'Inventar la historia', 'perform': 'Representar', 'listen': 'Escuchar el espacio', 'map': 'Dibujar el mapa sonoro'}}
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1314 — Museum Atelier</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 10% -10%,#7c2d12,transparent),radial-gradient(800px 500px at 110% 110%,#78350f,transparent),#160a03;color:#fff7ed}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ffedd5;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#ea580c,#f59e0b);color:#431407}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#fed7aa;max-width:760px;line-height:1.55}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:14px;margin-top:18px}
.stat{background:rgba(255,255,255,.07);border:1px solid rgba(234,88,12,.4);border-radius:24px;padding:18px;backdrop-filter:blur(14px)}
.stat b{font-size:42px;display:block;color:#fb923c}.stat span{color:#fed7aa}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px}
.tools{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.tool{border-radius:20px;padding:18px;background:linear-gradient(165deg,rgba(234,88,12,.22),rgba(245,158,11,.08));border:2px solid rgba(234,88,12,.45);cursor:pointer}
.tool.sel{border-color:#f59e0b;box-shadow:0 0 22px rgba(234,88,12,.5)}
.tool b{font-size:40px;color:#fb923c;display:block}
.bar{height:12px;border-radius:99px;background:rgba(255,255,255,.15);margin-top:10px;overflow:hidden}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#ea580c,#f59e0b)}
.row{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;padding:13px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#1c0d03;color:#fff7ed;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#ea580c,#f59e0b);color:#431407;cursor:pointer;margin-top:12px}
.note{color:#fdba74;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1314</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="stats" id="stats"></section>
<section class="card"><h2><span data-i18n="bench"></span>: <span id="bestname">–</span></h2>
<div class="tools" id="tools"></div><h3 data-i18n="steps"></h3><div id="steps"></div></section>
<section class="card"><h2 data-i18n="ranking"></h2><div id="rows"></div></section>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="run"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N=__I18N__;
let lang=localStorage.getItem("ara1314-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const t=I18N[lang],best=data.projects[sel];
 document.getElementById("bestname").textContent=t[best.id]||best.id;
 document.getElementById("stats").innerHTML=[[data.brief.minutes,t.minutes],[data.facilitators,t.facilitators],[data.ready_count+"/"+data.projects.length,t.ready]]
  .map(x=>'<div class="stat"><b>'+esc(x[0])+'</b><span>'+x[1]+'</span></div>').join("");
 document.getElementById("tools").innerHTML=data.projects.map((p,i)=>'<article class="tool'+(i===sel?" sel":"")+'" data-i="'+i+'"><strong>'+(t[p.id]||p.id)+'</strong><b>'+p.score+'</b><span>'+t.score+' · '+t.difficulty+' '+p.difficulty+' · '+t.ideal+' '+p.ideal_minutes+' '+t.minutes+'</span><div class="bar"><i style="width:'+p.score+'%"></i></div><p>'+(p.missing_materials.length?t.missing+": "+p.missing_materials.map(esc).join(", "):t.none)+'</p></article>').join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});
 document.getElementById("steps").innerHTML=best.steps.map(s=>'<div class="row"><strong>'+(t[s.code]||s.code)+'</strong><span>'+s.minutes+' '+t.minutes+'</span></div>').join("");
 document.getElementById("rows").innerHTML=data.projects.map(p=>'<div class="row"><strong>'+(t[p.id]||p.id)+'</strong><span>'+t.score+' '+p.score+' · '+t.matched+': '+(p.matched_themes.map(esc).join(", ")||"—")+'</span></div>').join("");}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1314-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/plan",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("input").value=JSON.stringify({audience:"teens",minutes:90,group_size:24,materials:["cardboard","paper","glue","scissors","paint","fabric","string","magnifier"],themes:["photography","craft","sea"]},null,2);
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();}); apply();
</script></body></html>""".replace("__I18N__", json.dumps(I18N, ensure_ascii=False))
