(function(){
  var C = window.GUARDIX || {}, LANGS = ["en","fr","es"];
  var saved = null; try{ saved = localStorage.getItem("lang"); }catch(e){}
  var lang = LANGS.indexOf(saved) > -1 ? saved : "en";           // anglais par défaut
  function setLang(l){
    document.documentElement.lang = l; try{ localStorage.setItem("lang", l); }catch(e){}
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
    var an=document.querySelector(".announce"); if(an && !C.api) an.style.display="none";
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
    sky();
    var nav=document.getElementById("burger"); if(nav) nav.onclick=function(){ document.body.classList.toggle("menu"); };
  });
})();
