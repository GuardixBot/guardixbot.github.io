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
    document.querySelectorAll("[data-soon]").forEach(function(el){ if(C.invite) el.style.display="none"; });
    document.querySelectorAll("[data-api-path]").forEach(function(el){   // lien vers le dashboard : seulement si le serveur web est configuré
      if(C.api){ el.href=C.api.replace(/\/$/,"")+el.getAttribute("data-api-path"); } else { el.style.display="none"; }
    });
    if(C.api){   // compteur public : n'apparaît que si l'API répond
      fetch(C.api.replace(/\/$/,"")+"/api/stats").then(function(r){return r.json();}).then(function(d){
        var box=document.getElementById("live"); if(!box||!d||!(d.servers>0)) return;
        document.getElementById("n-servers").textContent=fmt(d.servers);
        if(d.people>0){ document.getElementById("n-members").textContent=fmt(d.people); } else { var mw=document.getElementById("m-wrap"); if(mw) mw.style.display="none"; }   // « joueurs » = personnes différentes ; sans ce chiffre exact, on n'affiche que les serveurs
        box.style.display="";
      }).catch(function(){});
    }

    document.querySelectorAll('a.btn[data-cfg="invite"]').forEach(function(a){ a.classList.add("add"); });
    document.querySelectorAll('a.btn[data-api-path="/dashboard"]').forEach(function(a){ a.classList.add("dash"); });
    document.querySelectorAll('a.btn[data-api-path="/wheel"]').forEach(function(a){ a.classList.add("spin"); });
    var box=document.getElementById("strack");
    if(box){
      var fb=[{name:"Guardix",icon:"logo.png"},{name:"Paradox"},{name:"France Stumble Cups"}];
      var fmtn=function(n){ return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,"\u202f"); };
      var mem={en:"members",fr:"membres",es:"miembros",pt:"membros",ar:"عضو",it:"membri"};
      var build=function(list){
        var one=list.map(function(g){
          var a=document.createElement("div"); a.className="scard";
          var im; if(g.icon){ im=document.createElement("img"); im.src=g.icon; im.alt=""; im.loading="lazy"; } else { im=document.createElement("div"); im.className="sav"; im.textContent=(g.name||"?").trim().charAt(0).toUpperCase(); }
          var t=document.createElement("div"), b=document.createElement("b"); b.textContent=g.name; t.appendChild(b);
          if(g.members>0){ var sm=document.createElement("small"); sm.setAttribute("data-n",g.members); sm.textContent=fmtn(g.members)+" "+(mem[document.documentElement.lang]||mem.en); t.appendChild(sm); }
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
        build(L.map(function(g){ return {name:g.name,icon:g.icon||g.icon_url||"",members:g.member_count||g.members||0}; }));
      }).catch(function(){}); }
      new MutationObserver(function(){ box.querySelectorAll("small[data-n]").forEach(function(sm){ sm.textContent=fmtn(sm.getAttribute("data-n"))+" "+(mem[document.documentElement.lang]||mem.en); }); }).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});
    }
    sky();
    
  });
})();

(function(){
  var C = window.GUARDIX || {}, api = C.api ? C.api.replace(/\/$/,"") : "";
  function $(s,r){ return (r||document).querySelector(s); } function $$(s,r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); }
  function fmt(n){ return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "\u202f"); }
  function countUp(el, to){ var reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches; if(reduce||!to){ el.textContent=fmt(to); return; }
    var t0=null; function step(t){ if(!t0) t0=t; var k=Math.min((t-t0)/1100,1), v=Math.round(to*(1-Math.pow(1-k,3))); el.textContent=fmt(v); if(k<1) requestAnimationFrame(step); } requestAnimationFrame(step); }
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
    function words(){ var l=document.documentElement.lang||"en"; return {won:{en:"won",fr:"gagnée",es:"ganada"}[l], vic:{en:"Victory!",fr:"Victoire !",es:"¡Victoria!"}[l], def:{en:"Defeat",fr:"Défaite",es:"Derrota"}[l], draw:{en:"Draw",fr:"Égalité",es:"Empate"}[l]}; }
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
    $$(".stab").forEach(function(b){ b.onclick=function(){ var k=b.getAttribute("data-shot"); $$(".stab").forEach(function(x){ x.classList.toggle("on",x===b); }); $$(".shot").forEach(function(i){ i.classList.toggle("on",i.getAttribute("data-shot")===k); }); }; });
    /* chiffres + bandeau de serveurs */
    var sc=$("#s-cmds"); if(sc) sc.textContent=(window.CMDS||[]).length||"60+";
    if(C.servers && C.servers.length){ var mq=$("#marq"), tr=$("#marq-track"); if(mq&&tr){ for(var r=0;r<3;r++) C.servers.forEach(function(n){ var s=document.createElement("span"); s.textContent=n; tr.appendChild(s); }); mq.style.display=""; } }
    var sv=$("#s-servers");
    if(sv){
      if(!api){ sv.parentNode.style.display="none"; $("#s-people-box").style.display="none"; }
      else fetch(api+"/api/stats").then(function(r){return r.json();}).then(function(d){
        var run=function(){ countUp(sv,d.servers||0); if(d.people>0) countUp($("#s-people"),d.people); else $("#s-people-box").style.display="none"; };
        if("IntersectionObserver" in window){ var o=new IntersectionObserver(function(e){ if(e[0].isIntersecting){ run(); o.disconnect(); } },{threshold:.3}); o.observe($("#stats")); } else run();
      }).catch(function(){ sv.parentNode.style.display="none"; $("#s-people-box").style.display="none"; });
    }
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
