(function(){
  var C = window.GUARDIX || {}, LANGS = ["en","fr","es","pt","ar","it"];
  var saved = null; try{ saved = localStorage.getItem("lang"); }catch(e){}
  var nav2 = ((navigator.language||"en")+"").slice(0,2).toLowerCase();
  var lang = LANGS.indexOf(saved) > -1 ? saved : (LANGS.indexOf(nav2) > -1 ? nav2 : "en");   // langue du navigateur, sinon anglais
  function fallbackLang(l){   // texte absent dans la langue choisie : on montre l'anglais
    try{
      document.querySelectorAll("body .fb").forEach(function(e){ e.classList.remove("fb"); });
      if(l==="en"||l==="fr"||l==="es") return;
      document.querySelectorAll('body [lang="en"]').forEach(function(e){
        var p=e.parentNode, has=false; for(var i=0;i<p.children.length;i++){ if(p.children[i].getAttribute("lang")===l){ has=true; break; } }
        if(!has) e.classList.add("fb");
      });
    }catch(x){}
  }
  function setLang(l){
    document.documentElement.lang = l; document.documentElement.dir = (l==="ar") ? "rtl" : "ltr"; fallbackLang(l); try{ localStorage.setItem("lang", l); }catch(e){}
    document.querySelectorAll("[data-l]").forEach(function(b){ b.classList.toggle("on", b.getAttribute("data-l")===l); });
    document.querySelectorAll(".cur-lang").forEach(function(e){ e.textContent = l.toUpperCase(); });
    document.querySelectorAll(".cur-flag").forEach(function(e){ e.src = "flag-"+l+".svg"; });
  }
  function fmt(n){ return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "\u202f"); }   // 11 173 (espace fine)
  function sky(){   // étoiles qui scintillent + étoiles filantes, dans les sections sombres
    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    document.querySelectorAll(".stars").forEach(function(box){
      var cv=document.createElement("canvas"), cx=cv.getContext("2d"); if(!cx) return;
      box.insertBefore(cv, box.firstChild); var W=0,H=0,stars=[],shoot=null,next=performance.now()+2500,vis=true;
      function size(){ var r=box.getBoundingClientRect(), d=Math.min(window.devicePixelRatio||1,2); W=r.width; H=r.height; cv.width=W*d; cv.height=H*d; cx.setTransform(d,0,0,d,0,0);
        var n=Math.round(W*H/9000); stars=[]; for(var i=0;i<n;i++) stars.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.3+.3,p:Math.random()*6.28,s:Math.random()*1.4+.4}); }
      function draw(t){
        cx.clearRect(0,0,W,H);
        for(var i=0;i<stars.length;i++){ var a=stars[i], o=reduce?.7:.35+.65*(.5+.5*Math.sin(t/1000*a.s+a.p)); cx.globalAlpha=o; cx.fillStyle="#fff"; cx.beginPath(); cx.arc(a.x,a.y,a.r,0,6.283); cx.fill(); }
        if(!reduce){
          if(!shoot && t>next){ shoot={x:Math.random()*W*.8+W*.2,y:Math.random()*H*.4,l:0}; next=t+4000+Math.random()*6000; }
          if(shoot){ shoot.l+=.018; var k=shoot.l, x=shoot.x-k*420, y=shoot.y+k*260, g=cx.createLinearGradient(x,y,x+110,y-68); g.addColorStop(0,"rgba(255,255,255,"+(1-k)+")"); g.addColorStop(1,"rgba(255,255,255,0)");
            cx.globalAlpha=1; cx.strokeStyle=g; cx.lineWidth=1.6; cx.beginPath(); cx.moveTo(x,y); cx.lineTo(x+110,y-68); cx.stroke(); if(k>=1) shoot=null; }
        }
      }
      function loop(t){ if(vis) draw(t); if(!reduce) requestAnimationFrame(loop); }
      size(); window.addEventListener("resize", size);
      if("IntersectionObserver" in window) new IntersectionObserver(function(e){ vis=e[0].isIntersecting; }).observe(box);
      requestAnimationFrame(loop);
    });
  }
  setLang(lang);
  document.addEventListener("DOMContentLoaded", function(){
    setLang(lang);
    document.querySelectorAll("[data-l]").forEach(function(b){ b.onclick=function(){ lang=b.getAttribute("data-l"); setLang(lang); document.querySelectorAll(".dd.open").forEach(function(d){ d.classList.remove("open"); }); }; });
    document.querySelectorAll(".ddb").forEach(function(b){ b.onclick=function(e){ e.stopPropagation(); var d=b.parentNode, was=d.classList.contains("open"); document.querySelectorAll(".dd.open").forEach(function(x){ x.classList.remove("open"); }); if(!was) d.classList.add("open"); }; });
    document.addEventListener("click", function(){ document.querySelectorAll(".dd.open").forEach(function(d){ d.classList.remove("open"); }); });
    
    document.querySelectorAll("[data-cfg]").forEach(function(el){
      var k=el.getAttribute("data-cfg"), v=C[k];
      if(k==="email"){ if(v){ el.textContent=v; el.href="mailto:"+v; } else { el.textContent="[email — set it in config.js]"; var w=document.getElementById("warn"); if(w) w.style.display="block"; } }
      else if(el.tagName==="A"){ if(v){ el.href=v; } else { el.style.display="none"; } }
      else { el.textContent = v || ""; }
    });
    document.querySelectorAll("[data-mail]").forEach(function(a){ if(C.email) a.href="mailto:"+C.email; else a.style.display="none"; });
    document.querySelectorAll("[data-soon]").forEach(function(el){ if(C.invite) el.style.display="none"; });
    document.querySelectorAll("[data-api-path]").forEach(function(el){   // lien vers le dashboard : seulement si le serveur web est configuré
      if(C.api){ el.href=C.api.replace(/\/$/,"")+el.getAttribute("data-api-path"); } else { el.style.display="none"; }
    });
    if(C.api){   // compteur public : n'apparaît que si l'API répond
      fetch(C.api.replace(/\/$/,"")+"/api/stats").then(function(r){return r.json();}).then(function(d){
        var box=document.getElementById("live"); if(!box||!d||!(d.servers>0)) return;
        document.getElementById("n-servers").textContent=fmt(d.servers);
        if(d.people>0){ document.getElementById("n-members").textContent=fmt(d.people); } else { var mw=document.getElementById("m-wrap"); if(mw) mw.style.display="none"; }   // « joueurs » = personnes différentes ; sans ce chiffre exact, on n'affiche que les serveurs
        box.classList.remove("wait");
      }).catch(function(){});
    }

    document.querySelectorAll('a.btn[data-cfg="invite"]').forEach(function(a){ a.classList.add("add"); });
    document.querySelectorAll('a.btn[data-api-path="/dashboard"]').forEach(function(a){ a.classList.add("dash"); });
    document.querySelectorAll('a.btn[data-api-path="/wheel"]').forEach(function(a){ a.classList.add("spin"); });
    var box=document.getElementById("strack");
    if(box){
      var fb=[{name:"Guardix",icon:"logo.png"},{name:"Paradox"},{name:"France Stumble Cups"}];
      var mem={en:"members",fr:"membres",es:"miembros",pt:"membros",ar:"عضو",it:"membri"}, onl={en:"online",fr:"en ligne",es:"en línea",pt:"online",ar:"متصل",it:"online"};
      var label=function(sm){ var l=document.documentElement.lang, o=+sm.getAttribute("data-o"), n=+sm.getAttribute("data-n");
        sm.textContent=""; if(o>0){ sm.appendChild(document.createElement("i")); sm.appendChild(document.createTextNode(fmt(o)+" "+(onl[l]||onl.en)+" · ")); }
        sm.appendChild(document.createTextNode(fmt(n)+" "+(mem[l]||mem.en))); };
      var build=function(list){
        var one=list.map(function(g){
          var link=/^https:\/\/discord\.gg\/[\w-]+$/.test(g.invite||""), a=document.createElement(link?"a":"div"); a.className="scard";
          if(link){ a.href=g.invite; a.target="_blank"; a.rel="noopener"; }
          var im; if(g.icon){ im=document.createElement("img"); im.src=g.icon; im.alt=""; } else { im=document.createElement("div"); im.className="sav"; im.textContent=(g.name||"?").trim().charAt(0).toUpperCase(); }
          var t=document.createElement("div"), b=document.createElement("b"); b.textContent=g.name; t.appendChild(b);
          if(g.members>0){ var sm=document.createElement("small"); sm.setAttribute("data-n",g.members); sm.setAttribute("data-o",g.online||0); label(sm); t.appendChild(sm); }
          a.appendChild(im); a.appendChild(t); return a; });
        var reps=Math.max(2,Math.ceil(2400/Math.max(1,one.length*220)));
        var half=document.createDocumentFragment();
        for(var r=0;r<reps;r++) list.forEach(function(g,i){ half.appendChild(one[i].cloneNode(true)); });
        box.innerHTML=""; box.appendChild(half.cloneNode(true)); box.appendChild(half);
        box.style.animationDuration=Math.max(24,reps*list.length*4)+"s";
      };
      build(fb);
      if(C.api){ fetch(C.api.replace(/\/$/,"")+"/api/showcase").then(function(r){return r.json();}).then(function(d){
        var L=(d&&d.servers)||[]; if(!Array.isArray(L)||!L.length) return;
        build(L.map(function(g){ return {name:g.name,icon:g.icon||g.icon_url||"",members:g.member_count||g.members||0,online:g.online||0,invite:g.invite||""}; }));
      }).catch(function(){}); }
      new MutationObserver(function(){ box.querySelectorAll("small[data-n]").forEach(label); }).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});
    }
    sky();
    
  });
})();

(function(){
  var C = window.GUARDIX || {}, api = C.api ? C.api.replace(/\/$/,"") : "";
  function $(s,r){ return (r||document).querySelector(s); } function $$(s,r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); }
  function fmt(n){ return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "\u202f"); }
  function init(){
    /* thème clair / sombre */
    $$(".theme").forEach(function(b){ b.onclick=function(){ var cur=document.documentElement.getAttribute("data-theme")==="light"?"dark":"light"; document.documentElement.setAttribute("data-theme",cur); try{ localStorage.setItem("theme",cur); }catch(e){} }; });
    /* menu mobile */
    var burger=$("#burger"), drawer=$("#drawer");
    function closeMenu(){ document.body.classList.remove("mopen"); if(burger) burger.setAttribute("aria-expanded","false"); if(drawer) drawer.setAttribute("aria-hidden","true"); }
    if(burger){ burger.onclick=function(){ var o=document.body.classList.toggle("mopen"); burger.setAttribute("aria-expanded",o?"true":"false"); if(drawer) drawer.setAttribute("aria-hidden",o?"false":"true"); }; }
    if(drawer){ $$("a",drawer).forEach(function(a){ a.addEventListener("click",closeMenu); }); }
    document.addEventListener("click",function(e){ if(document.body.classList.contains("mopen") && drawer && !drawer.contains(e.target) && e.target!==burger && !burger.contains(e.target)) closeMenu(); });
    document.addEventListener("keydown",function(e){ if(e.key==="Escape") closeMenu(); });
    /* apparition au défilement */
    var rv=$$(".rv, .card, .split, .step, .cmd, details"); rv.forEach(function(e,i){ e.classList.add("rv"); e.style.setProperty("--d",((i%3)*0.08)+"s"); });
    if("IntersectionObserver" in window){ var io=new IntersectionObserver(function(en){ en.forEach(function(x){ if(x.isIntersecting){ x.target.classList.add("in"); io.unobserve(x.target); } }); },{threshold:.12,rootMargin:"0px 0px -40px 0px"}); rv.forEach(function(e){ io.observe(e); }); } else { rv.forEach(function(e){ e.classList.add("in"); }); }
    /* démo : onglets */
    $$(".dtab").forEach(function(b){ b.onclick=function(){ var k=b.getAttribute("data-demo"); $$(".dtab").forEach(function(x){ x.classList.toggle("on",x===b); }); $$(".dpane").forEach(function(p){ p.classList.toggle("on",p.getAttribute("data-pane")===k); }); }; });
    /* démo : war */
    var us=$("#sc-us"), them=$("#sc-them"), maps=$("#maps"), ver=$("#verdict"), ended=false;
    function words(){ var l=document.documentElement.lang||"en", g=function(o){ return o[l]||o.en; }; return {won:g({en:"won",fr:"gagnée",es:"ganada",pt:"ganho",ar:"فوز",it:"vinta"}), vic:g({en:"Victory!",fr:"Victoire !",es:"¡Victoria!",pt:"Vitória!",ar:"انتصار!",it:"Vittoria!"}), def:g({en:"Defeat",fr:"Défaite",es:"Derrota",pt:"Derrota",ar:"هزيمة",it:"Sconfitta"}), draw:g({en:"Draw",fr:"Égalité",es:"Empate",pt:"Empate",ar:"تعادل",it:"Pareggio"})}; }
    $$("[data-act]").forEach(function(b){ b.onclick=function(){
      if(!us) return; var a=b.getAttribute("data-act"), u=+us.textContent, t=+them.textContent;
      if(a==="end"){ var w=words(); ver.textContent=u>t?w.vic:(u<t?w.def:w.draw); ver.style.color=u>=t?"":"#F87171"; ended=true; return; }
      if(ended){ ended=false; ver.textContent=""; }
      if(a==="us"){ us.textContent=u+1; var li=document.createElement("li"); li.textContent="Map "+(maps.children.length+1)+" · "+words().won; if(maps.children.length>=6) maps.removeChild(maps.firstChild); maps.appendChild(li); }
      if(a==="them+") them.textContent=t+1; if(a==="them-" && t>0) them.textContent=t-1; }; });
    /* démo : composition */
    var P=["AmZz","Quent","Samos","Mano","HydrX","Nxwiz","SkyZz"], vote={AmZz:"in",Quent:"in",Samos:"in",Mano:"out",HydrX:"in",Nxwiz:"in",SkyZz:"maybe"};
    function draw(){ ["in","maybe","out"].forEach(function(k){ var box=$("#l-"+k); if(!box) return; box.textContent=""; var n=0; P.forEach(function(p){ if(vote[p]===k){ var d=document.createElement("div"); d.textContent=p; if(p==="AmZz"){ d.style.fontWeight="700"; } box.appendChild(d); n++; } }); if(!n) box.appendChild(document.createElement("br")); $("#c-"+k).textContent=n; }); }
    $$("[data-vote]").forEach(function(b){ b.onclick=function(){ var v=b.getAttribute("data-vote"); if(v==="shuffle"){ var ins=P.filter(function(p){ return vote[p]==="in"||vote[p]==="maybe"; }); for(var i=ins.length-1;i>0;i--){ var j=Math.floor(Math.random()*(i+1)), tmp=ins[i]; ins[i]=ins[j]; ins[j]=tmp; } P=ins.concat(P.filter(function(p){ return ins.indexOf(p)<0; })); } else { vote.AmZz=v; } draw(); }; });
    draw();
    /* captures du dashboard */
    $$(".dt").forEach(function(b){ b.onclick=function(){ var k=b.getAttribute("data-shot"); $$(".dt").forEach(function(x){ x.classList.toggle("on",x===b); }); $$(".shot").forEach(function(i){ i.classList.toggle("on",i.getAttribute("data-shot")===k); }); }; });
    /* page statut */
    var card=$("#stcard");
    if(card){
      var ok=$("#st-ok").innerHTML, ko=$("#st-ko").innerHTML;
      function check(){
        if(!api){ card.setAttribute("data-state","ko"); $(".stt",card).innerHTML=ko; return; }
        var t0=performance.now();
        fetch(api+"/api/stats",{cache:"no-store"}).then(function(r){ if(!r.ok) throw 0; return r.json(); }).then(function(d){
          card.setAttribute("data-state","ok"); $(".stt",card).innerHTML=ok; $("#st-ms").textContent=Math.round(performance.now()-t0)+" ms"; $("#st-srv").textContent=d.servers>0?fmt(d.servers):"–";
          $("#st-at").textContent=new Date().toLocaleTimeString([], {hour:"2-digit",minute:"2-digit",second:"2-digit"}); }).catch(function(){
          card.setAttribute("data-state","ko"); $(".stt",card).innerHTML=ko; $("#st-ms").textContent="–"; $("#st-at").textContent=new Date().toLocaleTimeString([], {hour:"2-digit",minute:"2-digit",second:"2-digit"}); });
      }
      check(); setInterval(check,30000);
    }
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",init); else init();
})();

/* ===== roue du jour (page d'accueil) : le tirage est fait par le serveur du bot, la page ne fait que l'animer ===== */
(function(){
  var C=window.GUARDIX||{}, api=C.api?C.api.replace(/\/$/,""):"", KEY="gxw", N=12;
  var W={
    en:{login:"Sign in with Discord to spin the wheel.",btn:"Sign in with Discord",spin:"Spin the wheel",go:"Good luck…",lose:"Not this time. Come back tomorrow!",next:"Next spin in",young:"Your Discord account must be at least 14 days old.",err:"The wheel is not available right now. Try again later.",win:"You won 1 month of Premium!",claim:"Claim my prize"},
    fr:{login:"Connecte-toi à Discord pour lancer la roue.",btn:"Se connecter à Discord",spin:"Tourner la roue",go:"Bonne chance…",lose:"Pas cette fois. Reviens demain !",next:"Prochain tour dans",young:"Ton compte Discord doit avoir au moins 14 jours.",err:"La roue n'est pas disponible pour le moment. Réessaie plus tard.",win:"Tu gagnes 1 mois de Premium !",claim:"Récupérer mon lot"},
    es:{login:"Inicia sesión con Discord para girar la ruleta.",btn:"Entrar con Discord",spin:"Girar la ruleta",go:"Suerte…",lose:"Esta vez no. ¡Vuelve mañana!",next:"Próximo giro en",young:"Tu cuenta de Discord debe tener al menos 14 días.",err:"La ruleta no está disponible ahora. Inténtalo más tarde.",win:"¡Ganas 1 mes de Premium!",claim:"Reclamar mi premio"},
    pt:{login:"Entra com o Discord para girar a roda.",btn:"Entrar com o Discord",spin:"Girar a roda",go:"Boa sorte…",lose:"Desta vez não. Volta amanhã!",next:"Próxima volta em",young:"A tua conta Discord deve ter pelo menos 14 dias.",err:"A roda não está disponível agora. Tenta mais tarde.",win:"Ganhaste 1 mês de Premium!",claim:"Receber o prémio"},
    ar:{login:"سجّل الدخول بديسكورد لتدوير العجلة.",btn:"الدخول بديسكورد",spin:"أدر العجلة",go:"حظًا موفقًا…",lose:"ليس هذه المرة. عُد غدًا!",next:"الدورة التالية بعد",young:"يجب أن يكون عمر حسابك على ديسكورد 14 يومًا على الأقل.",err:"العجلة غير متاحة الآن. حاول لاحقًا.",win:"ربحت شهرًا من Premium!",claim:"استلم جائزتي"},
    it:{login:"Accedi con Discord per girare la ruota.",btn:"Accedi con Discord",spin:"Gira la ruota",go:"Buona fortuna…",lose:"Non stavolta. Torna domani!",next:"Prossimo giro tra",young:"Il tuo account Discord deve avere almeno 14 giorni.",err:"La ruota non è disponibile ora. Riprova più tardi.",win:"Hai vinto 1 mese di Premium!",claim:"Ritira il premio"}};
  function t(k){ return (W[document.documentElement.lang]||W.en)[k]; }
  function read(){ try{ var v=localStorage.getItem(KEY)||"", e=+((v.split(":")[2]||"").split(".")[0]); if(e*1000>Date.now()) return v; localStorage.removeItem(KEY); }catch(x){} return ""; }
  function drop(){ token=""; try{ localStorage.removeItem(KEY); }catch(x){} }
  var token="", back=false, m=/^#wheel=(wheel:\d+:\d+\.[0-9a-f]{64})$/.exec(decodeURIComponent(location.hash||""));
  if(m){ token=m[1]; back=true; try{ localStorage.setItem(KEY,token); }catch(x){} history.replaceState(null,"",location.pathname+"#wheel"); } else token=read();   // le jeton ne reste pas dans l'adresse
  function init(){
    var svg=document.getElementById("w-svg"), btn=document.getElementById("w-btn"), msg=document.getElementById("w-msg"), note=document.getElementById("w-note"), sec=document.getElementById("wheel");
    if(!svg) return; if(!api){ sec.style.display="none"; return; }
    var idle=btn.innerHTML, state="idle", until=0, lost=false, rot=0, timer=null;
    var col=["#1E6FD9","#17408F","#2B83E8","#0F2E6E"], ic=["💎","🍀","⭐","🎯","✨","🌙","🔥","🍀","⭐","🎯","✨","🌙"], h="";
    for(var i=0;i<N;i++){ var a=(i-.5)*2*Math.PI/N-Math.PI/2, b=a+2*Math.PI/N; h+='<path d="M0 0L'+(94*Math.cos(a)).toFixed(2)+' '+(94*Math.sin(a)).toFixed(2)+'A94 94 0 0 1 '+(94*Math.cos(b)).toFixed(2)+' '+(94*Math.sin(b)).toFixed(2)+'Z" fill="'+(i?col[i%4]:"#FFC800")+'" stroke="rgba(255,255,255,.45)"/><text transform="rotate('+(i*360/N)+') translate(0 -68)" text-anchor="middle" dominant-baseline="central" font-size="17">'+ic[i]+'</text>'; }
    svg.innerHTML='<g id="w-rot">'+h+'</g><circle r="95" fill="none" stroke="#FFC800" stroke-width="4"/><circle r="17" fill="#0A1128" stroke="#FFC800" stroke-width="3"/><text text-anchor="middle" dominant-baseline="central" font-size="11" font-weight="800" fill="#fff">GX</text>';
    var g=document.getElementById("w-rot");
    function left(){ var s=Math.max(0,Math.round(until-Date.now()/1000)); return [s/3600|0,(s%3600)/60|0,s%60].map(function(n){ return (n<10?"0":"")+n; }).join(":"); }
    function paint(){
      clearInterval(timer); btn.disabled=state==="wait"||state==="done"||state==="young";
      if(state==="idle") btn.innerHTML=idle; else btn.textContent=state==="login"?t("btn"):state==="won"?t("claim"):t("spin");
      msg.textContent=state==="login"?t("login"):state==="wait"?t("go"):state==="young"?t("young"):state==="err"?t("err"):state==="won"?t("win"):"";
      if(state==="done"){ var b=document.createElement("b"); msg.textContent=(lost?t("lose")+" ":"")+t("next")+" "; msg.appendChild(b);
        var tick=function(){ b.textContent=left(); if(until<=Date.now()/1000){ state="idle"; lost=false; paint(); } }; tick(); if(state==="done") timer=setInterval(tick,1000); }
    }
    function call(path,post){ return fetch(api+path,{method:post?"POST":"GET",credentials:"omit",cache:"no-store",headers:token?{Authorization:"Bearer "+token}:{}}).then(function(r){ return r.json().then(function(j){ j.status=r.status; return j; }); }); }
    function status(){ return call("/api/wheel").then(function(j){
        if(j.live) note.style.display="none";   // Premium lancé : les lots existent
        if(j.status===401){ drop(); if(back) state="login"; }
        else if(j.status!==200) state="err";
        else if(j.has_prize) state="won"; else if(!j.old_enough) state="young"; else if(j.spun_today){ state="done"; until=j.next_reset; }
        paint(); }); }
    function turn(win){ return new Promise(function(ok){
        var slice=win?0:1+Math.floor(Math.random()*(N-1)), slow=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches, ms=slow?900:5200;
        rot+=(slow?1:6)*360+((360-slice*360/N-rot%360)%360+360)%360; g.style.transition="transform "+ms+"ms cubic-bezier(.12,.72,.12,1)"; g.style.transform="rotate("+rot+"deg)"; setTimeout(ok,ms+60); }); }
    btn.onclick=function(){
      if(state==="won"){ location.href=api+"/wheel"; return; }
      if(state==="login"){ location.href=api+"/auth/login?next=site"; return; }
      if(!token){ state="login"; paint(); return; }
      state="wait"; paint();
      call("/api/wheel/spin",true).then(function(j){
        if(j.status===401){ drop(); state="login"; paint(); return; }
        if(j.status===403){ state="young"; paint(); return; }
        if(j.status===429){ state="done"; until=j.next_reset; paint(); return; }
        if(j.status!==200) throw 0;
        return turn(j.win).then(function(){ until=j.next_reset; lost=!j.win; state=j.win?"won":"done"; paint(); });
      }).catch(function(){ state="err"; paint(); });
    };
    new MutationObserver(paint).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});
    status().catch(function(){});   // serveur injoignable : le message n'apparaît que si la personne essaie de jouer
    if(back) setTimeout(function(){ sec.scrollIntoView({block:"center"}); },150);
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",init); else init();
})();

/* ===== recherche dans la FAQ ===== */
document.addEventListener("DOMContentLoaded",function(){
  var q=document.getElementById("fq"), none=document.getElementById("fq-none"); if(!q) return;
  function norm(s){ return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,""); }
  function run(){
    var l=document.documentElement.lang||"en", w=norm(q.value).split(/\s+/).filter(Boolean), n=0;
    q.placeholder=q.getAttribute("data-ph-"+l)||q.getAttribute("data-ph-en");
    document.querySelectorAll("#faq details").forEach(function(d){
      var txt=""; d.querySelectorAll('[lang="'+l+'"]').forEach(function(e){ txt+=" "+e.textContent; }); txt=norm(txt);
      var ok=w.every(function(x){ return txt.indexOf(x)>-1; }); d.style.display=ok?"":"none"; if(ok) n++; });
    none.hidden=n>0;
  }
  q.oninput=run; new MutationObserver(run).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]}); run();
});
