(function(){
  var C = window.GUARDIX || {}, LANGS = ["en","fr","es"];
  var saved = null; try{ saved = localStorage.getItem("lang"); }catch(e){}
  var lang = LANGS.indexOf(saved) > -1 ? saved : "en";           // anglais par défaut
  function setLang(l){
    document.documentElement.lang = l; try{ localStorage.setItem("lang", l); }catch(e){}
    document.querySelectorAll("[data-l]").forEach(function(b){ b.classList.toggle("on", b.getAttribute("data-l")===l); });
  }
  setLang(lang);
  document.addEventListener("DOMContentLoaded", function(){
    setLang(lang);
    document.querySelectorAll("[data-l]").forEach(function(b){ b.onclick=function(){ lang=b.getAttribute("data-l"); setLang(lang); }; });
    document.querySelectorAll("[data-cfg]").forEach(function(el){
      var k=el.getAttribute("data-cfg"), v=C[k];
      if(k==="email"){ if(v){ el.textContent=v; el.href="mailto:"+v; } else { el.textContent="[email — set it in config.js]"; var w=document.getElementById("warn"); if(w) w.style.display="block"; } }
      else if(el.tagName==="A"){ if(v){ el.href=v; } else { el.style.display="none"; } }
      else { el.textContent = v || ""; }
    });
    document.querySelectorAll("[data-soon]").forEach(function(el){ if(C.invite) el.style.display="none"; });
    var nav=document.getElementById("burger"); if(nav) nav.onclick=function(){ document.body.classList.toggle("menu"); };
  });
})();
