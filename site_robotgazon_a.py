# Artículos y correcciones añadidos el 26 nov 2026 (build.py los carga si existe este archivo).
NOTE = ('<p class="note">Unele linkuri către magazine pot fi linkuri de afiliere. Prețurile sunt orientative, '
        'verificate la data actualizării; verifică prețul final în magazin.</p>')

# Corrección: el X450E es de la serie X4, con tracción integral (Xero-Turn AWD) y pendientes de hasta 84 %.
PATCH = {
    'segway-navimow-x450e': {
        'meta': 'Segway Navimow X450E pentru gazon mare: până la 5.000 m², lățime de tăiere 43 cm, tracțiune integrală și pante de până la 84%, ~16.490 lei.',
        'keys': [['Suprafață', '5.000 m²'], ['Lățime tăiere', '43 cm'], ['Tracțiune', 'integrală (AWD)'], ['Pantă', 'până la 84%']],
        'desc': ('<p>Seria X4 de la Segway este gândită pentru suprafețe mari. X450E are o lățime de tăiere de 43 cm (de peste '
                 'două ori mai mare decât modelele i), tracțiune integrală Xero-Turn AWD, urcă pante de până la 84% (40°) și poate '
                 'întreține până la 5.000 m². Se orientează cu Network RTK și camere de 360°, fără fir de perimetru.</p>\n'
                 '<p>Într-un test comparativ din 2026 al unei publicații norvegiene, fratele său X420E a ieșit „cel mai bun din test” '
                 'între roboții cu tracțiune integrală, iar în SUA modelul X430 a fost desemnat cel mai bun robot de tuns în general '
                 'de echipa Bob Vila. Seria X are deci o reputație solidă.</p>\n<h2>Merită pentru tine?</h2><p>Doar dacă ai cu '
                 'adevărat o suprafață mare. Sub 1.000 m² un i206 sau i210 face aceeași treabă pentru o treime din preț.</p>'),
        'pros': ['Lățime de tăiere de 43 cm', 'Până la 5.000 m²', 'Tracțiune integrală, pante de până la 84%',
                 'Seria X: rezultate foarte bune în testele independente'],
        'specs': [['Suprafață recomandată', 'până la 5.000 m²'], ['Lățime de tăiere', '43 cm'],
                  ['Tracțiune', 'integrală (Xero-Turn AWD)'], ['Pantă maximă', '84% (40°)'],
                  ['Navigare', 'Network RTK + camere 360°, fără fir']],
        'src': 'Surse: Hornbach România; fișa producătorului și MediaMarkt (seria X4); teste tek.no și Bob Vila (2026).',
        'spec': {'area': [5000, '5.000 m²'], 'cut': [43, '43 cm'], 'nav': 'Network RTK + Vision', 'awd': 'Da (84%)',
                 'price': [16490, '~16.490 lei'], 'ideal': 'Curți mari, pensiuni'},
    },
}

PAGES = [
{
    'slug': 'cel-mai-bun-robot-tuns-iarba-2026',
    'date': '2026-11-26',
    'date_ro': '26 noiembrie 2026',
    'title': 'Cel mai bun robot de tuns iarba 2026: ce model alegi',
    'kind': 'article',
    'short': 'Cel mai bun robot 2026',
    'desc': 'Cel mai bun robot de tuns iarba în 2026, pe categorii: pentru curți mici, cu pantă, cu mulți copaci, pentru buget redus și pentru suprafețe mari. Prețuri din România.',
    'h1': 'Cel mai bun robot de tuns iarba în 2026, pe categorii',
    'lead': 'Nu există un singur „cel mai bun” robot. Există cel mai bun pentru curtea ta. Iată alegerile noastre, cu prețuri din magazinele din România.',
    'body': """<p>Roboții de tuns iarba s-au schimbat complet în ultimii doi ani. Firul de perimetru îngropat în pământ a devenit opțional: modelele noi se orientează prin satelit (RTK), camere și, la cele mai scumpe, senzori LiDAR. Prețurile au coborât, iar în România găsești acum roboți fără fir de la mai puțin de 4.000 de lei, la Hornbach, eMAG sau Altex.</p>
<p>Ca să alegi bine, contează trei lucruri, în ordinea asta: <strong>suprafața</strong> reală de iarbă, <strong>panta</strong> maximă din curte și <strong>câte obstacole</strong> blochează cerul (copaci, case înalte, pergole). Am grupat recomandările după aceste criterii.</p>

<h2>Pe scurt: alegerile noastre</h2>
<div class="tw"><table class="t"><tr><th>Categorie</th><th>Recomandare</th><th>Preț orientativ</th><th>De ce</th></tr>
<tr><td>Buget mic, curte plană</td><td>Ecovacs GOAT O600 RTK</td><td>~3.690 lei</td><td>Fără fir, până la ~600 m², pante de 45%</td></tr>
<tr><td>Curte mică, deschisă</td><td>Segway Navimow i105E</td><td>4.290 lei</td><td>Cel mai simplu de instalat, până la 500 m²</td></tr>
<tr><td>Curte cu pantă, până la 600 m²</td><td>Segway Navimow i206 AWD</td><td>4.790 lei</td><td>Tracțiune integrală, pante de 45%</td></tr>
<tr><td>Mulți copaci, umbră</td><td>Segway Navimow i210 LiDAR E</td><td>5.999 lei</td><td>LiDAR: nu depinde de semnalul satelit</td></tr>
<tr><td>Pante mari, teren dificil</td><td>Mammotion Luba mini 2 AWD 1000</td><td>7.649 lei</td><td>Pante de până la 80%</td></tr>
<tr><td>Suprafețe de 2.000–5.000 m²</td><td>Segway Navimow X450E</td><td>~16.490 lei</td><td>Tăiere de 43 cm, AWD, pante de 84%</td></tr></table></div>

<h2>Cel mai bun pentru buget mic: Ecovacs GOAT O600 RTK</h2>
<p>Dacă ai o curte plană de câteva sute de metri pătrați și vrei să scapi de fir fără să cheltui mult, GOAT O600 RTK este alegerea rațională. Producătorul îl recomandă pentru gazon de până la 600 m², are navigare RTK cu cameră pentru obstacole și urcă pante de până la 45% (24°). Compromisul: aplicația și precizia la margini nu sunt la nivelul modelelor mai scumpe, iar sub copaci deși semnalul RTK poate slăbi.</p>

<h2>Cel mai bun pentru o curte mică și deschisă: Segway Navimow i105E</h2>
<p>i105E este robotul pe care îl recomandăm cel mai des pentru o curte obișnuită de casă, de până la 500 m², fără prea mulți copaci. Instalarea durează puțin, aplicația Navimow este printre cele mai clare, iar rețeaua de service prin magazinele mari este un avantaj în România. Limita lui este panta: urcă doar până la 30% (17°), iar la margini producătorul indică 10%. Dacă ai taluzuri, treci la i206 AWD.</p>

<h2>Cel mai bun pentru pante moderate: Segway Navimow i206 AWD</h2>
<p>Pentru 500 de lei în plus față de i105E primești tracțiune integrală și pante de până la 45% (24°), plus navigare RTK cu cameră AI. Este cel mai bun raport preț/teren dificil pentru curți de până la 600 m². Suprafața recomandată este ceva mai mare decât la i105E, iar roțile cu tracțiune se descurcă mai bine și pe iarbă udă.</p>

<h2>Cel mai bun pentru curți cu mulți copaci: Segway Navimow i210 LiDAR E</h2>
<p>Navigarea prin satelit are o slăbiciune: sub coroane dese sau lângă clădiri înalte, semnalul se pierde, iar robotul se oprește sau „sare” peste zone. i210 folosește un senzor LiDAR care vede în 3D spațiul din jur și nu depinde de cer. Taie pe 22 cm, e recomandat pentru până la 1.000 m² și urcă pante de 45%. Costă mai mult, dar într-o curte cu nuci, tei sau case înalte e diferența dintre un robot care funcționează și unul care te enervează.</p>

<h2>Cel mai bun pentru pante mari: Mammotion Luba mini 2 AWD 1000</h2>
<p>Mammotion a fost printre primii producători care au adus tracțiunea integrală la roboții de tuns, iar Luba mini 2 AWD urcă pante de până la 80%. Se orientează cu trei camere și NetRTK (RTK prin rețea, fără antenă proprie în multe zone) și este recomandat pentru până la 1.000 m². Este alegerea pentru curți în pantă abruptă, taluzuri și teren denivelat, unde modelele de 45% nu ajung.</p>

<h2>Cel mai bun pentru suprafețe mari: Segway Navimow X450E</h2>
<p>Pentru pensiuni, spații verzi de firmă sau proprietăți de 2.000–5.000 m², X450E are tăiere de 43 cm, tracțiune integrală și urcă pante de până la 84% (40°). Prețul este pe măsură. Sub 1.000 m² nu are sens: un i206 sau i210 face aceeași treabă pentru o treime din bani.</p>
{{PRODUCTS}}

<h2>Cum alegi în 3 minute</h2>
<ol><li><strong>Măsoară suprafața de iarbă</strong>, nu tot terenul. Aleile, terasa, casa și straturile de flori nu se pun la socoteală. Poți măsura pe Google Maps sau în aplicația producătorului.</li>
<li><strong>Alege un model cu 20–30% peste suprafața ta.</strong> Roboții lucrează mai bine când nu sunt la limita capacității, iar iarba crește mai repede primăvara.</li>
<li><strong>Verifică panta cea mai abruptă</strong> din curte (vezi <a href="/robot-tuns-iarba-panta.html">ghidul pentru pante</a>) și lasă o marjă, pentru că pe iarbă udă aderența scade.</li>
<li><strong>Uită-te în sus:</strong> dacă jumătate din curte stă sub copaci, ia în calcul LiDAR sau un model cu cameră și RTK prin rețea.</li></ol>
<p>Nu știi încă ce tehnologie ți se potrivește? Răspunde la câteva întrebări în <a href="/selector-robot-tuns-iarba.html">selectorul de robot</a> sau citește <a href="/robot-cu-fir-sau-fara-fir.html">diferența dintre robot cu fir și fără fir</a>.</p>
<p class="note">Surse: fișele producătorilor (Segway Navimow, Mammotion, Ecovacs), ofertele Hornbach România. Prețurile sunt din noiembrie 2026 și se pot schimba.</p>""" + NOTE,
    'faq': [
        ('Care este cel mai bun robot de tuns iarba pentru o curte de 500 m²?',
         'Pentru o curte plană și deschisă, Segway Navimow i105E. Dacă ai pante de peste 30% sau iarbă care rămâne des udă, Navimow i206 AWD, care are tracțiune integrală și urcă 45%.'),
        ('Merită un robot fără fir de perimetru?',
         'Pentru majoritatea curților, da: instalarea durează minute în loc de o zi, iar zonele se modifică din aplicație. Excepția sunt curțile cu mulți copaci deși, unde un model cu LiDAR sau unul clasic cu fir poate fi mai sigur.'),
        ('Cât costă un robot de tuns iarba bun în 2026?',
         'În România, modelele fără fir pentru curți mici pornesc de la aproximativ 3.700–4.300 de lei. Pentru pante și curți cu copaci ai nevoie de 4.800–7.700 de lei, iar pentru suprafețe de peste 2.000 m² de peste 15.000 de lei.'),
    ],
},
{
    'slug': 'robot-tuns-iarba-panta',
    'date': '2026-11-26',
    'date_ro': '26 noiembrie 2026',
    'title': 'Robot de tuns iarba pentru pantă: cât urcă fiecare model',
    'kind': 'article',
    'short': 'Robot pentru pantă',
    'desc': 'Ce robot de tuns iarba urcă pante de 30%, 45% sau 80%: cum măsori panta curții, diferența dintre procente și grade și ce modele cu tracțiune integrală merită.',
    'h1': 'Robot de tuns iarba pentru pantă: cât urcă fiecare model',
    'lead': 'Cum măsori panta din curte, ce înseamnă 45% în grade și ce roboți se descurcă pe taluzuri.',
    'body': """<p>Panta este motivul numărul unu pentru care un robot de tuns iarba ajunge înapoi la magazin. În broșură scrie „urcă pante de 45%”, în curte robotul patinează pe taluz, se blochează sau refuză să intre în zona din spatele casei. De cele mai multe ori nu e vina robotului, ci a unei confuzii între procente și grade, plus faptul că valoarea maximă e măsurată în condiții ideale.</p>

<h2>Procente și grade: nu sunt același lucru</h2>
<p>Producătorii dau panta în procente. 45% <strong>nu</strong> înseamnă 45 de grade. Procentul arată câți centimetri urcă terenul la fiecare metru parcurs pe orizontală: 45% înseamnă 45 cm la 1 metru, adică aproximativ 24°. O pantă de 100% are 45°.</p>
<div class="tw"><table class="t"><tr><th>Pantă în procente</th><th>În grade (aprox.)</th><th>Cum arată</th></tr>
<tr><td>10%</td><td>~6°</td><td>abia se simte, ca o rampă de acces</td></tr>
<tr><td>30%</td><td>~17°</td><td>pantă vizibilă, urci cu efort</td></tr>
<tr><td>45%</td><td>~24°</td><td>taluz serios, greu de tuns cu mașina clasică</td></tr>
<tr><td>80–84%</td><td>~39–40°</td><td>foarte abrupt, aproape de limita pe care o urci în picioare</td></tr></table></div>

<h2>Cum măsori panta din curte</h2>
<ol><li><strong>Cu telefonul:</strong> multe telefoane au o funcție de nivel (pe iPhone, în aplicația Măsurători; pe Android, aplicații gratuite de tip „nivelă”). Așază telefonul pe o scândură dreaptă de 1–2 m pusă pe pantă și citește unghiul în grade.</li>
<li><strong>Cu o riglă și o sfoară:</strong> întinde o sfoară orizontal (cu o nivelă cu bulă) 1 metru de la punctul de sus și măsoară cât coboară terenul până la ea. 30 cm = 30%.</li>
<li><strong>Măsoară în zona cea mai abruptă</strong>, nu în medie. Robotul se blochează în cel mai rău punct.</li></ol>

<h2>Cât urcă modelele pe care le recomandăm</h2>
<div class="tw"><table class="t"><tr><th>Model</th><th>Pantă maximă</th><th>Tracțiune</th><th>Preț orientativ</th></tr>
<tr><td>Segway Navimow i105E</td><td>30% (17°)</td><td>față</td><td>4.290 lei</td></tr>
<tr><td>Ecovacs GOAT O600 RTK</td><td>45% (24°)</td><td>fără AWD</td><td>~3.690 lei</td></tr>
<tr><td>Segway Navimow i206 AWD</td><td>45% (24°)</td><td>integrală</td><td>4.790 lei</td></tr>
<tr><td>Segway Navimow i210 LiDAR E</td><td>45% (24°)</td><td>fără AWD</td><td>5.999 lei</td></tr>
<tr><td>Mammotion Luba mini 2 AWD 1000</td><td>80% (~39°)</td><td>integrală</td><td>7.649 lei</td></tr>
<tr><td>Segway Navimow X450E</td><td>84% (40°)</td><td>integrală</td><td>~16.490 lei</td></tr></table></div>
<p>Atenție la a doua cifră din fișele tehnice: <strong>panta la margine</strong> (la perimetrul zonei) este de obicei mult mai mică decât panta maximă. La i105E, de exemplu, producătorul indică 30% în interiorul zonei și doar 10% la margine. Dacă marginea curții tale este chiar pe taluz, contează a doua valoare, pentru că acolo robotul trebuie să întoarcă.</p>
{{CARDS:segway-navimow-i206-awd,mammotion-luba-mini-2-awd-1000,segway-navimow-x450e}}

<h2>De ce tracțiunea integrală face diferența</h2>
<p>Un robot cu tracțiune doar pe două roți se bazează pe greutatea pusă pe acele roți. Pe pantă, greutatea se mută, roțile patinează și rup gazonul. Modelele <strong>AWD</strong> (tracțiune integrală) împart forța pe toate roțile și, la cele mai bune, o ajustează electronic în timp real, ca la o mașină. Rezultatul: urcă mai mult, nu sapă gazonul la întoarceri și se descurcă mai bine pe iarbă udă.</p>

<h2>Iarbă udă, margine de siguranță</h2>
<p>Valorile maxime sunt măsurate pe iarbă uscată, tunsă, în condiții de laborator. Dimineața cu rouă sau după ploaie, aderența scade simțitor. Regula noastră: alege un robot care urcă cu cel puțin <strong>10 puncte procentuale</strong> mai mult decât panta cea mai abruptă din curte. Pentru un taluz de 35%, un model de 45% e la limită; unul de 80% lucrează relaxat.</p>

<h2>Ce faci dacă ai o zonă prea abruptă</h2>
<ul><li><strong>Exclude-o din hartă</strong> și tunde-o manual de câteva ori pe sezon, cu o motocositoare.</li>
<li><strong>Transform-o în strat de plante tapisante</strong> sau flori: un taluz abrupt rareori arată bine tuns oricum.</li>
<li><strong>Creează un traseu în diagonală:</strong> unii roboți pot fi ghidați să urce pe o potecă în zig-zag, mai puțin abruptă decât panta directă.</li></ul>
<p>Pentru alegerea completă, pe suprafață și obstacole, vezi <a href="/cel-mai-bun-robot-tuns-iarba-2026.html">cel mai bun robot de tuns iarba în 2026</a> sau folosește <a href="/selector-robot-tuns-iarba.html">selectorul</a>.</p>
<p class="note">Surse: fișele tehnice Segway Navimow (seriile i și X4), Mammotion, Ecovacs; ofertele Hornbach România. Pantele sunt valorile maxime declarate de producători.</p>""" + NOTE,
    'faq': [
        ('Ce înseamnă pantă de 45% la un robot de tuns iarba?',
         'Terenul urcă 45 cm la fiecare metru orizontal, adică aproximativ 24°. Nu înseamnă 45 de grade: 45° ar fi o pantă de 100%.'),
        ('Ce robot de tuns iarba urcă cele mai mari pante?',
         'Dintre modelele recomandate de noi, Segway Navimow X450E (84%) și Mammotion Luba mini 2 AWD (80%), ambele cu tracțiune integrală. Pentru pante moderate, de până la 35%, Navimow i206 AWD este varianta mai accesibilă.'),
        ('Merge un robot obișnuit pe o curte în pantă?',
         'Pe pante de până la 15–20%, da, aproape orice model. Peste 30% ai nevoie de un robot care declară explicit 45% sau mai mult și, ideal, de tracțiune integrală.'),
    ],
},
{
    'slug': 'navimow-vs-mammotion',
    'date': '2026-11-26',
    'date_ro': '26 noiembrie 2026',
    'title': 'Segway Navimow vs Mammotion: ce robot alegi în 2026',
    'kind': 'article',
    'short': 'Navimow vs Mammotion',
    'desc': 'Segway Navimow sau Mammotion? Comparăm i206 AWD și i210 LiDAR cu Luba mini 2 AWD: navigare, pante, suprafață, preț în România și pentru ce curte e fiecare.',
    'h1': 'Segway Navimow vs Mammotion: ce robot de tuns iarba alegi',
    'lead': 'Cele două mărci care domină roboții fără fir, comparate pe ce contează: navigare, pante, preț și service.',
    'body': """<p>Dacă cauți un robot de tuns iarba fără fir de perimetru, ajungi aproape sigur la două nume: <strong>Segway Navimow</strong> și <strong>Mammotion</strong>. Ambele sunt mărci chinezești specializate, ambele au renunțat la firul îngropat și ambele se vând în România, inclusiv la Hornbach. Diferențele sunt însă reale și contează în funcție de curtea ta.</p>

<h2>Pe scurt</h2>
<ul><li><strong>Alege Navimow</strong> dacă ai o curte obișnuită, cu pante moderate (până la ~35%), și vrei cel mai bun raport preț/calitate, o aplicație foarte simplă și o gamă largă de modele.</li>
<li><strong>Alege Mammotion</strong> dacă ai pante mari, taluzuri sau teren denivelat, unde tracțiunea integrală puternică face diferența.</li></ul>

<h2>Modelele comparate</h2>
<div class="tw"><table class="t"><tr><th></th><th>Navimow i206 AWD</th><th>Navimow i210 LiDAR E</th><th>Mammotion Luba mini 2 AWD 1000</th></tr>
<tr><td>Suprafață recomandată</td><td>600 m²</td><td>1.000 m²</td><td>1.000 m²</td></tr>
<tr><td>Navigare</td><td>RTK + cameră AI</td><td>LiDAR + cameră</td><td>3 camere + NetRTK</td></tr>
<tr><td>Pantă maximă</td><td>45%</td><td>45%</td><td>80%</td></tr>
<tr><td>Tracțiune</td><td>integrală</td><td>fără AWD</td><td>integrală</td></tr>
<tr><td>Lățime de tăiere</td><td>18 cm</td><td>22 cm</td><td>20 cm</td></tr>
<tr><td>Preț orientativ în România</td><td>4.790 lei</td><td>5.999 lei</td><td>7.649 lei</td></tr></table></div>
{{CARDS:segway-navimow-i206-awd,segway-navimow-i210-lidar,mammotion-luba-mini-2-awd-1000}}

<h2>Navigare: satelit, camere sau LiDAR</h2>
<p>Navimow a construit sistemul EFLS, care combină poziționarea prin satelit RTK cu o cameră AI. Funcționează excelent în curți deschise, dar ca orice sistem bazat pe satelit poate avea probleme sub copaci deși. Pentru asemenea curți, Navimow are seria cu <strong>LiDAR</strong> (i210), care scanează spațiul în 3D și nu depinde de cer.</p>
<p>Mammotion merge pe varianta „vedere + rețea”: Luba mini 2 AWD folosește trei camere și NetRTK, adică primește corecțiile RTK prin internet, de la o rețea de stații de referință, în loc de o antenă pusă în curte. Producătorul spune că sistemul rămâne precis sub copaci și streașini. În practică, ambele abordări funcționează bine în majoritatea curților; diferențele apar la extreme (umbră densă, clădiri foarte înalte).</p>

<h2>Pante: aici Mammotion câștigă clar</h2>
<p>Mammotion a fost printre pionierii tracțiunii integrale la roboții de tuns, iar Luba mini 2 AWD urcă până la 80%. Navimow i206 AWD și i210 se opresc la 45%. Pentru o curte plană sau cu pante blânde, diferența nu contează. Pentru un taluz de 50–60%, Navimow din seria i nu e o opțiune; ar trebui să urci la seria X4 (X450E, 84%), care costă de două ori mai mult.</p>

<h2>Preț și raport calitate/preț</h2>
<p>Navimow este mai ieftin la aceeași suprafață: i206 AWD costă cu aproape 3.000 de lei mai puțin decât Luba mini 2 AWD, iar i210 LiDAR acoperă tot 1.000 m² pentru aproximativ 1.650 de lei mai puțin. Dacă nu ai nevoie de pantele de 80%, Navimow îți lasă bani pentru garaj, montaj sau o rezervă de lame.</p>

<h2>Aplicație, instalare și service</h2>
<p>Ambele mărci au aplicații în care desenezi zonele, setezi programul și vezi robotul în timp real. Navimow are reputația celei mai simple aplicații pentru începători; Mammotion oferă mai multe setări avansate (modele de tuns, zone, viteze), apreciate de cei care vor control. Pentru service și garanție, contează mult de unde cumperi: un magazin mare din România (Hornbach, eMAG, Altex) rezolvă returul și garanția local, ceea ce e mai important decât marca în sine.</p>

<h2>Verdictul nostru</h2>
<ul><li><strong>Curte plană sau cu pante blânde, până la 600 m²:</strong> Navimow i206 AWD.</li>
<li><strong>Curte de până la 1.000 m² cu mulți copaci:</strong> Navimow i210 LiDAR E.</li>
<li><strong>Curte în pantă abruptă, taluzuri, teren denivelat:</strong> Mammotion Luba mini 2 AWD.</li></ul>
<p>Pentru toate categoriile, vezi <a href="/cel-mai-bun-robot-tuns-iarba-2026.html">cel mai bun robot de tuns iarba în 2026</a>; pentru pante, <a href="/robot-tuns-iarba-panta.html">ghidul complet</a>. Poți compara orice trei modele față în față în <a href="/#compara">comparatorul de pe prima pagină</a>.</p>
<p class="note">Surse: fișele producătorilor Segway Navimow și Mammotion, ofertele Hornbach România (noiembrie 2026).</p>""" + NOTE,
    'faq': [
        ('Ce e mai bun, Navimow sau Mammotion?',
         'Depinde de curte. Navimow oferă un raport preț/calitate mai bun și o aplicație foarte simplă pentru curți plane sau cu pante moderate. Mammotion este mai bun pe pante mari, unde Luba mini 2 AWD urcă până la 80%.'),
        ('Au nevoie de antenă RTK în curte?',
         'Navimow i206 combină RTK cu o cameră AI; verifică în fișa modelului dacă vine cu antenă proprie. i210 se bazează pe LiDAR. Mammotion Luba mini 2 AWD folosește NetRTK, adică primește corecțiile prin internet, fără antenă proprie, acolo unde rețeaua este disponibilă.'),
        ('Care e mai silențios?',
         'Ambele mărci produc roboți silențioși, mult sub o mașină de tuns cu motor; pentru seria i2, Navimow declară în jur de 59 dB(A). Valoarea exactă pentru fiecare model este în fișa tehnică a producătorului.'),
    ],
},
]


# --- 2 dic 2026: model RoboAsig: caseta de oferta sus duce la unealta site-ului
import site_robotgazon as _s_top
_s_top.SITE['top_offer'] = {'text': '<b>Ce robot ți se potrivește?</b> Suprafață, pantă, obstacole: recomandarea în 6 întrebări.', 'href': '/selector-robot-tuns-iarba.html', 'btn': 'Află ce robot îți trebuie'}


# --- 4 dic 2026: linkuri de afiliere Profitshare (site aprobat 4 dic) + fotografii de produs de la magazin
import site_robotgazon_p as _p_aff
_AFF = {
    'ecovacs-goat-o600-rtk': {'price': '2.999 lei', 'price_ron': 2999, 'old': '~3.690 lei', 'link': 'https://l.profitshare.ro/l/17828756', 'link_label': 'Vezi oferta la Dwyn', 'store': 'pagina produsului la Dwyn.ro', 'price_note': 'Preț văzut la Dwyn.ro pe 4 decembrie 2026. Verifică prețul actual.', 'img': 'https://www.dwyn.ro/images/products/img_202606122129/453361/full/ecovacs-robot-de-tuns-iarba-ecovacs-goat-o600-rtk-600-m-navigatie-rtk-latime-taiere-19-cm-acumulator-2500-mah-gri-1478071.jpg', 'img_credit': 'Foto: Dwyn.ro'},
    'segway-navimow-x450e': {'price': '16.915 lei', 'price_ron': 16915, 'old': '~16.490 lei', 'link': 'https://l.profitshare.ro/l/17828762', 'link_label': 'Vezi oferta la Dwyn', 'store': 'pagina produsului la Dwyn.ro', 'price_note': 'Preț văzut la Dwyn.ro pe 4 decembrie 2026. Verifică prețul actual.', 'img': 'https://www.dwyn.ro/images/products/img_202512311121/407821/full/navimow-by-segway-grass-mower-robot-x450e-aa12-06-03-0008-segway-navimow-1295188.jpg', 'img_credit': 'Foto: Dwyn.ro'},
}
for _x in _p_aff.PRODUCTS:
    _u = _AFF.get(_x['slug'])
    if not _u:
        continue
    for _k in ('price', 'price_ron', 'link', 'link_label', 'store', 'price_note'):
        _x[_k] = _u[_k]
    if _u['img']:
        _x['img'], _x['img_credit'] = _u['img'], _u['img_credit']
    _x['meta'] = _x.get('meta', '').replace(_u['old'], _u['price'].split(' (')[0])


# --- 4 dic 2026: portada escaparate (build.py showcase) cu 3 roboți
import site_robotgazon as _s_show
_SVG = """<svg class="xh-svg" viewBox="0 0 900 420" role="img" aria-label="Animație: un robot de tuns iarba lasă dungi pe gazon">
<defs><linearGradient id="xsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d3b2a" stop-opacity="0"/><stop offset="1" stop-color="#1d3b2a" stop-opacity=".6"/></linearGradient>
<clipPath id="xlawn"><path d="M60 250 L840 250 L900 410 L0 410z"/></clipPath></defs>
<circle cx="760" cy="80" r="34" fill="#ffd36b" opacity=".9"/>
<path d="M120 250V170l70-50 70 50v80z" fill="#2a3a30"/><rect x="170" y="200" width="40" height="50" fill="#1a241e"/>
<g fill="#2e5a3a"><circle cx="330" cy="200" r="38"/><circle cx="370" cy="215" r="30"/><rect x="345" y="220" width="8" height="30" fill="#3b2a1a"/></g>
<path d="M60 250 L840 250 L900 410 L0 410z" fill="#2f8f4e"/>
<g clip-path="url(#xlawn)"><rect class="xm-s1" x="0" y="250" width="900" height="40" fill="#3fae62"/><rect class="xm-s2" x="0" y="330" width="900" height="40" fill="#3fae62"/></g>
<path d="M60 250 L840 250" stroke="#1f6b39" stroke-width="3"/>
<g class="xm-bot"><ellipse cx="0" cy="22" rx="46" ry="8" fill="#000" opacity=".25"/><path d="M-44 14 Q-40 -10 0 -12 Q40 -10 44 14z" fill="#f2f4f7"/><rect x="-44" y="10" width="88" height="10" rx="5" fill="#1f2a33"/>
<circle cx="-30" cy="20" r="8" fill="#111"/><circle cx="30" cy="20" r="8" fill="#111"/><rect x="-6" y="-26" width="12" height="16" rx="3" fill="#1f2a33"/><circle class="xm-led" cx="0" cy="-28" r="3"/></g>
<text class="xm-cap" x="450" y="140" text-anchor="middle">fără fir de perimetru</text>
</svg>"""
_s_show.SITE['showcase'] = {
    'acc': '#1b9a52', 'glow': '#7be3a1', 'hero_bg': '#1d3b2a',
    'eyebrow': 'Roboți de tuns iarba 2026', 'h1': 'Gazonul se tunde singur. Tu doar te uiți.',
    'sub': 'Fără fir îngropat în curte. Trei roboți, pentru curți mici, medii și mari.',
    'cta1': ('Vezi cei 3 roboți', '#gama'), 'cta2': ('Ce robot îți trebuie?', '/selector-robot-tuns-iarba.html'),
    'svg': _SVG,
    'css': """.xm-bot{animation:xmb 10s ease-in-out infinite}.xm-s1{transform-origin:0 0;animation:xms1 10s ease-in-out infinite}.xm-s2{transform-origin:900px 0;animation:xms2 10s ease-in-out infinite}
.xm-led{fill:#7be3a1;animation:xml 1.2s infinite}.xm-cap{font:600 22px Inter,system-ui,sans-serif;fill:#a1a1a6;opacity:0;animation:xmc 10s infinite}
@keyframes xmb{0%{transform:translate(40px,262px)}45%{transform:translate(860px,262px)}50%{transform:translate(860px,345px)}95%{transform:translate(40px,345px)}100%{transform:translate(40px,262px)}}
@keyframes xms1{0%{transform:scaleX(0)}45%,95%{transform:scaleX(1)}100%{transform:scaleX(0)}}@keyframes xms2{0%,50%{transform:scaleX(0)}95%{transform:scaleX(1)}100%{transform:scaleX(0)}}
@keyframes xml{50%{opacity:.2}}@keyframes xmc{0%,10%{opacity:0}20%,85%{opacity:1}100%{opacity:0}}""",
    'nav': [('#galerie', 'Pe scurt'), ('#cifre', 'În cifre'), ('#gama', 'Cei 3 roboți'), ('#fata-in-fata', 'Față în față'), ('#situatii', 'Ghiduri'), ('#compara', 'Comparator')],
    'gallery_h': 'Pe scurt.', 'gallery_p': 'Alege după mărimea curții. Glisează.',
    'gallery': [('ecovacs-goat-o600-rtk', '2.999 lei.', 'Cel mai ieftin robot fără fir de perimetru.'),
                ('segway-navimow-i105e', '500 m².', 'Cel mai simplu mod de a renunța la fir.'),
                ('segway-navimow-x450e', '5.000 m².', 'Pentru curți mari și pensiuni.')],
    'stats_h': 'În cifre.', 'stats_p': 'Ce primești, pe scurt.',
    'stats': [('0', 'm', 'cablu de perimetru', 'navigare RTK, fără fir îngropat'), ('600', 'm²', 'Ecovacs GOAT O600 RTK', 'curți mici, sub 3.000 lei'),
              ('500', 'm²', 'Segway Navimow i105E', 'lățime de tăiere 18 cm'), ('5000', 'm²', 'Segway Navimow X450E', 'lățime de tăiere 43 cm')],
    'stats_note': 'Suprafețele sunt cele recomandate de producători, pentru curți fără obstacole mari. Cu pante, copaci și multe colțuri, alege un model cu o treaptă peste.',
    'stats_cta': ('Află ce robot îți trebuie', '/selector-robot-tuns-iarba.html'),
    'line_h': 'Cei 3 roboți.', 'line_p': 'Am păstrat doar ce merită: câte unul pentru fiecare mărime de curte.',
    'line': [('ecovacs-goat-o600-rtk', '600 m²'), ('segway-navimow-i105e', '500 m²'), ('segway-navimow-x450e', '5.000 m²')],
    'cmp_h': 'Cel mai ieftin sau cel mai cunoscut?', 'cmp_p': 'Doi roboți fără fir pentru curți mici, față în față.',
    'cmp': [('ecovacs-goat-o600-rtk', [('Suprafață', '~600 m²'), ('Navigare', 'RTK'), ('Fir perimetral', 'nu'), ('Tracțiune', 'pe două roți'), ('Preț', '2.999 lei')]),
            ('segway-navimow-i105e', [('Suprafață', '500 m²'), ('Navigare', 'RTK + AI'), ('Fir perimetral', 'nu'), ('Lățime tăiere', '18 cm'), ('Preț', '4.290 lei')])],
    'sit_h': 'Înainte să cumperi.', 'sit_p': 'Ghidurile care răspund la întrebările reale.',
    'sit': [('/robot-cu-fir-sau-fara-fir.html', '📡', 'Cu fir sau fără fir?', 'Ce câștigi cu RTK și ce pierzi.', '#1b5e3a', '#0a2416'),
            ('/robot-tuns-iarba-panta.html', '⛰️', 'Robot pentru pantă', 'Cât de abruptă poate fi curtea.', '#5a4a1b', '#211b08'),
            ('/cat-costa-robot-tuns-iarba.html', '💰', 'Cât costă un robot', 'Prețuri reale și costuri ascunse.', '#1f3a5f', '#0b1622'),
            ('/robot-tuns-iarba-iarna.html', '❄️', 'Robotul iarna', 'Cum îl păstrezi până în primăvară.', '#3d3d45', '#121216')],
}

# --- 4 dic 2026 (3): video real în erou + i105E fără fundal (imagine oficială Segway Navimow)
_s_show.SITE['showcase']['video'] = {'src': '/media/robot-hero.mp4', 'poster': '/media/robot-hero.jpg', 'credit': 'Video: Pixabay'}
for _x in _p_aff.PRODUCTS:
    if _x['slug'] == 'segway-navimow-i105e':
        _x['img'], _x['img_credit'] = 'https://navimow.segway.com/cdn/shop/files/i105-square-right.png?v=1768186716', 'Foto: Segway Navimow'

# --- 17 dic 2026: 2 articole de cumpărare (Search Console: „roboti gazon”, „robot de tuns iarba”, „robot de taiat iarba”)
_MICA_BODY = """<p>Cele mai multe curți din România au între 200 și 600 m² de gazon. Pentru ele nu are rost un robot de 1.000 m² sau unul profesional: plătești pentru o baterie și o suprafață pe care nu le folosești. Iată ce alegi dacă ai o curte mică.</p>
<div class="box info"><b>Pe scurt:</b> curte plană și deschisă: <a href="/ecovacs-goat-o600-rtk.html">Ecovacs GOAT O600 RTK</a> (cel mai mic buget) sau <a href="/segway-navimow-i105e.html">Segway Navimow i105E</a>. Curte cu pantă sau borduri: <a href="/segway-navimow-i206-awd.html">Navimow i206 AWD</a>. Toate trei merg fără fir de perimetru.</div>

<h2>Cele 3 modele potrivite pentru o curte mică</h2>
<div class="tw"><table class="t"><tr><th>Model</th><th>Suprafață</th><th>Tracțiune</th><th>Navigație</th><th class="n">Preț văzut</th></tr>
<tr><td><a href="/ecovacs-goat-o600-rtk.html">Ecovacs GOAT O600 RTK</a></td><td>~600 m²</td><td>2 roți</td><td>RTK</td><td class="n">2.999 lei (Dwyn.ro, 4 dec. 2026)</td></tr>
<tr><td><a href="/segway-navimow-i105e.html">Segway Navimow i105E</a></td><td>până la 500 m²</td><td>2 roți</td><td>GPS-RTK + cartografiere AI</td><td class="n">4.290 lei (Hornbach, nov. 2026)</td></tr>
<tr><td><a href="/segway-navimow-i206-awd.html">Segway Navimow i206 AWD</a></td><td>până la 600 m²</td><td>integrală (AWD)</td><td>GPS-RTK + Vision AI</td><td class="n">4.790 lei (Hornbach, nov. 2026)</td></tr></table></div>
<p class="note">Prețuri cu TVA, văzute la datele indicate. Se schimbă des, mai ales primăvara; verifică prețul actual în magazin.</p>

<h2>Cum alegi în 3 întrebări</h2>
<ol><li><strong>Curtea e plană?</strong> Dacă da, un model cu 2 roți motrice e suficient. Dacă ai pantă, taluz sau borduri de urcat, ia tracțiune integrală (i206 AWD). Detalii în <a href="/robot-tuns-iarba-panta.html">ghidul pentru pantă</a>.</li>
<li><strong>Vezi cerul din toată curtea?</strong> Modelele RTK au nevoie de semnal GPS bun. Copacii deși, casele înalte sau streșinile mari lângă gazon pot face robotul să se rătăcească. În curțile foarte umbrite, un model cu LiDAR (Navimow i210) se descurcă mai bine.</li>
<li><strong>Cât buget ai?</strong> Sub 3.000 de lei: GOAT O600. În jur de 4.300 de lei: i105E, cu aplicația și ecosistemul Segway. Cu 500 de lei în plus primești tracțiune integrală (i206 AWD).</li></ol>

<h2>Nu cumpăra mai mult decât îți trebuie</h2>
<p>Suprafața din fișa tehnică e un maxim. Un robot de 500 m² pe o curte de 450 m² lucrează aproape tot timpul; unul de 600 m² are rezervă. Dar un robot de 1.000 m² pe 300 m² înseamnă doar bani dați pe o baterie mai mare. Regula simplă: alege un model cu 20–30% peste suprafața ta reală de gazon, nu peste suprafața terenului.</p>

<h2>Ce mai trebuie să știi</h2>
<ul><li><strong>Marginile.</strong> Cu 18 cm lățime de tăiere, robotul nu ajunge perfect lângă garduri și ziduri. Vei folosi în continuare trimmerul, dar mult mai rar.</li>
<li><strong>Stația de încărcare.</strong> Pune-o într-un loc ferit, cu priză aproape și cu vedere spre cer pentru antena RTK.</li>
<li><strong>Iarna.</strong> Robotul se depozitează în interior; vezi <a href="/robot-tuns-iarba-iarna.html">cum îl păstrezi până în primăvară</a>.</li>
<li><strong>Când cumperi.</strong> Reducerile la modelele din anul anterior apar de obicei toamna și iarna; modelele noi vin primăvara.</li></ul>
<p>Nu ești sigur? Răspunde la 6 întrebări în <a href="/selector-robot-tuns-iarba.html">selectorul de robot</a> sau vezi <a href="/cat-costa-robot-tuns-iarba.html">toate prețurile</a>.</p>"""

_MICA_FAQ = [
    ('Ce robot de tuns iarba e bun pentru o curte de 300–500 m²?',
     'Pentru o curte plană și deschisă: Ecovacs GOAT O600 RTK (cel mai mic preț) sau Segway Navimow i105E. Dacă ai pantă sau borduri, Navimow i206 AWD, cu tracțiune integrală. Toate trei merg fără fir de perimetru.'),
    ('Care e cel mai ieftin robot fără fir de perimetru?',
     'Dintre modelele pe care le urmărim, Ecovacs GOAT O600 RTK, văzut la 2.999 lei pe Dwyn.ro pe 4 decembrie 2026, pentru circa 600 m².'),
    ('Merge un robot RTK într-o curte cu mulți copaci?',
     'Poate avea probleme: modelele RTK au nevoie de vedere bună spre cer. Într-o curte foarte umbrită, un model cu LiDAR sau cu camere se descurcă mai bine.'),
]

_MERITA_BODY = """<p>Un robot de tuns iarba costă cât o mașină de tuns bună plus încă pe atât. Merită? Depinde mai ales de cât de mult îți prețuiești timpul. Am făcut calculul pe 5 ani pentru o curte obișnuită de 500 m².</p>
<div class="box info"><b>Pe scurt:</b> la un robot de ~4.300 de lei folosit 5 ani, plătești în jur de 860 de lei pe an. Dacă tunsul îți ia o oră pe săptămână din martie până în octombrie, asta înseamnă circa 30 de ore câștigate pe an, adică aproximativ 29 de lei pe oră de timp liber.</div>

<h2>Calculul pe 5 ani</h2>
<div class="tw"><table class="t"><tr><th>Element</th><th>Ipoteză</th><th class="n">Rezultat</th></tr>
<tr><td>Preț robot (Navimow i105E)</td><td>4.290 lei, Hornbach, nov. 2026</td><td class="n">4.290 lei</td></tr>
<tr><td>Durata de folosire</td><td>5 sezoane</td><td class="n">~858 lei / an</td></tr>
<tr><td>Timp de tuns manual</td><td>~1 oră / săptămână, ~30 de săptămâni pe an</td><td class="n">~30 ore / an</td></tr>
<tr><td>Cost pe oră câștigată</td><td>858 lei / 30 ore</td><td class="n">~29 lei / oră</td></tr>
<tr><td>Varianta cu GOAT O600 RTK</td><td>2.999 lei / 5 ani / 30 ore</td><td class="n">~20 lei / oră</td></tr></table></div>
<p class="note">Calcul ilustrativ cu ipotezele din tabel. Nu include mașina de tuns pe care n-o mai cumperi (sau pe care o vinzi), cuțitele de schimb, curentul și eventualele reparații. Pune propriile cifre: dacă tunsul îți ia două ore pe săptămână, costul pe oră se înjumătățește.</p>

<h2>Când merită</h2>
<ul><li>Ai <strong>peste 200–300 m² de gazon</strong> și îl tunzi des.</li>
<li>Vrei <strong>gazon tuns mereu</strong>, nu o dată la două săptămâni: robotul taie puțin și des, iar iarba tăiată mărunt rămâne pe sol ca îngrășământ (mulcire).</li>
<li>Pleci des de acasă sau ai o casă de vacanță: robotul lucrează singur, după program.</li>
<li>Vrei <strong>liniște</strong>: un robot face mult mai puțin zgomot decât o mașină cu motor pe benzină.</li></ul>

<h2>Când nu merită</h2>
<ul><li>Ai sub 100–150 m² de iarbă: o mașină de tuns electrică ieftină rezolvă treaba în câteva minute.</li>
<li>Curtea e plină de obstacole mici, jucării, unelte lăsate pe gazon, sau e foarte fragmentată.</li>
<li>Gazonul e foarte denivelat sau are pante mari și nu vrei să plătești pentru tracțiune integrală.</li>
<li>Nu ai unde ține stația de încărcare și robotul ferit de furt.</li></ul>

<h2>Costuri pe care le uiți</h2>
<ul><li><strong>Marginile:</strong> tot vei folosi trimmerul pe lângă garduri și ziduri.</li>
<li><strong>Cuțitele:</strong> se schimbă de câteva ori pe sezon; sunt ieftine, dar sunt un cost recurent.</li>
<li><strong>Iarna:</strong> robotul trebuie curățat și depozitat în interior; vezi <a href="/robot-tuns-iarba-iarna.html">cum îl pregătești</a>.</li></ul>
<p>Dacă ai decis că merită, vezi <a href="/robot-tuns-iarba-curte-mica.html">ce model alegi pentru o curte mică</a> sau <a href="/cel-mai-bun-robot-tuns-iarba-2026.html">clasamentul pe toate suprafețele</a>.</p>"""

_MERITA_FAQ = [
    ('Merită un robot de tuns iarba pentru 500 m²?',
     'Pentru mulți proprietari, da. La un robot de circa 4.300 de lei folosit 5 ani și o oră de tuns economisită pe săptămână, costul este de aproximativ 29 de lei pe oră de timp liber, plus avantajul unui gazon tuns mereu.'),
    ('Cât durează un robot de tuns iarba?',
     'Calculul nostru presupune 5 sezoane. Durata reală depinde de îngrijire, de depozitarea pe timpul iernii și de baterie.'),
    ('Mai am nevoie de mașină de tuns dacă iau robot?',
     'De regulă nu pentru suprafața principală. Pentru margini și colțuri vei folosi în continuare un trimmer.'),
]

PAGES.append({
    'slug': 'robot-tuns-iarba-curte-mica',
    'date': '2026-12-17',
    'date_ro': '17 decembrie 2026',
    'title': 'Robot de tuns iarba pentru curte mică (sub 600 m²) 2026',
    'kind': 'article',
    'short': 'Robot pentru curte mică',
    'desc': 'Ce robot de tuns iarba alegi pentru o curte de 200–600 m² în 2026: Ecovacs GOAT O600 RTK, Navimow i105E sau i206 AWD. Prețuri, pante, copaci și greșelile de evitat.',
    'h1': 'Robot de tuns iarba pentru o curte mică: ce alegi în 2026',
    'lead': 'Trei modele fără fir de perimetru, de la 2.999 de lei, și cum alegi între ele în trei întrebări.',
    'body': _MICA_BODY,
    'faq': _MICA_FAQ,
})
PAGES.append({
    'slug': 'merita-robot-tuns-iarba',
    'date': '2026-12-17',
    'date_ro': '17 decembrie 2026',
    'title': 'Merită un robot de tuns iarba? Calculul pe 5 ani',
    'kind': 'article',
    'short': 'Merită un robot?',
    'desc': 'Merită un robot de tuns iarba? Calcul pe 5 ani pentru o curte de 500 m²: cât costă pe an, câte ore câștigi, când merită și când e mai bună o mașină de tuns.',
    'h1': 'Merită un robot de tuns iarba? Calculul pe 5 ani',
    'lead': 'Cât plătești pe an, câte ore câștigi și în ce situații e mai bună o mașină de tuns clasică.',
    'body': _MERITA_BODY,
    'faq': _MERITA_FAQ,
})
_s_show.SITE['showcase']['sit'] = [('/robot-tuns-iarba-curte-mica.html', '🏡', 'Curte mică', 'Ce alegi sub 600 m².', '#2f6b3a', '#0f2414'),
                                   ('/merita-robot-tuns-iarba.html', '⏱️', 'Merită?', 'Calculul pe 5 ani.', '#1f3a5f', '#0b1622')] + [x for x in _s_show.SITE['showcase']['sit'] if x[0] not in ('/robot-tuns-iarba-curte-mica.html', '/merita-robot-tuns-iarba.html')][:2]

# --- 19 dic 2026: 2 pagini noi pe căutări exacte: GOAT O600 vs i105E + robot profesional
_VS_BODY = """<p>Ecovacs GOAT O600 RTK și Segway Navimow i105E sunt cei mai ieftini roboți de tuns fără fir de perimetru de pe piața din România. Amândoi sunt pentru curți de până la circa 600 m², amândoi se orientează prin RTK și camere cu AI. Diferențele sunt la preț, pante și înălțimea de tăiere.</p>
<div class="box info"><b>Pe scurt:</b> <b>GOAT O600 RTK</b> e mai ieftin (2.999 lei) și urcă pante mai mari (45%, față de 30%). <b>Navimow i105E</b> (4.290 lei) e mai ușor, vine de la marca cu cea mai mare experiență în roboții fără fir și se găsește la Hornbach. Pentru o curte plană, ambele fac treaba; dacă ai pantă, GOAT are avantaj.</div>

<h2>Specificații față în față</h2>
<div class="tw"><table class="t"><tr><th></th><th>Ecovacs GOAT O600 RTK</th><th>Segway Navimow i105E</th></tr>
<tr><td>Preț (decembrie 2026)</td><td>2.999 lei</td><td>4.290 lei</td></tr>
<tr><td>Suprafață</td><td>până la 600 m²</td><td>recomandat 500 m², maximum 600 m²</td></tr>
<tr><td>Lățime de tăiere</td><td>19 cm</td><td>18 cm</td></tr>
<tr><td>Înălțime de tăiere</td><td>30–80 mm</td><td>20–60 mm</td></tr>
<tr><td>Pantă maximă</td><td>45% (24°)</td><td>30% (17°)</td></tr>
<tr><td>Navigare</td><td>RTK multi-fusion + cameră AI</td><td>RTK + Vision AI</td></tr>
<tr><td>Acumulator</td><td>4.000 mAh</td><td>2,5 Ah</td></tr>
<tr><td>Greutate</td><td>14,7 kg</td><td>10,9 kg</td></tr>
<tr><td>Rezistență la apă</td><td>IPX6</td><td>IP66</td></tr>
<tr><td>Fir de perimetru</td><td>nu</td><td>nu</td></tr></table></div>
<p class="note">Specificații din fișele producătorilor (Ecovacs, Segway Navimow) și ale magazinelor. Prețurile se schimbă des; verifică în magazin.</p>

<h2>Unde câștigă GOAT O600 RTK</h2>
<ul><li><strong>Prețul.</strong> Cu circa 1.300 de lei mai puțin, e cel mai ieftin robot fără fir din oferta noastră.</li>
<li><strong>Pantele.</strong> 45% față de 30%: diferența contează dacă ai taluz, șanț sau o curte în pantă.</li>
<li><strong>Iarba înaltă.</strong> Taie până la 80 mm, util dacă vrei un gazon mai înalt vara.</li>
<li><strong>Treceri înguste.</strong> Producătorul declară că trece pe culoare de 0,7 m între zone.</li></ul>

<h2>Unde câștigă Navimow i105E</h2>
<ul><li><strong>Experiența mărcii.</strong> Segway Navimow a fost printre primii producători de roboți fără fir pentru curți obișnuite și are una dintre cele mai bune evaluări în teste pentru grădini mici.</li>
<li><strong>Greutatea.</strong> Aproape 4 kg mai ușor, mai ușor de mutat și de depozitat iarna.</li>
<li><strong>Disponibilitatea.</strong> Se găsește la Hornbach, cu service și piese prin rețeaua magazinului.</li>
<li><strong>Tunsul scurt.</strong> Coboară la 20 mm, dacă îți place gazonul foarte scurt.</li></ul>

<h2>Ce alegi</h2>
<div class="tw"><table class="t"><tr><th>Situația ta</th><th>Alegerea</th></tr>
<tr><td>Curte plană sub 500 m², buget strâns</td><td><a href="/ecovacs-goat-o600-rtk.html">GOAT O600 RTK</a></td></tr>
<tr><td>Curte cu pantă de 30–45%</td><td><a href="/ecovacs-goat-o600-rtk.html">GOAT O600 RTK</a> sau, pentru siguranță în plus, <a href="/segway-navimow-i206-awd.html">Navimow i206 AWD</a></td></tr>
<tr><td>Curte plană, vrei marca cu cel mai mult istoric</td><td><a href="/segway-navimow-i105e.html">Navimow i105E</a></td></tr>
<tr><td>Mulți copaci mari, semnal GPS slab</td><td>niciunul: uită-te la <a href="/segway-navimow-i210-lidar.html">Navimow i210 LiDAR</a></td></tr>
<tr><td>Peste 600 m²</td><td>niciunul: vezi <a href="/cel-mai-bun-robot-tuns-iarba-2026.html">cel mai bun robot de tuns iarba 2026</a></td></tr></table></div>
<p>Pentru alte curți mici, vezi și ghidul <a href="/robot-tuns-iarba-curte-mica.html">robot de tuns iarba pentru curte mică</a>.</p>"""

_VS_FAQ = [
    ('Care e mai bun: Ecovacs GOAT O600 RTK sau Navimow i105E?',
     'Depinde de curte. GOAT O600 RTK e mai ieftin (2.999 lei) și urcă pante de 45%. Navimow i105E (4.290 lei) e mai ușor și vine de la marca cu mai mult istoric în roboții fără fir. Pe o curte plană de sub 500 m², ambele fac treaba.'),
    ('Au nevoie de fir de perimetru?',
     'Nu. Ambele se orientează prin RTK și camere cu AI; zonele de tuns le desenezi din aplicație.'),
    ('Ce pantă urcă GOAT O600 RTK?',
     'Producătorul declară 45% (24°). Navimow i105E este declarat pentru 30% (17°).'),
]

_PRO_BODY = """<p>„Robot de tuns iarba profesional” poate însemna două lucruri: un robot pentru o proprietate mare (1.000–5.000 m²) sau unul folosit de firme, la hoteluri, parcuri și terenuri de sport. Mai jos ai ce îl deosebește de un robot de curte obișnuit și ce modele se găsesc în România în 2026.</p>
<div class="box info"><b>Pe scurt:</b> pentru o proprietate mare, „profesional” înseamnă lățime de tăiere mare, acumulator mare și tracțiune bună. În oferta noastră: <b>Segway Navimow X450E</b> (până la 5.000 m², 43 cm, 16.915 lei) și <b>Mammotion Luba mini 2 AWD</b> (1.000 m², pante de 80%, 7.649 lei). Roboții comerciali pentru terenuri de sport se vând prin dealeri și au prețuri la cerere.</div>

<h2>Ce face un robot „profesional”</h2>
<ul><li><strong>Lățime de tăiere mare.</strong> 40 cm sau mai mult, față de 18–22 cm la roboții de curte. Termină de două ori mai repede.</li>
<li><strong>Acumulator mare.</strong> 10–15 Ah sau mai mult, ca să acopere mii de metri pătrați pe zi.</li>
<li><strong>Navigare fără fir.</strong> Cu RTK, LiDAR sau camere: pe 5.000 m² nimeni nu mai vrea să îngroape cablu.</li>
<li><strong>Tracțiune integrală</strong> pentru pante, gazon umed și teren denivelat.</li>
<li><strong>Gestionare din aplicație.</strong> Mai multe zone, programe diferite, alerte și localizare antifurt.</li></ul>

<h2>Modele pentru suprafețe mari, în 2026</h2>
<div class="tw"><table class="t"><tr><th>Model</th><th>Suprafață</th><th>Lățime de tăiere</th><th>Punct forte</th><th>Preț</th></tr>
<tr><td><a href="/segway-navimow-x450e.html">Segway Navimow X450E</a></td><td>până la 5.000 m²</td><td>43 cm</td><td>acumulator de 15 Ah, GPS-RTK</td><td>16.915 lei</td></tr>
<tr><td><a href="/mammotion-luba-mini-2-awd-1000.html">Mammotion Luba mini 2 AWD 1000</a></td><td>până la 1.000 m²</td><td>20 cm</td><td>pante de până la 80%, AWD</td><td>7.649 lei</td></tr>
<tr><td><a href="/segway-navimow-i210-lidar.html">Segway Navimow i210 LiDAR</a></td><td>până la 1.000 m²</td><td>22 cm</td><td>LiDAR, merge sub copaci mari</td><td>5.999 lei</td></tr></table></div>
<p class="note">Prețuri din magazinele din România, decembrie 2026. Verifică prețul la zi înainte de cumpărare.</p>

<h2>Roboți comerciali (parcuri, hoteluri, terenuri de sport)</h2>
<p>Pentru zeci de mii de metri pătrați există roboți comerciali, gândiți pentru firme de întreținere și administratori de terenuri de sport (de exemplu, gama Husqvarna CEORA). Se vând prin dealeri, de obicei la pachet cu instalare și service, cu prețuri la cerere. Pentru o firmă care întreține mai multe proprietăți mici, de multe ori are mai mult sens o flotă de roboți de curte decât un singur robot comercial.</p>

<h2>Cum alegi</h2>
<ol><li><strong>Măsoară suprafața reală de gazon</strong>, fără casă, alei și straturi. Alege un robot declarat pentru cel puțin cu 20% mai mult.</li>
<li><strong>Verifică pantele.</strong> Peste 45%, ai nevoie de un model AWD, cum e Luba mini 2.</li>
<li><strong>Verifică semnalul.</strong> Cu mulți copaci mari sau clădiri înalte, alege un model cu LiDAR sau camere, nu doar RTK.</li>
<li><strong>Calculează costul pe an.</strong> Vezi <a href="/merita-robot-tuns-iarba.html">calculul pe 5 ani</a> și <a href="/cat-costa-robot-tuns-iarba.html">cât costă un robot</a>.</li></ol>
<p>Pentru toate modelele, vezi <a href="/cel-mai-bun-robot-tuns-iarba-2026.html">cel mai bun robot de tuns iarba 2026</a>, iar pentru pante, <a href="/robot-tuns-iarba-panta.html">robotul pentru teren în pantă</a>.</p>"""

_PRO_FAQ = [
    ('Ce robot de tuns iarba alegi pentru 5.000 m²?',
     'Din oferta noastră, Segway Navimow X450E: e declarat pentru până la 5.000 m², taie pe 43 cm și are acumulator de 15 Ah. Costa 16.915 lei în decembrie 2026.'),
    ('Ce robot urcă cele mai mari pante?',
     'Mammotion Luba mini 2 AWD 1000 este declarat pentru pante de până la 80%, datorită tracțiunii integrale.'),
    ('Există roboți de tuns iarba pentru terenuri de sport?',
     'Da, roboți comerciali precum gama Husqvarna CEORA, vânduți prin dealeri, cu instalare și service, la prețuri la cerere.'),
]

PAGES.append({
    'slug': 'ecovacs-goat-o600-rtk-vs-navimow-i105e',
    'date': '2026-12-19',
    'date_ro': '19 decembrie 2026',
    'title': 'Ecovacs GOAT O600 RTK vs Navimow i105E: care e mai bun?',
    'kind': 'article',
    'short': 'GOAT O600 vs i105E',
    'desc': 'Ecovacs GOAT O600 RTK (2.999 lei) sau Segway Navimow i105E (4.290 lei)? Comparație: pante, lățime și înălțime de tăiere, acumulator, greutate și ce alegi pentru curtea ta.',
    'h1': 'Ecovacs GOAT O600 RTK vs Segway Navimow i105E: ce alegi',
    'lead': 'Cei mai ieftini roboți fără fir de perimetru, față în față: specificații, diferențe și ce alegi pentru curtea ta.',
    'body': _VS_BODY,
    'faq': _VS_FAQ,
})
PAGES.append({
    'slug': 'robot-tuns-iarba-profesional',
    'date': '2026-12-19',
    'date_ro': '19 decembrie 2026',
    'title': 'Robot de tuns iarba profesional: modele pentru 1.000–5.000 m²',
    'kind': 'article',
    'short': 'Robot profesional',
    'desc': 'Robot de tuns iarba profesional în 2026: ce îl deosebește de unul de curte, modele pentru suprafețe mari (Navimow X450E, Luba mini 2 AWD), prețuri și cum alegi.',
    'h1': 'Robot de tuns iarba profesional: ce alegi pentru suprafețe mari',
    'lead': 'Lățime de tăiere, acumulator, tracțiune și navigare: ce contează pe 1.000–5.000 m² și ce modele se găsesc în România.',
    'body': _PRO_BODY,
    'faq': _PRO_FAQ,
})
_s_show.SITE['showcase']['sit'] = [('/ecovacs-goat-o600-rtk-vs-navimow-i105e.html', '⚖️', 'GOAT vs i105E', 'Cei mai ieftini fără fir.', '#2f6b3a', '#0f2414'),
                                   ('/robot-tuns-iarba-profesional.html', '🏟️', 'Profesional', 'Pentru 1.000–5.000 m².', '#1f3a5f', '#0b1622')] + _s_show.SITE['showcase']['sit'][:2]
