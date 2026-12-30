# Génère index.html, privacy.html, terms.html en EN / FR / ES.  Lancer : python3 build.py
def T(en, fr, es):  # texte inline dans les 3 langues
    return f'<span lang="en">{en}</span><span lang="fr">{fr}</span><span lang="es">{es}</span>'
def B(tag, en, fr, es, cls=""):  # élément bloc dans les 3 langues
    c = f' class="{cls}"' if cls else ""
    return "".join(f'<{tag} lang="{l}"{c}>{x}</{tag}>' for l, x in (("en", en), ("fr", fr), ("es", es)))

CFG = lambda k, extra="": f'<a data-cfg="{k}"{extra}></a>'
def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#0A1128">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="banner.png"><meta property="og:type" content="website">
<link rel="icon" href="favicon.png"><link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.setAttribute("data-theme",t);document.documentElement.className="js"}}catch(e){{}}</script>
<link rel="stylesheet" href="style.css"><script src="config.js"></script><script src="commands-data.js"></script><script src="site.js"></script></head><body>
<div class="announce"><b>{T("LAUNCH","LANCEMENT","LANZAMIENTO")}</b>{T("Every feature is free. Add Guardix in one click.","Toutes les fonctions sont gratuites. Ajoute Guardix en un clic.","Todas las funciones son gratis. Añade Guardix con un clic.")}&nbsp;<a data-cfg="invite">{T("Add it now","Ajouter maintenant","Añadir ahora")} →</a></div>
<nav class="top"><div class="wrap">
<button id="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
<a class="brand" href="index.html"><img src="logo.png" alt=""><span data-cfg="name">Guardix</span></a>
<div class="links">
<div class="dd"><button class="ddb" type="button">{T("Features","Fonctions","Funciones")}</button><div class="menu">
<a href="index.html#demo">{T("Live demo","Démo interactive","Demo interactiva")}</a><a href="index.html#features">{T("All features","Toutes les fonctions","Todas las funciones")}</a>
<a href="index.html#war">{T("Live war board","Board de guerre en direct","Panel de guerra en vivo")}</a><a href="index.html#lineup">{T("Versus announcements","Annonces de versus","Anuncios de versus")}</a><a href="index.html#ranking">{T("Roster and ranking","Roster et classement","Plantilla y ranking")}</a></div></div>
<a href="commands.html">{T("Commands","Commandes","Comandos")}</a>
<a href="status.html">{T("Status","Statut","Estado")}</a>
<div class="dd"><button class="ddb" type="button">{T("Resources","Ressources","Recursos")}</button><div class="menu">
<a href="index.html#video">{T("Video guide","Guide vidéo","Guía en vídeo")}</a><a href="index.html#how">{T("How it works","Fonctionnement","Cómo funciona")}</a><a href="index.html#faq">FAQ</a>
<a data-cfg="support">{T("Support server","Serveur de support","Servidor de soporte")}</a><a href="privacy.html">{T("Privacy policy","Confidentialité","Privacidad")}</a></div></div></div>
<div class="right"><div class="dd lang"><button class="ddb" type="button" aria-label="Language"><img class="flag cur-flag" src="flag-en.svg" alt=""><span class="cur-lang">EN</span></button><div class="menu r">
<button data-l="en" type="button"><img class="flag" src="flag-en.svg" alt="">English</button><button data-l="fr" type="button"><img class="flag" src="flag-fr.svg" alt="">Français</button><button data-l="es" type="button"><img class="flag" src="flag-es.svg" alt="">Español</button></div></div>
<button class="theme" type="button" aria-label="Light / dark"><svg class="i-moon" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/></svg><svg class="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
<a class="btn alt sm dash" data-api-path="/dashboard">{T("Dashboard","Dashboard","Panel")}</a>
<a class="btn main sm add" data-cfg="invite">{T("Add to Discord","Ajouter à Discord","Añadir a Discord")}</a></div></div></nav>
<div id="drawer" aria-hidden="true"><a data-api-path="/dashboard">{T("Dashboard","Dashboard","Panel")}</a><a href="index.html#features">{T("Features","Fonctions","Funciones")}</a><a href="commands.html">{T("Commands","Commandes","Comandos")}</a><a href="status.html">{T("Status","Statut","Estado")}</a><a href="index.html#faq">FAQ</a>
<a class="btn main" data-cfg="invite">{T("Add to Discord","Ajouter à Discord","Añadir a Discord")}</a>
<div class="dl"><button data-l="en" type="button"><img class="flag" src="flag-en.svg" alt="">EN</button><button data-l="fr" type="button"><img class="flag" src="flag-fr.svg" alt="">FR</button><button data-l="es" type="button"><img class="flag" src="flag-es.svg" alt="">ES</button>
<button class="theme" type="button"><svg class="i-moon" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/></svg><svg class="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>{T("Theme","Thème","Tema")}</button></div></div>
"""
FOOT = f"""<footer><div class="wrap"><div class="fcols">
<div class="fb"><a class="brand" href="index.html"><img src="logo.png" alt=""><span data-cfg="name">Guardix</span></a>
{B("p","The Discord bot that runs your clan: wars, lineups, roster and ranking.","Le bot Discord qui gère ton clan : wars, compositions, roster et classement.","El bot de Discord que gestiona tu clan: guerras, alineaciones, plantilla y ranking.")}</div>
<div><h5>{T("Product","Produit","Producto")}</h5><a href="index.html#features">{T("Features","Fonctions","Funciones")}</a><a href="index.html#dashboard">{T("Dashboard","Dashboard","Panel")}</a><a href="commands.html">{T("Commands","Commandes","Comandos")}</a><a data-cfg="invite">{T("Add to Discord","Ajouter à Discord","Añadir a Discord")}</a></div>
<div><h5>{T("Resources","Ressources","Recursos")}</h5><a href="status.html">{T("Status","Statut","Estado")}</a><a href="index.html#video">{T("Video guide","Guide vidéo","Guía en vídeo")}</a><a href="index.html#faq">FAQ</a><a data-cfg="support">{T("Support server","Serveur de support","Servidor de soporte")}</a><a data-cfg="topgg">Top.gg</a></div>
<div><h5>{T("Legal","Légal","Legal")}</h5><a href="privacy.html">{T("Privacy policy","Confidentialité","Privacidad")}</a><a href="terms.html">{T("Terms of service","Conditions d'utilisation","Términos del servicio")}</a><a data-cfg="email" id="mail"></a></div></div>
<div class="fbot"><small>{T("Independent community bot, made by AmZz. Not affiliated with, endorsed by or sponsored by Discord Inc. or any game publisher. Game and company names belong to their owners.",
"Bot communautaire indépendant, créé par AmZz. Non affilié à Discord Inc. ni à un éditeur de jeu, et non approuvé ni parrainé par eux. Les noms de jeux et d'entreprises appartiennent à leurs propriétaires.",
"Bot comunitario independiente, creado por AmZz. No está afiliado, respaldado ni patrocinado por Discord Inc. ni por ningún editor de juegos. Los nombres de juegos y empresas pertenecen a sus propietarios.")}</small>
<div>© 2026 <span data-cfg="name">Guardix</span></div></div></div></footer></body></html>"""
BASE = "https://guardixbot.github.io/"
LD = """<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"WebSite","name":"Guardix","alternateName":["Guardix Bot","GuardixBot"],"url":"https://guardixbot.github.io/"},{"@type":"SoftwareApplication","name":"Guardix","alternateName":"Guardix Bot","applicationCategory":"GameApplication","operatingSystem":"Discord","description":"Discord bot for gaming clans: live war board, lineup polls, roster and ranking.","url":"https://guardixbot.github.io/","image":"https://guardixbot.github.io/logo.png","offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"}}]}</script>"""
def page(name, title, desc, body):
    h = head(title, desc)
    canon = BASE + ("" if name == "index.html" else name)
    extra = f'<link rel="canonical" href="{canon}"><meta property="og:url" content="{canon}"><meta name="twitter:card" content="summary_large_image">' + (LD if name == "index.html" else "")
    h = h.replace("</head>", extra + "</head>", 1)
    open(name, "w", encoding="utf-8").write(h + body + FOOT)

# ======================================================= ACCUEIL
CHECK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
def ico(path): return f'<svg viewBox="0 0 24 24">{path}</svg>'
ICONS = {
 "setup": ico('<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>'),
 "war": ico('<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>'),
 "poll": ico('<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4V3h6v1M9 13l2 2 4-4"/>'),
 "rank": ico('<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H5a2 2 0 0 0 2 4M16 6h3a2 2 0 0 1-2 4M12 13v4M8 21h8M10 17h4"/>'),
 "dash": ico('<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 9h18M8 21h8M12 18v3"/>'),
 "shield": ico('<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/>'),
}
CTA = f"""<a class="btn main big" data-cfg="invite">{T("Add to Discord","Ajouter à Discord","Añadir a Discord")}</a>"""
def card(ic, en, fr, es, de, df, ds):
    return f'<div class="card"><div class="ic">{ICONS[ic]}</div><h3>{T(en,fr,es)}</h3>{B("p",de,df,ds)}</div>'
cards = "".join([
 card("setup","One-click setup","Installation en un clic","Configuración en un clic","Roles and channels are created for you. Nothing is ever deleted.","Les rôles et salons sont créés pour toi. Rien n'est jamais supprimé.","Los roles y canales se crean por ti. Nunca se borra nada."),
 card("war","Live war board","Board de guerre en direct","Panel de guerra en vivo","Record wins, follow the opponent score and end the versus in one form.","Enregistre les victoires, suis le score adverse et termine le versus en un formulaire.","Registra victorias, sigue el marcador rival y termina el versus con un formulario."),
 card("poll","Versus announcements","Annonces de versus","Anuncios de versus","One command announces the match. Players vote, and the lineup is drawn for you 5 minutes before.","Une commande annonce le match. Les joueurs votent, et la compo est tirée pour toi 5 minutes avant.","Un comando anuncia el partido. Los jugadores votan y la alineación se sortea 5 minutos antes."),
 card("rank","Roster and ranking","Roster et classement","Plantilla y ranking","Always up to date: win history, MVP, best players and wins by map.","Toujours à jour : historique, MVP, meilleurs joueurs et victoires par map.","Siempre al día: historial, MVP, mejores jugadores y victorias por mapa."),
 card("dash","Web dashboard","Tableau de bord web","Panel web","Change channels, roles, emojis and the clan name from your browser.","Change les salons, rôles, emojis et le nom du clan depuis ton navigateur.","Cambia canales, roles, emojis y el nombre del clan desde tu navegador."),
 card("shield","Moderation and logs","Modération et logs","Moderación y registros","Anti-link, warnings and a clear log channel, all configurable per server.","Anti-lien, avertissements et salon de logs clair, configurables par serveur.","Anti-enlaces, avisos y un canal de registros claro, configurables por servidor."),
])
def person(initial, color, name, when, text):
    return f'<div class="msg"><div class="av" style="background:{color}">{initial}</div><div><div class="who">{name}<small>{when}</small></div>{text}</div></div>'
BOT = '<img src="logo.png" alt="">'
hero_win = f"""<div class="win"><div class="side"><div class="sname"><img src="logo.png" alt="">Les Aigles</div>
<div class="ch on"># {T("announcements","annonces","anuncios")}</div><div class="ch"># versus</div><div class="ch"># roster</div><div class="ch"># general</div></div>
<div class="main"><div class="top"><span>#</span>{T("announcements","annonces","anuncios")}</div>
<div class="msg">{BOT}<div style="flex:1;min-width:0"><div class="who">Guardix<i>BOT</i></div><span class="mention">@everyone</span>
<div class="embed"><h4>Les Aigles vs Team Orion</h4><div class="row"><div><small>Format</small>6v6</div><div><small>{T("Date","Date","Fecha")}</small>26/12/2026 · 18:00</div></div>
<div class="row"><div><small>✅ {T("In","Présents","Presentes")} (5)</small>AmZz<br>Quent<br>Samos<br>HydrX<br>Nxwiz</div><div><small>❓ {T("Maybe","Peut-être","Quizá")} (1)</small>SkyZz<br><br><small>❌ {T("Out","Absents","Ausentes")} (1)</small>Mano</div></div>
<div class="btns"><b class="g">✅</b><b>❓</b><b class="r">❌</b><b>🎲 {T("Random lineup","Compo aléatoire","Alineación aleatoria")}</b></div></div></div></div>
{person("A","#2A6DF4","AmZz",T("Today at 17:42","Aujourd'hui à 17:42","Hoy a las 17:42"),"<div>"+T("Ready, let's go","Prêt, on y va","Listo, vamos")+" 🔥</div>")}</div></div>"""
war = """<div class="mock"><div class="msg"><img src="logo.png" alt=""><div style="flex:1"><div class="who">Guardix<i>BOT</i></div>
<div class="embed"><h4>Clan War #007</h4><div class="row"><div><small>Live score</small><span class="big">12 – 9</span></div><div><small>Opponent</small><b>Team Orion</b></div></div>
<ul><li>Map 1 · won</li><li>Map 2 · won</li><li>Map 3 · lost</li></ul>
<div class="btns"><b class="g">Add a win</b><b class="p">Them +1</b><b>Them −1</b><b class="r">End the VS</b></div></div></div></div></div>"""
poll = """<div class="mock"><div class="msg"><img src="logo.png" alt=""><div style="flex:1"><div class="who">Guardix<i>BOT</i></div>
<div class="embed"><h4>🎲 Lineup vs Team Orion</h4><div class="row"><div><small>6v6</small>AmZz<br>Quent<br>Samos<br>Mano<br>HydrX<br>Nxwiz</div><div><small>Subs</small>SkyZz<br><br><small>Missing</small>-</div></div>
<div class="btns"><b>✅</b><b>❓</b><b>❌</b><b>🎲</b><b>🔒</b></div></div></div></div></div>"""
rank = """<div class="mock"><div class="msg"><img src="logo.png" alt=""><div style="flex:1"><div class="who">Guardix<i>BOT</i></div>
<div class="embed"><h4>🏆 Ranking</h4><ul><li>🥇 <b>AmZz</b> · 48 pts</li><li>🥈 <b>Quent</b> · 41 pts</li><li>🥉 <b>Samos</b> · 37 pts</li><li>4. Mano · 30 pts</li><li>5. HydrX · 22 pts</li></ul></div></div></div></div>"""
def li(en, fr, es): return B("li", en, fr, es)
def splitblock(sid, h, p, items, mock, rev=False):
    txt = f'<div class="txt"><h3>{h}</h3>{p}<ul>{items}</ul></div>'
    return f'<div class="split{" rev" if rev else ""}" id="{sid}">{txt}<div>{mock}</div></div>'

cmds = [("/panel", "Open the control panel", "Ouvrir le panneau de contrôle", "Abrir el panel de control"),
 ("/win", "Record a clan war win", "Enregistrer une victoire de clan war", "Registrar una victoria de clan war"),
 ("/stats history", "Last 10 versus", "10 derniers versus", "Últimos 10 versus"),
 ("/vsa", "Announce a versus: players vote, lineup picked 5 min before", "Annoncer un versus : les joueurs votent, compo tirée 5 min avant", "Anunciar un versus: los jugadores votan, alineación sorteada 5 min antes"),
 ("/gamename panel", "Let members set their game name", "Laisser les membres définir leur pseudo de jeu", "Dejar que los miembros pongan su nombre de juego"),
 ("/data erase", "Erase all server data", "Effacer toutes les données du serveur", "Borrar todos los datos del servidor"),
 ("/help", "See every command", "Voir toutes les commandes", "Ver todos los comandos")]
cmdh = "".join(f'<div class="cmd"><code>{c}</code><span>{T(a,b,d)}</span></div>' for c, a, b, d in cmds)
faq = [
 ("Is Guardix free?", "Guardix est-il gratuit ?", "¿Guardix es gratis?", "Yes, it is free to use today.", "Oui, il est gratuit aujourd'hui.", "Sí, hoy es gratis."),
 ("Which games does it work with?", "Avec quels jeux ça fonctionne ?", "¿Con qué juegos funciona?", "Any game where clans play wars or versus: the bot works on Discord and does not connect to a game account. Results are entered by your staff.", "Tous les jeux où des clans font des wars ou des versus : le bot fonctionne sur Discord et ne se connecte à aucun compte de jeu. Les résultats sont saisis par ton staff.", "Cualquier juego donde los clanes jueguen guerras o versus: el bot funciona en Discord y no se conecta a ninguna cuenta de juego. Tu staff introduce los resultados."),
 ("Does it delete anything on my server?", "Est-ce que ça supprime quelque chose sur mon serveur ?", "¿Borra algo en mi servidor?", "No. Auto setup only creates the roles and channels it needs.", "Non. L'installation automatique crée seulement les rôles et salons nécessaires.", "No. La configuración automática solo crea los roles y canales necesarios."),
 ("What data do you store, and can I delete it?", "Quelles données stockez-vous, puis-je les supprimer ?", "¿Qué datos guardan y puedo borrarlos?", "Server settings, roster, results, attendance and polls. Admins can erase everything with <code>/data erase</code>, and anyone can remove their attendance with <code>/data forget_me</code>. Data is deleted automatically 30 days after the bot leaves. See the privacy policy.", "Réglages du serveur, roster, résultats, présences et sondages. Les admins peuvent tout effacer avec <code>/data erase</code>, et chacun peut supprimer ses présences avec <code>/data forget_me</code>. Les données sont supprimées automatiquement 30 jours après le départ du bot. Voir la politique de confidentialité.", "Ajustes del servidor, plantilla, resultados, asistencia y encuestas. Los administradores pueden borrar todo con <code>/data erase</code> y cualquiera puede quitar su asistencia con <code>/data forget_me</code>. Los datos se borran automáticamente 30 días después de que el bot se vaya. Consulta la política de privacidad."),
 ("Which languages are supported?", "Quelles langues sont disponibles ?", "¿Qué idiomas hay?", "English, Français and Español. Each member sees the bot in the language of their Discord app.", "English, Français et Español. Chaque membre voit le bot dans la langue de son application Discord.", "English, Français y Español. Cada miembro ve el bot en el idioma de su aplicación de Discord."),
 ("How do I get help?", "Comment obtenir de l'aide ?", "¿Cómo obtengo ayuda?", "Join the support server, or write to the email at the bottom of this page.", "Rejoins le serveur de support, ou écris à l'email en bas de cette page.", "Únete al servidor de soporte o escribe al correo que aparece al final de esta página."),
]
faqh = "".join(f'<details><summary>{T(a,b,c)}</summary>{B("p",d,e,f)}</details>' for a,b,c,d,e,f in faq)
FLAG = lambda c: f'<img class="flag" src="flag-{c}.svg" alt="">'
PLAYERS = ["AmZz", "Quent", "Samos", "Mano", "HydrX", "Nxwiz", "SkyZz"]
TICKER_ITEMS = [("Live war board","Board de guerre","Panel de guerra"),("Lineup polls","Sondages de compo","Encuestas de alineación"),("Roster","Roster","Plantilla"),("Top scorers","Top scorers","Top scorers"),
  ("Welcome messages","Messages de bienvenue","Mensajes de bienvenida"),("Nickname formats","Formats de pseudo","Formatos de apodo"),("Moderation","Modération","Moderación"),("Web dashboard","Dashboard web","Panel web"),("EN · FR · ES","EN · FR · ES","EN · FR · ES")]
_t = "".join(f'<span>{T(*i)}</span>' for i in TICKER_ITEMS)
TICKER = f'<div class="ticker" aria-hidden="true"><div class="track">{_t}{_t}{_t}{_t}</div></div>'

def tabbtn(k, en, fr, es, on=False): return f'<button type="button" class="dtab{" on" if on else ""}" data-demo="{k}">{T(en,fr,es)}</button>'
DEMO = f"""<section class="deep stars" id="demo"><div class="wrap"><div class="sec-h rv"><h2>{T("Try it right here","Essaie-le ici","Pruébalo aquí")}</h2>
{B("p","Click the buttons below: this is what your members and staff see in Discord.","Clique sur les boutons : voilà ce que voient tes membres et ton staff dans Discord.","Pulsa los botones: esto es lo que ven tus miembros y tu staff en Discord.")}</div>
<div class="dtabs rv">{tabbtn("war","Live war","War en direct","Guerra en vivo",True)}{tabbtn("lineup","Lineup","Composition","Alineación")}{tabbtn("roster","Roster","Roster","Plantilla")}{tabbtn("welcome","Welcome","Bienvenue","Bienvenida")}</div>
<div class="demo rv">
<div class="dpane on" data-pane="war"><div class="mock"><div class="msg"><img src="logo.png" alt=""><div style="flex:1"><div class="who">Guardix<i>BOT</i></div>
<div class="embed"><h4>Clan War #007</h4><div class="row"><div><small>{T("Live score","Score en direct","Marcador en vivo")}</small><span class="big"><span id="sc-us">12</span> – <span id="sc-them">9</span></span></div><div><small>{T("Opponent","Adversaire","Rival")}</small><b>Team Orion</b></div></div>
<ul id="maps"><li>Map 1 · {T("won","gagnée","ganada")}</li><li>Map 2 · {T("won","gagnée","ganada")}</li><li>Map 3 · {T("lost","perdue","perdida")}</li></ul><div class="verdict" id="verdict"></div>
<div class="btns"><b class="g" data-act="us">{T("Add a win","Ajouter une victoire","Añadir victoria")}</b><b class="p" data-act="them+">Them +1</b><b data-act="them-">Them −1</b><b class="r" data-act="end">{T("End the VS","Terminer le VS","Terminar el VS")}</b></div></div></div></div></div>
<p class="hint">{T("Staff update the score with one click. The message edits itself.","Le staff met à jour le score en un clic. Le message se modifie tout seul.","El staff actualiza el marcador con un clic. El mensaje se edita solo.")}</p></div>
<div class="dpane" data-pane="lineup"><div class="mock"><div class="msg"><img src="logo.png" alt=""><div style="flex:1"><div class="who">Guardix<i>BOT</i></div>
<div class="embed"><h4>Les Aigles vs Team Orion · 6v6</h4><div class="row"><div><small>✅ {T("In","Présents","Presentes")} (<span id="c-in">0</span>)</small><div id="l-in"></div></div><div><small>❓ {T("Maybe","Peut-être","Quizá")} (<span id="c-maybe">0</span>)</small><div id="l-maybe"></div><small style="margin-top:8px">❌ {T("Out","Absents","Ausentes")} (<span id="c-out">0</span>)</small><div id="l-out"></div></div></div>
<div class="btns"><b class="g" data-vote="in">✅</b><b data-vote="maybe">❓</b><b class="r" data-vote="out">❌</b><b data-vote="shuffle">🎲 {T("Random lineup","Compo aléatoire","Alineación aleatoria")}</b></div></div></div></div></div>
<p class="hint">{T("You are AmZz: vote, then draw a random lineup.","Tu es AmZz : vote, puis tire une compo aléatoire.","Eres AmZz: vota y sortea una alineación aleatoria.")}</p></div>
<div class="dpane" data-pane="roster"><div class="two"><div class="mock"><div class="msg"><img src="logo.png" alt=""><div style="flex:1"><div class="who">Guardix<i>BOT</i></div>
<div class="embed"><h4><img class="ei" src="logo.png" alt=""> Official Roster · Les Aigles</h4><div class="sect">—— 👑 Superior ——</div><div>FR • AmZz 么</div><div>FR • Quent 么</div><div class="sect">—— 🎮 Member ——</div><div>FR • Samos 么</div><div>FR • Mano 么</div><div>FR • HydrX 么</div></div></div></div></div>
<div class="mock"><div class="msg"><img src="logo.png" alt=""><div style="flex:1"><div class="who">Guardix<i>BOT</i></div>
<div class="embed gold"><h4><img class="ei" src="logo.png" alt=""> Top Scorers</h4><ul><li>🥇 <b>AmZz</b> · 48 pts</li><li>🥈 <b>Quent</b> · 41 pts</li><li>🥉 <b>Samos</b> · 37 pts</li><li>4. Mano · 30 pts</li></ul></div></div></div></div></div>
<p class="hint">{T("Posted and refreshed by the bot. Logo, flag, colors and sections are yours to set.","Publiés et mis à jour par le bot. Logo, drapeau, couleurs et sections se règlent chez toi.","Publicados y actualizados por el bot. Logo, bandera, colores y secciones los configuras tú.")}</p></div>
<div class="dpane" data-pane="welcome"><div class="mock"><div class="msg"><img src="logo.png" alt=""><div style="flex:1"><div class="who">Guardix<i>BOT</i></div>
<div class="embed"><h4>Welcome to Les Aigles</h4><div>Hey <span class="mention">@Quent</span>, welcome to <b>Les Aigles</b>!</div><div class="q">{T("You are member #<b>124</b>","Tu es le membre n°<b>124</b>","Eres el miembro n.º <b>124</b>")}</div><div class="q">{T("Account created on","Compte créé le","Cuenta creada el")} 23 {T("Nov","nov.","nov.")} 2025</div>
<div class="banner"><img src="logo.png" alt=""><b>LES AIGLES</b></div></div></div></div></div>
<p class="hint">{T("Staff also get a private account check (age, no avatar, duplicate name) in the logs channel.","Le staff reçoit aussi un contrôle de compte privé (âge, sans avatar, nom en double) dans le salon de logs.","El staff también recibe una comprobación privada de la cuenta (edad, sin avatar, nombre repetido) en el canal de registros.")}</p></div>
</div></div></section>"""

def shot(k, en, fr, es, on=False):
    return f'<button type="button" class="stab{" on" if on else ""}" data-shot="{k}">{T(en,fr,es)}</button>'
DASH = f"""<section id="dashboard"><div class="wrap"><div class="sec-h rv"><h2>{T("Set everything up in your browser","Configure tout depuis ton navigateur","Configura todo desde tu navegador")}</h2>
{B("p","Sign in with Discord, pick your server and change anything: channels, roles, messages, nicknames. No command to remember.","Connecte-toi avec Discord, choisis ton serveur et change tout : salons, rôles, messages, pseudos. Aucune commande à retenir.","Entra con Discord, elige tu servidor y cambia lo que quieras: canales, roles, mensajes, apodos. Sin comandos que recordar.")}</div>
<div class="dsplit"><div class="rv"><div class="stabs">{shot("welcome","Welcome","Bienvenue","Bienvenida",True)}{shot("roster","Roster","Roster","Plantilla")}{shot("nicks","Nicknames","Pseudos","Apodos")}{shot("channels","Channels","Salons","Canales")}{shot("ranking","Top scorers","Top scorers","Top scorers")}</div>
<ul class="ticks"><li>{T("Live preview of every message, with your logo and emojis","Aperçu en direct de chaque message, avec ton logo et tes emojis","Vista previa en directo de cada mensaje, con tu logo y tus emojis")}</li>
<li>{T("Nickname formats filled in from your clan tag","Formats de pseudo remplis à partir du diminutif de ton clan","Formatos de apodo rellenados con la sigla de tu clan")}</li>
<li>{T("Only the servers you manage, nothing else","Seulement les serveurs que tu gères, rien d'autre","Solo los servidores que administras, nada más")}</li></ul>
<div class="cta"><a class="btn main" data-api-path="/dashboard">{T("Manage your servers","Gérer mes serveurs","Gestionar mis servidores")}</a></div></div>
<div class="frame rv"><div class="fbar"><i></i><i></i><i></i><span>guardix.duckdns.org/dashboard</span></div>
{"".join(f'<img class="shot{" on" if k=="welcome" else ""}" data-shot="{k}" src="dash-{k}.jpg" alt="" loading="lazy">' for k in ("welcome","roster","nicks","channels","ranking"))}</div></div></div></section>"""

STATS = f"""<section class="stats stars" id="stats"><div class="wrap"><div class="sec-h rv"><h2>{T("Built for gaming clans","Pensé pour les clans de jeu","Pensado para clanes de juego")}</h2></div>
<div class="nums rv"><div><b id="s-servers">–</b><span>{T("servers","serveurs","servidores")}</span></div><div id="s-people-box"><b id="s-people">–</b><span>{T("players","joueurs","jugadores")}</span></div><div><b id="s-cmds">–</b><span>{T("commands","commandes","comandos")}</span></div><div><b>3</b><span>{T("languages","langues","idiomas")}</span></div></div>
<div class="marq" id="marq" style="display:none"><div class="mtitle">{T("Trusted by clans on","Utilisé par des clans sur","Usado por clanes en")}</div><div class="track" id="marq-track"></div></div></div></section>"""

home = f"""
<header class="hero stars"><div class="wrap"><div>
<h1>{T("Run your clan wars <em>without the chaos.</em>","Gère tes clan wars <em>sans le chaos.</em>","Dirige tus clan wars <em>sin el caos.</em>")}</h1>
{B("p","Guardix sets up your server in one click, tracks wars live, picks your lineup and keeps your roster and ranking up to date.","Guardix configure ton serveur en un clic, suit les wars en direct, tire ta composition et garde ton roster et ton classement à jour.","Guardix configura tu servidor con un clic, sigue las guerras en vivo, sortea tu alineación y mantiene al día tu plantilla y tu ranking.","lead")}
<div class="cta">{CTA}<a class="btn alt big" data-api-path="/dashboard">{T("Manage your servers","Gérer mes serveurs","Gestionar mis servidores")}</a><span class="free">{CHECK}{T("Free to use","Gratuit","Gratis")}</span></div>
<div class="live" id="live" style="display:none"><span class="dot"></span>{T("Used by","Utilisé par","Usado por")}&nbsp;<b id="n-servers"></b>&nbsp;{T("servers","serveurs","servidores")}<span id="m-wrap">&nbsp;·&nbsp;<b id="n-members"></b>&nbsp;{T("players","joueurs","jugadores")}</span></div></div>
<div>{hero_win}</div></div></header>
{TICKER}
{DEMO}

<section class="deep stars" id="video"><div class="wrap"><div class="sec-h"><h2>{T("See it in 46 seconds","Vois-le en 46 secondes","Míralo en 46 segundos")}</h2>
{B("p","From adding the bot to your first clan war result.","De l'ajout du bot au premier résultat de clan war.","Desde añadir el bot hasta tu primer resultado de clan war.")}</div>
<div class="vidbox">{"".join(f'<video lang="{l}" class="vid" controls preload="none" playsinline poster="guide-{l}.jpg"><source src="guide-{l}.mp4" type="video/mp4"></video>' for l in ("en","fr","es"))}</div></div></section>

<section class="light" id="features"><div class="wrap"><div class="sec-h"><h2>{T("Everything your clan needs","Tout ce dont ton clan a besoin","Todo lo que tu clan necesita")}</h2>
{B("p","Simple for members, powerful for staff.","Simple pour les membres, puissant pour le staff.","Simple para los miembros, potente para el staff.")}</div><div class="grid">{cards}</div></div></section>

{DASH}

<section><div class="wrap">
{splitblock("war", T("Follow every war live","Suis chaque war en direct","Sigue cada guerra en vivo"),
 B("p","One message to run the whole versus. Staff add wins and track the opponent score with a single click, then close the war with one form.","Un seul message pour gérer tout le versus. Le staff ajoute les victoires et suit le score adverse en un clic, puis clôture la war avec un formulaire.","Un solo mensaje para gestionar todo el versus. El staff añade victorias y sigue el marcador rival con un clic, y cierra la guerra con un formulario."),
 li("Live score with <code>Them +1</code> / <code>Them −1</code>","Score en direct avec <code>Them +1</code> / <code>Them −1</code>","Marcador en vivo con <code>Them +1</code> / <code>Them −1</code>")+li("Numbered wars and full history","Wars numérotées et historique complet","Guerras numeradas e historial completo")+li("MVP, wins by map, best players","MVP, victoires par map, meilleurs joueurs","MVP, victorias por mapa, mejores jugadores"), war)}
{splitblock("lineup", T("Know who plays, before it starts","Sache qui joue, avant le début","Sabe quién juega, antes de empezar"),
 B("p","Announce a versus with <code>/vsa DE 6v6 16h</code>: players vote, and 5 minutes before the match the bot draws the lineup.","Annonce un versus avec <code>/vsa DE 6v6 16h</code> : les joueurs votent, et 5 minutes avant le match le bot tire la composition.","Anuncia un versus con <code>/vsa DE 6v6 16h</code>: los jugadores votan y 5 minutos antes del partido el bot sortea la alineación."),
 li("✅ In, ❓ Maybe, ❌ Out, change your answer anytime","✅ Présent, ❓ Peut-être, ❌ Absent, modifiable à tout moment","✅ Presente, ❓ Quizá, ❌ Ausente, cambiable en cualquier momento")+li("Random or manual lineup, your choice","Compo aléatoire ou manuelle, au choix du staff","Alineación aleatoria o manual, a elección del staff")+li("Players who sat out last time are picked first","Ceux qui n'ont pas joué la dernière fois passent en priorité","Quienes no jugaron la última vez tienen prioridad"), poll, True)}
{splitblock("ranking", T("A ranking everyone can trust","Un classement fiable pour tous","Un ranking en el que todos confían"),
 B("p","Points, roster and results update themselves after each war, so there is nothing to recalculate by hand.","Les points, le roster et les résultats se mettent à jour après chaque war, sans rien recalculer à la main.","Los puntos, la plantilla y los resultados se actualizan tras cada guerra, sin recalcular nada a mano."),
 li("Automatic ranking and roster messages","Messages de classement et de roster automatiques","Mensajes de ranking y plantilla automáticos")+li("Nicknames in your clan format","Pseudos au format de ton clan","Apodos con el formato de tu clan")+li("Custom colors and images","Couleurs et images personnalisables","Colores e imágenes personalizables"), rank)}
</div></section>

<section class="light" id="how"><div class="wrap"><div class="sec-h"><h2>{T("Ready in 3 steps","Prêt en 3 étapes","Listo en 3 pasos")}</h2></div>
<div class="steps"><div class="step"><h3>{T("Add the bot","Ajoute le bot","Añade el bot")}</h3>{B("p","Invite Guardix to your server with one click.","Invite Guardix sur ton serveur en un clic.","Invita a Guardix a tu servidor con un clic.")}</div>
<div class="step"><h3>{T("Run auto setup","Lance l'installation","Ejecuta la configuración")}</h3>{B("p","Press <b>Start setup</b> or type <code>/panel</code>, then <b>Auto setup</b>.","Appuie sur <b>Démarrer</b> ou tape <code>/panel</code>, puis <b>Auto setup</b>.","Pulsa <b>Empezar</b> o escribe <code>/panel</code>, y luego <b>Auto setup</b>.")}</div>
<div class="step"><h3>{T("Play","Joue","Juega")}</h3>{B("p","After each war type <code>/win</code>. Results, ranking and roster update themselves.","Après chaque war, tape <code>/win</code>. Résultats, classement et roster se mettent à jour tout seuls.","Tras cada guerra escribe <code>/win</code>. Resultados, ranking y plantilla se actualizan solos.")}</div></div></div></section>

<section class="deep stars" id="commands"><div class="wrap"><div class="sec-h"><h2>{T("Commands you will actually use","Les commandes que tu utiliseras vraiment","Los comandos que de verdad usarás")}</h2>
{B("p","Slash commands, with the classic ! prefix also available.","Commandes slash, avec le préfixe ! classique aussi disponible.","Comandos slash, con el prefijo ! clásico también disponible.")}</div><div class="cmds">{cmdh}</div><div class="cta" style="justify-content:center;margin-top:30px"><a class="btn alt" href="commands.html">{T("See all commands","Voir toutes les commandes","Ver todos los comandos")}</a></div></div></section>

{STATS}

<section class="light" id="faq"><div class="wrap"><div class="sec-h"><h2>FAQ</h2></div><div class="faq">{faqh}</div></div></section>

<section class="final stars"><div class="wrap"><h2>{T("Ready to organize your clan?","Prêt à organiser ton clan ?","¿Listo para organizar tu clan?")}</h2>
{B("p","Add Guardix in one click and be set up in under a minute.","Ajoute Guardix en un clic, et c'est configuré en moins d'une minute.","Añade Guardix con un clic y quedará configurado en menos de un minuto.")}
<div class="cta"><a class="btn main big" data-cfg="invite">{T("Add to Discord","Ajouter à Discord","Añadir a Discord")}</a><a class="btn alt big" data-cfg="support" style="box-shadow:none">{T("Support server","Serveur de support","Servidor de soporte")}</a></div></div></section>
"""
page("index.html", "Guardix Bot · Discord bot for clan wars, lineups and ranking", "Guardix is a free Discord bot for gaming clans: one-click setup, live war board, lineup polls, roster and ranking in English, French and Spanish.", home)

# ======================================================= COMMANDES
cp = f"""<div class="wrap"><main class="doc" style="max-width:900px"><h1>{T("Commands","Commandes","Comandos")}</h1>
{B("p","Type <code>/</code> in Discord to use them. Search or pick a category.","Tape <code>/</code> dans Discord pour les utiliser. Cherche ou choisis une catégorie.","Escribe <code>/</code> en Discord para usarlos. Busca o elige una categoría.")}
<input id="q" class="search" type="search" autocomplete="off" data-ph-en="Search a command…" data-ph-fr="Chercher une commande…" data-ph-es="Buscar un comando…">
<div id="chips" class="chips"></div><div id="list" class="clist"></div><p id="none" style="display:none" class="muted">{T("No command found.","Aucune commande trouvée.","Ningún comando encontrado.")}</p></main></div>
<script>
(function(){{
  var D=window.CMDS||[], cat="", L=function(){{return document.documentElement.lang||"en"}};
  var q=document.getElementById("q"), chips=document.getElementById("chips"), list=document.getElementById("list"), none=document.getElementById("none");
  function kn(o){{var l=L();return l==="fr"?o.kfr:l==="es"?o.kes:o.k}}
  function dn(o){{var l=L();return o[l]||o.en}}
  function render(){{
    var l=L(); q.placeholder=q.getAttribute("data-ph-"+l)||"";
    var cats=[]; D.forEach(function(o){{ if(cats.indexOf(o.k)<0) cats.push(o.k); }});
    var allT={{en:"All",fr:"Toutes",es:"Todas"}}[l];
    chips.innerHTML=""; var mk=function(v,t){{var b=document.createElement("button");b.type="button";b.textContent=t;b.className="chip"+(cat===v?" on":"");b.onclick=function(){{cat=v;render();}};chips.appendChild(b);}};
    mk("",allT); cats.forEach(function(c){{var o=D.filter(function(x){{return x.k===c}})[0]; mk(c,kn(o));}});
    var s=q.value.trim().toLowerCase(); list.innerHTML=""; var n=0;
    D.forEach(function(o){{
      if(cat&&o.k!==cat) return;
      if(s && (o.c+" "+dn(o)+" "+kn(o)).toLowerCase().indexOf(s)<0) return;
      n++; var r=document.createElement("div"); r.className="crow";
      r.innerHTML="<code></code><span></span><em></em>"; r.children[0].textContent=o.c; r.children[1].textContent=dn(o); r.children[2].textContent=kn(o); list.appendChild(r);
    }});
    none.style.display=n?"none":"block";
  }}
  q.oninput=render; new MutationObserver(render).observe(document.documentElement,{{attributes:true,attributeFilter:["lang"]}});
  document.addEventListener("DOMContentLoaded",render); render();
}})();
</script>"""
page("commands.html", "Guardix Bot commands · full list", "Every Guardix command, with search and categories.", cp)

# ======================================================= LÉGAL
def sec(h, *paras): return f'<h2>{T(*h)}</h2>' + "".join(paras)
def P(en, fr, es): return B("p", en, fr, es)
def UL(*items): return "<ul>" + "".join(B("li", *i) for i in items) + "</ul>"
NAME = '<span data-cfg="name"></span>'; PUB = '<span data-cfg="publisher"></span>'; MAIL = '<a data-cfg="email"></a>'
def legal(title_t, body): return f'<div class="wrap"><main class="doc"><div id="warn" class="warn">⚠️ Set your email in <code>config.js</code>.</div><h1>{T(*title_t)}</h1><p><small>{T("Last updated","Dernière mise à jour","Última actualización")}: <span data-cfg="updated"></span></small></p>{body}</main></div>'

priv = legal(("Privacy policy","Politique de confidentialité","Política de privacidad"),
 sec(("1. Who we are","1. Qui sommes-nous","1. Quiénes somos"),
  P(f"{NAME} is a Discord bot run by {PUB}, France. Contact: {MAIL}.", f"{NAME} est un bot Discord exploité par {PUB}, France. Contact : {MAIL}.", f"{NAME} es un bot de Discord gestionado por {PUB}, Francia. Contacto: {MAIL}."))
 + sec(("2. Data we store","2. Données conservées","2. Datos que guardamos"),
  UL(("<b>Server settings</b>: server, channel and role IDs, clan name, logo, nickname format, language, chosen options.","<b>Réglages du serveur</b> : identifiants du serveur, des salons et des rôles, nom et logo du clan, format des pseudos, langue, options choisies.","<b>Ajustes del servidor</b>: IDs del servidor, canales y roles, nombre y logo del clan, formato de apodos, idioma y opciones elegidas."),
     ("<b>Roster and ranking</b>: player names typed by the staff, roster roles, points.","<b>Roster et classement</b> : noms de joueurs saisis par le staff, rôles du roster, points.","<b>Plantilla y ranking</b>: nombres de jugadores escritos por el staff, roles de la plantilla, puntos."),
     ("<b>Clan wars</b>: who won which map, teamwork, opponent, score, MVP, date.","<b>Clan wars</b> : qui a gagné quelle map, teamwork, adversaire, score, MVP, date.","<b>Clan wars</b>: quién ganó cada mapa, trabajo en equipo, rival, marcador, MVP y fecha."),
     ("<b>Attendance</b>: Discord user ID, display name and the time the versus role was given or removed.","<b>Présence</b> : identifiant Discord, nom affiché et heure d'attribution ou de retrait du rôle versus.","<b>Asistencia</b>: ID de usuario de Discord, nombre visible y hora en que se dio o quitó el rol de versus."),
     ("<b>Lineup polls</b>: Discord user ID, display name and the answer (in / maybe / out).","<b>Sondages de composition</b> : identifiant Discord, nom affiché et réponse (présent / peut-être / absent).","<b>Encuestas de alineación</b>: ID de usuario, nombre visible y respuesta (presente / quizá / ausente)."),
     ("<b>Moderation</b>: warnings (user ID, moderator ID, reason, date), only if the server staff uses them.","<b>Modération</b> : avertissements (identifiant du membre et du modérateur, motif, date), seulement si le staff du serveur les utilise.","<b>Moderación</b>: avisos (ID del usuario y del moderador, motivo, fecha), solo si el staff del servidor los usa."),
     ("<b>Images</b> uploaded by the staff for welcome, roster or ranking messages.","<b>Images</b> envoyées par le staff pour les messages de bienvenue, roster ou classement.","<b>Imágenes</b> subidas por el staff para los mensajes de bienvenida, plantilla o ranking."),
     ("<b>Subscription status</b> of a server, if a premium plan exists.","<b>Statut d'abonnement</b> d'un serveur, si une offre premium existe.","<b>Estado de suscripción</b> de un servidor, si existe un plan premium."))
  + P("We do <b>not</b> store message content. The bot reads messages only to detect forbidden links (if anti-link is on) and to run commands typed with a prefix (if enabled). They are not saved.","Nous ne <b>conservons pas</b> le contenu des messages. Le bot lit les messages seulement pour détecter les liens interdits (si l'anti-lien est activé) et exécuter les commandes avec préfixe (si activé). Ils ne sont pas enregistrés.","<b>No</b> guardamos el contenido de los mensajes. El bot los lee solo para detectar enlaces prohibidos (si el anti-enlaces está activo) y ejecutar comandos con prefijo (si está activado). No se almacenan."))
 + sec(("3. What we use it for","3. À quoi ça sert","3. Para qué lo usamos"),
  P("Only to run the features your server asked for: results, roster, ranking, polls, moderation, logs. We do not sell data, show ads, profile people or share data with third parties.","Uniquement pour faire fonctionner les fonctions demandées par ton serveur : résultats, roster, classement, sondages, modération, logs. Nous ne vendons aucune donnée, ne montrons aucune publicité, ne faisons aucun profilage et ne partageons rien avec des tiers.","Solo para ofrecer las funciones que tu servidor ha pedido: resultados, plantilla, ranking, encuestas, moderación y registros. No vendemos datos, no mostramos anuncios, no elaboramos perfiles ni compartimos datos con terceros."),
  P("Legal basis (GDPR): legitimate interest in providing the service that server administrators request.","Base légale (RGPD) : intérêt légitime à fournir le service demandé par les administrateurs du serveur.","Base legal (RGPD): interés legítimo en prestar el servicio que solicitan los administradores del servidor."))
 + sec(("4. How long we keep it","4. Durée de conservation","4. Cuánto tiempo lo guardamos"),
  UL(("While the bot is in your server.","Tant que le bot est dans ton serveur.","Mientras el bot esté en tu servidor."),
     ("If the bot is removed, all data of the server is <b>deleted automatically after 30 days</b> (kept in case you add the bot back).","Si le bot est retiré, toutes les données du serveur sont <b>supprimées automatiquement après 30 jours</b> (conservées au cas où tu le rajoutes).","Si se elimina el bot, todos los datos del servidor se <b>borran automáticamente a los 30 días</b> (se conservan por si lo vuelves a añadir)."),
     ("Daily backups are kept 7 days then overwritten. Technical logs rotate automatically.","Les sauvegardes quotidiennes sont gardées 7 jours puis écrasées. Les journaux techniques tournent automatiquement.","Las copias de seguridad diarias se guardan 7 días y luego se sobrescriben. Los registros técnicos rotan automáticamente.")))
 + sec(("5. Your rights","5. Tes droits","5. Tus derechos"),
  UL(("<b>Server administrators</b>: <code>/data erase</code> deletes everything about the server right away (you can also remove the bot in the same step).","<b>Administrateurs d'un serveur</b> : <code>/data erase</code> supprime tout ce qui concerne le serveur immédiatement (tu peux aussi retirer le bot dans la même étape).","<b>Administradores de un servidor</b>: <code>/data erase</code> borra todo lo del servidor al instante (también puedes quitar el bot en el mismo paso)."),
     (f"<b>Anyone</b>: <code>/data forget_me</code> deletes your attendance records everywhere. For anything else (access, correction, deletion, objection) write to {MAIL}.",f"<b>Toute personne</b> : <code>/data forget_me</code> supprime tes présences partout. Pour le reste (accès, rectification, suppression, opposition), écris à {MAIL}.",f"<b>Cualquier persona</b>: <code>/data forget_me</code> borra tus registros de asistencia en todas partes. Para lo demás (acceso, rectificación, supresión, oposición) escribe a {MAIL}."),
     ("Warnings are created by a server's staff and belong to that server: ask its staff to remove them.","Les avertissements sont créés par le staff d'un serveur et dépendent de ce serveur : demande-lui de les retirer.","Los avisos los crea el staff de un servidor y pertenecen a ese servidor: pide a su staff que los quite."),
     ("You can complain to the CNIL (cnil.fr) if you think your rights are not respected.","Tu peux déposer une plainte auprès de la CNIL (cnil.fr) si tu estimes que tes droits ne sont pas respectés.","Puedes presentar una reclamación ante la CNIL (cnil.fr) si crees que no se respetan tus derechos.")))
 + sec(("6. Hosting and transfers","6. Hébergement et transferts","6. Alojamiento y transferencias"),
  P("Data is stored on a server in Frankfurt, Germany (Oracle Cloud). Discord Inc. (United States) processes messages and interactions sent through its platform under its own privacy policy. A copy of the database may be sent by private message to the bot operator for backup.","Les données sont stockées sur un serveur à Francfort, en Allemagne (Oracle Cloud). Discord Inc. (États-Unis) traite les messages et interactions envoyés via sa plateforme selon sa propre politique de confidentialité. Une copie de la base peut être envoyée en message privé à l'exploitant du bot pour sauvegarde.","Los datos se almacenan en un servidor en Fráncfort, Alemania (Oracle Cloud). Discord Inc. (Estados Unidos) trata los mensajes e interacciones enviados a través de su plataforma según su propia política de privacidad. Puede enviarse una copia de la base de datos por mensaje privado al operador del bot como copia de seguridad."))
 + sec(("6b. Web dashboard","6b. Tableau de bord web","6b. Panel web"),
  P("If you sign in to the web dashboard with Discord, we read only your Discord name, avatar and the list of servers where you have the Manage Server permission (scopes <code>identify</code> and <code>guilds</code>). The Discord access token is used once and revoked right away. This list is kept in the bot's memory for at most 12 hours and deleted when you sign out; it is never written to the database. A technical cookie (necessary to stay signed in) is set; there is no tracking or advertising cookie. Changes you make are saved as normal server settings.","Si tu te connectes au tableau de bord web avec Discord, on lit seulement ton nom Discord, ton avatar et la liste des serveurs où tu as la permission « Gérer le serveur » (portées <code>identify</code> et <code>guilds</code>). Le jeton d'accès Discord est utilisé une seule fois puis révoqué aussitôt. Cette liste est gardée dans la mémoire du bot 12 heures au maximum et supprimée à la déconnexion ; elle n'est jamais écrite dans la base de données. Un cookie technique (nécessaire pour rester connecté) est déposé ; il n'y a aucun cookie de suivi ni de publicité. Les changements que tu fais sont enregistrés comme des réglages normaux du serveur.","Si inicias sesión en el panel web con Discord, solo leemos tu nombre de Discord, tu avatar y la lista de servidores donde tienes el permiso «Gestionar servidor» (ámbitos <code>identify</code> y <code>guilds</code>). El token de acceso de Discord se usa una sola vez y se revoca de inmediato. Esta lista se guarda en la memoria del bot como máximo 12 horas y se borra al cerrar sesión; nunca se escribe en la base de datos. Se instala una cookie técnica (necesaria para mantener la sesión); no hay cookies de seguimiento ni de publicidad. Los cambios que haces se guardan como ajustes normales del servidor."))
 + sec(("7. Children","7. Mineurs","7. Menores"),
  P("Discord requires users to be at least 13 (or the minimum age in their country). The bot is not aimed at children.","Discord exige un âge minimum de 13 ans (ou l'âge minimum de ton pays). Le bot ne s'adresse pas aux enfants.","Discord exige tener al menos 13 años (o la edad mínima de tu país). El bot no está dirigido a niños."))
 + sec(("8. Changes","8. Modifications","8. Cambios"),
  P("If this policy changes, the date at the top changes. Important changes are announced in the support server.","Si cette politique change, la date en haut change. Les changements importants sont annoncés sur le serveur de support.","Si esta política cambia, cambia la fecha de arriba. Los cambios importantes se anuncian en el servidor de soporte.")))
page("privacy.html", "Privacy policy · Guardix", "What data Guardix stores, why, for how long, and how to erase it.", priv)

terms = legal(("Terms of service","Conditions d'utilisation","Términos del servicio"),
 sec(("1. Using the bot","1. Utiliser le bot","1. Uso del bot"),
  P(f"By adding or using {NAME} you accept these terms. If you add it to a server, you confirm you are allowed to manage that server.",f"En ajoutant ou en utilisant {NAME}, tu acceptes ces conditions. Si tu l'ajoutes à un serveur, tu confirmes avoir le droit de gérer ce serveur.",f"Al añadir o usar {NAME} aceptas estos términos. Si lo añades a un servidor, confirmas que tienes permiso para gestionarlo."))
 + sec(("2. Rules","2. Règles","2. Normas"),
  UL(("Follow <a href=\"https://discord.com/terms\">Discord's Terms of Service</a> and Community Guidelines.","Respecte les <a href=\"https://discord.com/terms\">conditions d'utilisation de Discord</a> et ses règles de la communauté.","Cumple los <a href=\"https://discord.com/terms\">Términos del servicio de Discord</a> y sus normas de la comunidad."),
     ("Do not use the bot for harassment, spam, illegal content, or to attack, overload or reverse-engineer the service.","N'utilise pas le bot pour du harcèlement, du spam, des contenus illégaux, ni pour attaquer, surcharger ou décompiler le service.","No uses el bot para acoso, spam, contenido ilegal, ni para atacar, sobrecargar o aplicar ingeniería inversa al servicio."),
     ("Server staff are responsible for how they configure the bot and for the moderation actions they run with it.","Le staff d'un serveur est responsable de la façon dont il configure le bot et des actions de modération qu'il lance avec.","El staff de un servidor es responsable de cómo configura el bot y de las acciones de moderación que realiza con él.")))
 + sec(("3. Availability","3. Disponibilité","3. Disponibilidad"),
  P("The bot is provided free of charge and “as is”. It can be down, updated or changed at any time, and features can be added, changed or removed. We do our best, but we cannot promise it will always work or be error-free.","Le bot est fourni gratuitement et « en l'état ». Il peut être indisponible, mis à jour ou modifié à tout moment, et des fonctions peuvent être ajoutées, changées ou retirées. Nous faisons de notre mieux, mais nous ne pouvons pas promettre qu'il fonctionnera toujours ni sans erreur.","El bot se ofrece gratis y «tal cual». Puede estar caído, actualizarse o cambiar en cualquier momento, y se pueden añadir, cambiar o quitar funciones. Hacemos lo posible, pero no podemos prometer que funcione siempre ni sin errores."))
 + sec(("4. Removal","4. Retrait","4. Retirada"),
  P("We can remove the bot from a server or block a user who breaks these terms or Discord's rules. You can remove the bot at any time. See the privacy policy for what happens to your data.","Nous pouvons retirer le bot d'un serveur ou bloquer un utilisateur qui ne respecte pas ces conditions ou les règles de Discord. Tu peux retirer le bot à tout moment. Consulte la politique de confidentialité pour savoir ce qui arrive à tes données.","Podemos retirar el bot de un servidor o bloquear a un usuario que incumpla estos términos o las normas de Discord. Puedes quitar el bot en cualquier momento. Consulta la política de privacidad para saber qué ocurre con tus datos."))
 + sec(("5. Liability","5. Responsabilité","5. Responsabilidad"),
  P("To the extent allowed by law, we are not liable for indirect damage or loss of data or profit caused by using or being unable to use the bot. Nothing here limits rights that cannot be limited by law.","Dans la mesure permise par la loi, nous ne sommes pas responsables des dommages indirects ni des pertes de données ou de profits liés à l'utilisation ou à l'impossibilité d'utiliser le bot. Rien ici ne limite les droits qui ne peuvent pas l'être par la loi.","En la medida que permita la ley, no somos responsables de daños indirectos ni de pérdida de datos o beneficios derivados del uso o la imposibilidad de uso del bot. Nada aquí limita derechos que la ley no permite limitar."))
 + sec(("6. Independence","6. Indépendance","6. Independencia"),
  P("The bot is an independent community project. It is not affiliated with, endorsed by or sponsored by Discord Inc. or any game publisher. Game names and logos belong to their owners.","Le bot est un projet communautaire indépendant. Il n'est pas affilié à Discord Inc. ni à un éditeur de jeu, ni approuvé ou parrainé par eux. Les noms et logos de jeux appartiennent à leurs propriétaires.","El bot es un proyecto comunitario independiente. No está afiliado, respaldado ni patrocinado por Discord Inc. ni por ningún editor de juegos. Los nombres y logos de juegos pertenecen a sus propietarios."))
 + sec(("7. Law and contact","7. Droit applicable et contact","7. Ley aplicable y contacto"),
  P(f"These terms are governed by French law. Contact: {MAIL}.",f"Ces conditions sont régies par le droit français. Contact : {MAIL}.",f"Estos términos se rigen por la ley francesa. Contacto: {MAIL}.")))
page("terms.html", "Terms of service · Guardix", "The rules for using the Guardix Discord bot.", terms)


# ======================================================= STATUS
stp = f"""<div class="wrap"><main class="doc" style="max-width:760px"><h1>{T("Status","Statut","Estado")}</h1>
{B("p","Live check of the bot's public web service. The page refreshes every 30 seconds.","Vérification en direct du service web public du bot. La page se rafraîchit toutes les 30 secondes.","Comprobación en directo del servicio web público del bot. La página se actualiza cada 30 segundos.")}
<div class="stcard" id="stcard" data-state="wait"><div class="sth"><span class="sdot"></span><b class="stt"><span lang="en">Checking…</span><span lang="fr">Vérification…</span><span lang="es">Comprobando…</span></b></div>
<div class="stgrid"><div><small>{T("Response time","Temps de réponse","Tiempo de respuesta")}</small><b id="st-ms">–</b></div><div><small>{T("Servers","Serveurs","Servidores")}</small><b id="st-srv">–</b></div><div><small>{T("Last check","Dernier contrôle","Última comprobación")}</small><b id="st-at">–</b></div></div></div>
<p class="muted"><small>{T("If the status stays red, check the support server for news.","Si le statut reste rouge, regarde les nouvelles sur le serveur de support.","Si el estado sigue en rojo, mira las novedades en el servidor de soporte.")}</small></p>
<div class="cta"><a class="btn alt" data-cfg="support">{T("Support server","Serveur de support","Servidor de soporte")}</a></div></main></div>
<span id="st-ok" hidden><span lang="en">Operational</span><span lang="fr">Opérationnel</span><span lang="es">Operativo</span></span>
<span id="st-ko" hidden><span lang="en">Unreachable</span><span lang="fr">Injoignable</span><span lang="es">Inaccesible</span></span>"""
page("status.html", "Guardix Bot status", "Live status of the Guardix Discord bot.", stp)
print("ok")
