(function(){
  var C = window.GUARDIX || {};
  var saved = null; try{ saved = localStorage.getItem("lang"); }catch(e){}
  var lang = saved || ((navigator.language||"en").toLowerCase().indexOf("fr")===0 ? "fr" : "en");
  function setLang(l){ document.documentElement.lang = l; try{localStorage.setItem("lang",l);}catch(e){}
    var b=document.getElementById("langbtn"); if(b) b.textContent = l==="fr" ? "English" : "Français"; }
  setLang(lang);
  document.addEventListener("DOMContentLoaded", function(){
    var b=document.getElementById("langbtn"); if(b) b.onclick=function(){ setLang(document.documentElement.lang==="fr"?"en":"fr"); };
    document.querySelectorAll("[data-cfg]").forEach(function(el){
      var k=el.getAttribute("data-cfg"), v=C[k];
      if(k==="email"){ if(v){el.textContent=v; el.href="mailto:"+v;} else {el.textContent="[email — set it in config.js]"; var w=document.getElementById("warn"); if(w) w.style.display="block";} }
      else if(el.tagName==="A"){ if(v){el.href=v;} else {el.style.display="none";} }
      else { el.textContent = v || ""; }
    });
  });
})();
