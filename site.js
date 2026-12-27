(function(){
  var C = window.GUARDIX || {}, LANGS = ["en","fr","es"];
  var saved = null; try{ saved = localStorage.getItem("lang"); }catch(e){}
  var lang = LANGS.indexOf(saved) > -1 ? saved : "en";           // anglais par défaut
  function setLang(l){
    document.documentElement.lang = l; try{ localStorage.setItem("lang", l); }catch(e){}
    document.querySelectorAll("[data-l]").forEach(function(b){ b.classList.toggle("on", b.getAttribute("data-l")===l); });
    document.querySelectorAll(".cur-lang").forEach(function(e){ e.textContent = l.toUpperCase(); });
  }
  function fmt(n){ return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "\u202f"); }   // 11 173 (espace fine)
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
    var nav=document.getElementById("burger"); if(nav) nav.onclick=function(){ document.body.classList.toggle("menu"); };
  });
})();
