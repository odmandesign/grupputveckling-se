"""Innehållet på undersidorna. Kör `python3 tools/bygg.py` efter ändringar.

Copyregler: inga priser, inga floskler, ställ oss inte mot teambuilding, påstå inte
att forskning visar att improvisation skapar psykologisk trygghet (det är inte visat).

Vinkel: improvisation är metoden, psykologisk trygghet är målet. Varje sida ska nämna
improvisation i rubrik eller ingress, och varje avsnitt ska leda dit. Teorin är Edmondson
och Google Project Aristotle. Skriv inte allmänt om fasmodeller, ledarutveckling eller
aktiviteter som vi inte arbetar med.
"""
UPPDATERAD = "2026-12-30"

SIDOR = [
{
"slug": "grupputveckling",
"namn": "Grupputveckling",
"title": "Grupputveckling med improvisation: så går det till | Grupputveckling.se",
"desc": "Vad grupputveckling är, varför vi använder improvisation som metod och hur en workshop går till, från första samtal till uppföljning efter fyra månader.",
"h1": "Grupputveckling med improvisation",
"lead": "Grupputveckling är ett planerat arbete för att en grupp ska fungera bättre tillsammans. <b>Vi gör det med improvisation.</b> Gruppen tränar på att lyssna, ta initiativ, bygga vidare på varandras idéer och hantera misstag.",
"bild": ("img/g/varfor-pepp.jpg", "Kollegor i gula tröjor peppar en skrattande kollega"),
"delar": [
("När behöver en arbetsgrupp grupputveckling?", """
<p>Sällan för att folk saknar kompetens. Oftare för att gruppen inte får ut den. Vanliga tecken:</p>
<ul>
<li>Samma tre personer pratar på varje möte.</li>
<li>Alla håller med på mötet, men sen händer ingenting.</li>
<li>Misstag döljs i stället för att delas.</li>
<li>Det skaver mellan kollegor, men ingen tar upp det.</li>
<li>Gruppen är ny, har fått en ny chef eller har slagits ihop med en annan.</li>
</ul>
<p>Allt detta är beteenden, och beteenden går att träna. Det är där improvisationen kommer in.</p>"""),
("Varför använder vi improvisation?", """
<p>I improvisation möts alla direkt. Allt är nytt för alla, så titlar, vana och roller ger inget försprång. Ni kommer förbi kallpratet och lär känna varandra på riktigt.</p>
<p>Den som improviserar kan inte planera i förväg. Då behöver man göra det som också får en arbetsgrupp att fungera:</p>
<div class="tbl"><table>
<thead><tr><th scope="col">I övningen</th><th scope="col">På jobbet</th></tr></thead>
<tbody>
<tr><th scope="row">Lyssna klart, annars vet du inte vad du ska svara på</th><td>Fler kommer till tals på mötet</td></tr>
<tr><th scope="row">Säg ”ja, och” och bygg vidare på det du får</th><td>Idéer prövas innan de avfärdas</td></tr>
<tr><th scope="row">Börja utan att veta hur det slutar</th><td>Någon vågar ta första steget</td></tr>
<tr><th scope="row">Gör fel, skratta och fortsätt</th><td>Misstag kommer fram i tid</td></tr>
</tbody></table></div>
<p>Ingen scen, ingen publik, ingen behöver vara rolig.</p>"""),
("Vad är målet?", """
<p><b>Psykologisk trygghet</b>: att alla vågar fråga, säga emot och erkänna misstag. När Google studerade 180 av sina team var det den viktigaste av de fem saker som skilde de bästa teamen från de andra.</p>
<p>Läs mer om <a href="/psykologisk-trygghet/">psykologisk trygghet och hur ni tränar den</a>.</p>
<p class="src">Källa: <a href="https://rework.withgoogle.com/intl/en/guides/understand-team-effectiveness">Google re:Work, Understand team effectiveness</a>.</p>"""),
("Hur går grupputveckling till hos oss?", """
<ol>
<li><b>Samtal, 20 minuter.</b> Ni berättar om gruppen och vad ni vill uppnå. Vi föreslår ett upplägg.</li>
<li><b>Workshop, från 2 timmar till en heldag.</b> Hos er eller i en lokal ni väljer. Gruppen improviserar i par, smågrupper och helgrupp. Mellan övningarna pratar vi om var samma sak händer på jobbet.</li>
<li><b>Handlingsplan, samma dag.</b> Gruppen formulerar egna åtaganden. Vi dokumenterar och skickar dem till er.</li>
<li><b>Uppföljning.</b> Vi mäter direkt efter workshopen och igen efter fyra månader.</li>
</ol>"""),
("Vad säger forskningen om improvisation?", """
<p>I en studie från 2020 fick en grupp improvisera i 20 minuter medan en jämförelsegrupp gjorde liknande övningar efter manus. <b>De som improviserade blev gladare och mer bekväma med att inte veta vad som ska hända.</b> Studien mätte enskilda personer direkt efteråt, inte arbetsgrupper över tid. Därför följer vi upp varje workshop, direkt och efter fyra månader.</p>
<p>I vår senaste uppföljning skulle 19 av 20 deltagare rekommendera workshopen.</p>
<p class="src">Källa: Felsman, Gunawardena och Seifert (2020), <a href="https://doi.org/10.1016/j.tsc.2020.100632">Improv experience promotes divergent thinking, uncertainty tolerance, and affective well-being</a>. Thinking Skills and Creativity 35.</p>"""),
],
"faq": [
("Hur stor kan gruppen vara?", "Från 3 personer, vanligast upp till 30. Är ni fler delar vi upp er i flera rum eller anpassar formatet."),
("Hur lång tid tar det?", "En workshop är från 2 timmar till en heldag. För grupper i förändring, till exempel efter en omorganisation, passar ofta flera tillfällen."),
("Ska chefen vara med?", "Ja, gärna, och på samma villkor som alla andra. När chefen också vågar göra fel blir det lättare för resten av gruppen."),
("Är grupputveckling samma sak som teambuilding?", "De går in i varandra. Vår <a href=\"/teambuilding/\">teambuilding</a> bygger på samma övningar i improvisation. När vi säger grupputveckling menar vi att gruppen också bestämmer vad den ska göra annorlunda, och att vi följer upp det."),
("Måste man kunna improvisera?", "Nej. Övningarna är prestationslösa och ingen står på scen. Även den som är blyg kan vara med på sina egna villkor."),
],
},
{
"slug": "teambuilding",
"namn": "Teambuilding",
"title": "Teambuilding med improvisation för arbetsgrupper | Grupputveckling.se",
"desc": "Teambuilding med improvisation för företag och kommuner. Så går det till, och tre övningar som ni kan göra själva på nästa möte.",
"h1": "Teambuilding med improvisation",
"lead": "Vår teambuilding är en workshop där hela gruppen improviserar tillsammans. <b>Ni möts bortom invanda roller och mönster och lär känna varandra på riktigt</b>, och tar med er det till jobbet.",
"bild": ("img/g/hero-par.jpg", "En glad arbetsgrupp i gula kläder tränger ihop sig framför kameran"),
"delar": [
("Varför improvisation som teambuilding?", """
<ul>
<li><b>Alla börjar från noll.</b> Övningarna är nya för alla, så det spelar ingen roll vem som är chef, vältränad eller van att prata inför folk.</li>
<li><b>Alla är med hela tiden.</b> Man arbetar i par, smågrupper och helgrupp, och byter ofta. Ingen står och tittar på.</li>
<li><b>Ni tränar på samarbetet.</b> Övningarna går ut på att lyssna, bygga vidare på varandras idéer och ta misstag med ro. Det är samma saker som behövs på nästa möte.</li>
<li><b>Det är roligt.</b> Skrattet kommer av det som händer mellan er, inte av att någon försöker vara rolig.</li>
</ul>"""),
("Tre övningar i teambuilding att göra själva", """
<p>Övningarna bygger på improvisation och kommer från våra workshops. De tar runt tio minuter var och kräver inget material. Alla gör samtidigt, så ingen står och tittar på.</p>
<h3>1. Ja, och …</h3>
<p><b>8–10 minuter, i par.</b> Planera en påhittad personalfest. I två minuter besvaras varje förslag med ”Ja, men …” och en invändning. I nästa två minuter besvaras varje förslag med ”Ja, och …” och något som bygger vidare. Prata efteråt om vad som hände med energin, och när ni säger ”ja, men” på era möten.</p>
<h3>2. Ett ord i taget</h3>
<p><b>10 minuter, i ring.</b> Hitta på en titel och berätta historien ett ord per person, runt ringen. Ingen kan styra, så alla måste lyssna. Är ni fler än tio delar ni upp er i flera ringar. Prata efteråt om hur det kändes att släppa sin egen plan.</p>
<h3>3. Hurra, fel!</h3>
<p><b>8 minuter, i par.</b> Räkna till tre turvis, om och om igen. När någon gör fel sträcker båda upp armarna och säger ”Hurra!”. Efter en minut byter ni ut ettan mot en handklapp, sedan tvåan mot en stampning. Prata efteråt om hur ni tar emot misstag på jobbet.</p>"""),
("Så går teambuilding till med oss", """
<p>Vi håller workshops för arbetsgrupper, som kick-off, på en planeringsdag eller när gruppen har kört fast. Vi leder övningarna, och mellan dem pratar gruppen om vad som hände och hur det ser ut på jobbet.</p>
<p>Workshopen är från 2 timmar till en heldag och byggs för er grupp. Den slutar med att gruppen skriver ner egna åtaganden, och vi mäter effekten direkt efteråt och efter fyra månader. Målet är en grupp med högre <a href="/psykologisk-trygghet/">psykologisk trygghet</a>.</p>
<p>”Om vi har bra relationer kan vi lösa det mesta.” <br><b>Christina, Skövde kommun</b></p>"""),
],
"faq": [
("Måste man vara rolig eller kunna improvisera?", "Nej. Övningarna är prestationslösa och ingen behöver ha provat förut."),
("Hur många kan vara med?", "Från 3 personer, vanligast upp till 30. Är ni fler delar vi upp er i flera rum eller anpassar formatet."),
("Var håller ni till?", "Vi kommer till er, eller till en lokal ni väljer."),
("Passar det för den som är blyg?", "Ja. Övningarna görs samtidigt i par och smågrupper, och ingen behöver stå framför de andra. Var och en är med på sina egna villkor."),
("Kan ni vara med på en kick-off eller konferens?", "Ja. En workshop på ett par timmar passar bra som en del av en längre dag."),
],
},
{
"slug": "psykologisk-trygghet",
"namn": "Psykologisk trygghet",
"title": "Psykologisk trygghet: träna den med improvisation | Grupputveckling.se",
"desc": "Vad psykologisk trygghet är, hur ni märker om den saknas i arbetsgruppen och hur ni kan träna på den med improvisation.",
"h1": "Träna psykologisk trygghet med improvisation",
"lead": "Psykologisk trygghet är när alla i en grupp vågar <b>fråga, säga emot och erkänna misstag</b> utan att bli bestraffade eller förlöjligade. Det går att träna, och vårt verktyg är improvisation.",
"bild": ("img/g/ai-trygghet.jpg", "Sex kollegor i gula kläder runt ett skrivbord sträcker upp nävarna och ler"),
"delar": [
("Varför är psykologisk trygghet viktigt?", """
<p>Begreppet är mest känt genom Amy Edmondson, professor vid Harvard Business School. Google såg hur viktig den är när de studerade 180 av sina team för att förstå varför vissa fungerade bättre än andra. Av fem saker som skilde dem åt var psykologisk trygghet den viktigaste.</p>
<p>Vilka som satt i teamet spelade mindre roll. Varken individuella prestationer, hur utåtriktade medlemmarna var eller hur länge de hade arbetat hade något tydligt samband med hur bra teamen fungerade. Därför arbetar vi med det som händer mellan människorna i gruppen.</p>
<p class="src">Källa: <a href="https://rework.withgoogle.com/intl/en/guides/understand-team-effectiveness">Google re:Work, Understand team effectiveness</a>.</p>"""),
("Hur märker man att tryggheten saknas?", """
<div class="tbl"><table>
<thead><tr><th scope="col">Situation</th><th scope="col">När tryggheten är låg</th><th scope="col">När den är hög</th></tr></thead>
<tbody>
<tr><th scope="row">Någon gör ett misstag</th><td>Det tystas ner</td><td>Det berättas tidigt, så att det går att rätta till</td></tr>
<tr><th scope="row">Någon är tveksam till ett beslut</th><td>Det sägs efter mötet</td><td>Det sägs på mötet</td></tr>
<tr><th scope="row">Någon förstår inte</th><td>Ingen frågar</td><td>Frågan ställs direkt</td></tr>
<tr><th scope="row">Någon har en ny idé</th><td>Den stannar i huvudet</td><td>Andra bygger vidare på den</td></tr>
</tbody></table></div>
<p>Vill ni ha en första bild? <a href="/#test">Testa er grupp på 2 minuter</a>.</p>"""),
("Hur tränar man psykologisk trygghet med improvisation?", """
<p>Att höra om psykologisk trygghet ändrar sällan hur en grupp beter sig på måndag. Gruppen behöver öva, först på sådant som inte spelar någon roll och sedan på det som gör det. Improvisation passar för det:</p>
<ul>
<li><b>Misstag blir ofarliga.</b> I övningen <i>Hurra, fel!</i> firar man varje gång det blir fel. Sedan pratar gruppen om hur den tar emot misstag på jobbet.</li>
<li><b>Alla får plats.</b> I <i>Ett ord i taget</i> säger alla lika mycket och ingen kan styra. Den som brukar vara tyst hörs, och den som brukar ta över får lyssna.</li>
<li><b>Idéer får ett svar.</b> I <i>Ja, och …</i> bygger man vidare på det den andra säger. Gruppen märker skillnaden mot när varje förslag möts av en invändning.</li>
</ul>
<p>Vill ni prova själva finns <a href="/teambuilding/">instruktioner till alla tre övningarna</a>.</p>"""),
("Vad gör chefen?", """
<p>Edmondson beskriver tre uppgifter för den som leder. Alla tre går att öva på när chefen är med och improviserar på samma villkor som gruppen:</p>
<ol>
<li><b>Sätt ramarna.</b> Säg rakt ut att ingen vet allt och att misstag kommer att ske.</li>
<li><b>Bjud in.</b> Ställ öppna frågor, lyssna klart och säg själv ”det vet jag inte”.</li>
<li><b>Ta emot det som sägs.</b> Tacka den som berättar om ett problem och prata om nästa steg.</li>
</ol>
<p class="src">Källa: Edmondson (2018), The Fearless Organization.</p>"""),
("Vad säger forskningen om improvisation?", """
<p>I en studie från 2020 fick en grupp improvisera i 20 minuter medan en jämförelsegrupp gjorde liknande övningar efter manus. <b>De som improviserade blev gladare och mer bekväma med att inte veta vad som ska hända.</b> Studien mätte enskilda personer direkt efteråt, inte arbetsgrupper över tid. Därför följer vi upp varje workshop, direkt och efter fyra månader.</p>
<p class="src">Källa: Felsman, Gunawardena och Seifert (2020), <a href="https://doi.org/10.1016/j.tsc.2020.100632">Improv experience promotes divergent thinking, uncertainty tolerance, and affective well-being</a>. Thinking Skills and Creativity 35.</p>"""),
],
"faq": [
("Betyder trygghet att alla ska vara snälla?", "Nej. I en trygg grupp är det lättare att säga emot varandra. Man kan vara oense om en fråga och ändå arbeta bra ihop."),
("Hur lång tid tar det att bygga trygghet?", "Det finns inget säkert svar. Det beror på gruppen och på hur chefen agerar i vardagen. En workshop i improvisation är en start. Sedan avgör det ni gör veckorna efteråt."),
("Måste man våga stå framför andra?", "Nej. Alla övar samtidigt, i par, smågrupper eller ring. Ingen scen och ingen publik."),
],
},
]
