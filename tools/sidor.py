"""Innehållet på undersidorna. Kör `python3 tools/bygg.py` efter ändringar.

Copyregler: inga priser, inga floskler, ställ oss inte mot teambuilding, påstå inte
att forskning visar att improvisation skapar psykologisk trygghet (det är inte visat).
"""
UPPDATERAD = "2026-12-27"

SIDOR = [
{
"slug": "grupputveckling",
"namn": "Grupputveckling",
"title": "Vad är grupputveckling? Så går det till | Grupputveckling.se",
"desc": "Vad grupputveckling är, när en arbetsgrupp behöver det, vilka faser en grupp går igenom och hur en workshop går till, från första samtal till uppföljning.",
"h1": "Vad är grupputveckling?",
"lead": "Grupputveckling är ett planerat arbete för att en grupp ska fungera bättre tillsammans. <b>Gruppen tränar på hur den pratar, lyssnar, tar beslut och hanterar misstag</b>, och bestämmer själv vad den ska göra annorlunda i vardagen.",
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
<p>Det går också bra att börja när allt fungerar. Det är lättare att träna på svåra samtal innan de behövs.</p>"""),
("Vad är skillnaden mellan grupputveckling, teambuilding och ledarutveckling?", """
<p>Orden används ofta om varandra. Så här skiljer vi på dem:</p>
<div class="tbl"><table>
<thead><tr><th scope="col"></th><th scope="col">Vem deltar?</th><th scope="col">Vad är målet?</th><th scope="col">Vad händer efteråt?</th></tr></thead>
<tbody>
<tr><th scope="row">Teambuilding</th><td>Hela gruppen</td><td>Lära känna varandra och stärka relationerna</td><td>Beror på upplägget</td></tr>
<tr><th scope="row">Grupputveckling</th><td>Hela gruppen, med chefen</td><td>Ändra hur gruppen samarbetar i vardagen</td><td>Åtaganden som följs upp</td></tr>
<tr><th scope="row">Ledarutveckling</th><td>Chefen eller ledningsgruppen</td><td>Utveckla chefens sätt att leda</td><td>Beror på programmet</td></tr>
</tbody></table></div>
<p>Teambuilding kan vara en del av grupputvecklingen. Läs mer om <a href="/teambuilding/">teambuilding som märks på jobbet</a>.</p>"""),
("Vilka faser går en grupp igenom?", """
<p>En vanlig modell är Susan Wheelans, som kallas IMGD. Den beskriver fyra faser för grupper som arbetar tillsammans:</p>
<ol>
<li><b>Tillhörighet och trygghet.</b> Alla är artiga och tittar mycket på ledaren. Få säger emot.</li>
<li><b>Opposition och konflikt.</b> Mål och arbetssätt ifrågasätts. Det är jobbigt, men det är så gruppen hittar gemensamma mål.</li>
<li><b>Tillit och struktur.</b> Målen är överenskomna och rollerna tydligare. Ledaren behöver styra mindre.</li>
<li><b>Arbete och produktivitet.</b> Gruppen lägger sin kraft på uppgiften, delar på ledarskapet och ger varandra återkoppling.</li>
</ol>
<p>Faserna går in i varandra, och en grupp kan backa, till exempel när nya kollegor börjar. Därför är grupputveckling sällan något man blir klar med.</p>
<p class="src">Källor: <a href="https://www.astrakan.se/imgd-susan-wheelans-modell-for-grupputveckling/">Astrakan om IMGD</a>, <a href="https://www.ledarna.se/stod-i-chefsrollen/leda-medarbetare/grupputveckling/">Ledarna om grupputveckling</a>.</p>"""),
("Hur går grupputveckling till hos oss?", """
<ol>
<li><b>Samtal, 20 minuter.</b> Ni berättar om gruppen och vad ni vill uppnå. Vi föreslår ett upplägg.</li>
<li><b>Workshop, från 2 timmar till en heldag.</b> Hos er eller i en lokal ni väljer. Gruppen gör övningar i par, smågrupper och helgrupp. Mellan övningarna pratar vi om hur det ser ut på jobbet.</li>
<li><b>Handlingsplan, samma dag.</b> Gruppen formulerar egna åtaganden. Vi dokumenterar och skickar dem till er.</li>
<li><b>Uppföljning.</b> Vi mäter direkt efter workshopen och igen efter fyra månader.</li>
</ol>
<p>Vi har valt improvisation som verktyg. I improvisation är allt nytt för alla, så titlar och invanda roller spelar mindre roll. Gruppen får träna på att lyssna, ta initiativ och bygga vidare på varandras idéer. Ingen scen, ingen publik, ingen behöver vara rolig.</p>"""),
("Vad kan man förvänta sig för resultat?", """
<p>En stor sammanställning av forskningen, Klein med flera 2009, fann att insatser för att utveckla team i snitt har en <b>måttlig positiv effekt</b>. Effekten var tydligast på hur gruppmedlemmarna känner för gruppen och hur de samarbetar.</p>
<p>I vår senaste uppföljning skulle 19 av 20 deltagare rekommendera workshopen.</p>
<p>En enskild workshop kan ge en ny start. Större förändringar kräver oftast flera tillfällen, och att chefen håller liv i det gruppen har kommit överens om.</p>
<p class="src">Källa: <a href="https://doi.org/10.1177/1046496408328821">Klein m.fl. (2009), Does Team Building Work? Small Group Research 40(2), 181–222</a>.</p>"""),
],
"faq": [
("Hur stor kan gruppen vara?", "Från 3 personer, vanligast upp till 30. Är ni fler delar vi upp er i flera rum eller anpassar formatet."),
("Hur lång tid tar det?", "En workshop är från 2 timmar till en heldag. För grupper i förändring, till exempel efter en omorganisation, passar ofta flera tillfällen."),
("Ska chefen vara med?", "Ja, gärna, och på samma villkor som alla andra. När chefen också vågar göra fel blir det lättare för resten av gruppen."),
("Måste man kunna improvisera?", "Nej. Övningarna är prestationslösa och ingen står på scen. Även den som är blyg kan vara med på sina egna villkor."),
],
},
{
"slug": "teambuilding",
"namn": "Teambuilding",
"title": "Teambuilding för arbetsgrupper, med effekt på jobbet | Grupputveckling.se",
"desc": "Teambuilding för företag och kommuner. Vad forskningen säger fungerar, hur ni väljer rätt upplägg och tre övningar ni kan göra själva på nästa möte.",
"h1": "Teambuilding som märks på jobbet",
"lead": "Teambuilding är aktiviteter där en arbetsgrupp stärker relationer och samarbete. <b>Vårt råd: bestäm först varför ni gör det, och vad som ska bli annorlunda efteråt.</b>",
"bild": ("img/g/hero-par.jpg", "En glad arbetsgrupp i gula kläder tränger ihop sig framför kameran"),
"delar": [
("Fungerar teambuilding?", """
<p>Ja, i snitt. Klein med flera gick 2009 igenom tidigare studier och fann en <b>måttlig positiv effekt</b>, tydligast på hur gruppmedlemmarna känner för gruppen och hur de samarbetar.</p>
<p>Forskarna delade in teambuilding i fyra delar:</p>
<ul>
<li><b>Mål:</b> gruppen blir överens om vad den ska uppnå.</li>
<li><b>Relationer:</b> gruppen lär känna varandra och bygger tillit.</li>
<li><b>Problemlösning:</b> gruppen löser verkliga problem ihop.</li>
<li><b>Roller:</b> det blir tydligt vem som gör vad.</li>
</ul>
<p>Använd listan när ni planerar. Vilken av delarna behöver er grupp mest just nu?</p>
<p class="src">Källa: <a href="https://doi.org/10.1177/1046496408328821">Klein m.fl. (2009), Does Team Building Work? Small Group Research 40(2), 181–222</a>.</p>"""),
("Hur väljer man rätt teambuilding?", """
<p>Börja med vad ni vill ska hända, inte med aktiviteten.</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Ni vill …</th><th scope="col">Då passar</th><th scope="col">Tänk på</th></tr></thead>
<tbody>
<tr><th scope="row">ha roligt ihop</th><td>En gemensam aktivitet eller middag</td><td>Välj något där alla kan vara med, oavsett kondition och intressen</td></tr>
<tr><th scope="row">lära känna varandra</th><td>Övningar där man byter par och grupp ofta</td><td>Låt inte folk välja grupp själva, då blir det samma som alltid</td></tr>
<tr><th scope="row">samarbeta bättre</th><td>En workshop kopplad till ert arbete</td><td>Avsätt tid för att prata om vad ni tar med er</td></tr>
<tr><th scope="row">komma vidare efter en förändring</th><td>Flera tillfällen</td><td>Bestäm i förväg hur ni följer upp</td></tr>
</tbody></table></div>"""),
("Tre teambuildingövningar ni kan göra själva", """
<p>Övningarna kommer från våra workshops. De tar runt tio minuter var och kräver inget material. Alla gör samtidigt, så ingen står och tittar på.</p>
<h3>1. Ja, och …</h3>
<p><b>8–10 minuter, i par.</b> Planera en påhittad personalfest. I två minuter besvaras varje förslag med ”Ja, men …” och en invändning. I nästa två minuter besvaras varje förslag med ”Ja, och …” och något som bygger vidare. Prata efteråt om vad som hände med energin, och när ni säger ”ja, men” på era möten.</p>
<h3>2. Ett ord i taget</h3>
<p><b>10 minuter, i ring.</b> Hitta på en titel och berätta historien ett ord per person, runt ringen. Ingen kan styra, så alla måste lyssna. Är ni fler än tio delar ni upp er i flera ringar. Prata efteråt om hur det kändes att släppa sin egen plan.</p>
<h3>3. Hurra, fel!</h3>
<p><b>8 minuter, i par.</b> Räkna till tre turvis, om och om igen. När någon gör fel sträcker båda upp armarna och säger ”Hurra!”. Efter en minut byter ni ut ettan mot en handklapp, sedan tvåan mot en stampning. Prata efteråt om hur ni tar emot misstag på jobbet.</p>"""),
("Så går teambuilding till med oss", """
<p>Vi håller workshops för arbetsgrupper, som kick-off, på en planeringsdag eller när gruppen har kört fast. Verktyget är improvisation. Ni möts bortom invanda roller och mönster och lär känna varandra på riktigt.</p>
<p>Workshopen är från 2 timmar till en heldag och byggs för er grupp. Den slutar med att gruppen skriver ner egna åtaganden, och vi mäter effekten direkt efteråt och efter fyra månader.</p>
<p>”Om vi har bra relationer kan vi lösa det mesta.” <br><b>Christina, Skövde kommun</b></p>"""),
],
"faq": [
("Hur många kan vara med?", "Från 3 personer, vanligast upp till 30. Är ni fler delar vi upp er i flera rum eller anpassar formatet."),
("Var håller ni till?", "Vi kommer till er, eller till en lokal ni väljer."),
("Passar det för den som är blyg?", "Ja. Övningarna görs samtidigt i par och smågrupper, och ingen behöver stå framför de andra. Var och en är med på sina egna villkor."),
("Kan ni vara med på en kick-off eller konferens?", "Ja. En workshop på ett par timmar passar bra som en del av en längre dag."),
],
},
{
"slug": "psykologisk-trygghet",
"namn": "Psykologisk trygghet",
"title": "Psykologisk trygghet på jobbet: vad det är och hur ni tränar det | Grupputveckling.se",
"desc": "Vad psykologisk trygghet betyder, hur ni märker om den saknas i arbetsgruppen, vad chefen kan göra och hur gruppen kan träna på det.",
"h1": "Vad är psykologisk trygghet?",
"lead": "Psykologisk trygghet är när alla i en grupp vågar <b>fråga, säga emot och erkänna misstag</b> utan att bli bestraffade eller förlöjligade. Begreppet är mest känt genom Amy Edmondson, professor vid Harvard Business School.",
"bild": ("img/g/ai-trygghet.jpg", "Sex kollegor i gula kläder runt ett skrivbord sträcker upp nävarna och ler"),
"delar": [
("Varför är psykologisk trygghet viktigt?", """
<p>Google studerade 180 av sina team för att förstå varför vissa fungerade bättre än andra. Fem saker skilde dem åt, i den här ordningen:</p>
<ol>
<li><b>Psykologisk trygghet:</b> man vågar ta risker inför varandra.</li>
<li><b>Pålitlighet:</b> man gör det man lovat, i tid.</li>
<li><b>Struktur och tydlighet:</b> alla vet vad som förväntas.</li>
<li><b>Mening:</b> arbetet känns viktigt för den som gör det.</li>
<li><b>Påverkan:</b> man ser att arbetet spelar roll.</li>
</ol>
<p>Vilka som satt i teamet spelade mindre roll. Varken individuella prestationer, hur utåtriktade medlemmarna var eller hur länge de hade arbetat hade något tydligt samband med hur bra teamen fungerade.</p>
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
("Betyder trygghet att alla ska vara snälla?", """
<p>Nej. I en trygg grupp är det lättare att säga emot varandra. Trygghet handlar inte om att undvika konflikter eller sänka kraven. Det handlar om att kunna vara oense om en fråga och ändå arbeta bra ihop.</p>"""),
("Vad kan chefen göra?", """
<p>Edmondson beskriver tre uppgifter för den som leder:</p>
<ol>
<li><b>Sätt ramarna.</b> Säg rakt ut att ingen kan veta allt i förväg, att misstag kommer att ske och att ni behöver varandra för att upptäcka dem.</li>
<li><b>Bjud in.</b> Ställ öppna frågor, lyssna klart och säg själv ”det vet jag inte”.</li>
<li><b>Ta emot det som sägs.</b> Tacka den som berättar om ett problem och prata om nästa steg. Säg ifrån när någon bryter mot det ni har kommit överens om.</li>
</ol>
<p class="src">Källor: Edmondson (1999), <a href="https://doi.org/10.2307/2666999">Psychological Safety and Learning Behavior in Work Teams</a>. Edmondson (2018), The Fearless Organization.</p>"""),
("Hur kan gruppen träna på det?", """
<p>Att höra om psykologisk trygghet ändrar sällan hur en grupp beter sig på måndag. Gruppen behöver öva, först på sådant som inte spelar någon roll och sedan på det som gör det.</p>
<p>Därför arbetar vi med improvisation. I övningarna är allt nytt för alla, och det är meningen att det ska bli fel ibland. Gruppen övar på att lyssna, ta initiativ och hantera misstag utan prestige. Sedan pratar vi om var samma sak händer på jobbet, och gruppen bestämmer vad den ska göra annorlunda.</p>
<p>Vill ni prova själva först finns <a href="/teambuilding/">tre övningar att göra på nästa möte</a>.</p>"""),
],
"faq": [
("Går det att mäta psykologisk trygghet?", "Ja. Edmondson tog 1999 fram sju påståenden som gruppen svarar på, till exempel om det är lätt att be andra om hjälp. Titta på gruppens snitt och låt svaren vara anonyma."),
("Hur lång tid tar det att bygga trygghet?", "Det finns inget säkert svar. Det beror på gruppen och på hur chefen agerar i vardagen. En workshop kan vara en start, men det är det ni gör veckorna efteråt som avgör."),
("Är psykologisk trygghet samma sak som tillit?", "Inte riktigt. Tillit handlar om vad du tror om en annan person. Psykologisk trygghet handlar om hur det känns att säga sin mening i gruppen."),
],
},
]
