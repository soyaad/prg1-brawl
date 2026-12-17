# Faserna

Du dokumenterar Brawl mot teknikutvecklingsprocessens sex faser, samma som vi gick igenom
tillsammans på Textäventyret. Skillnaden är att du nu gör det själv, och medan du jobbar. Skriv
datum vid det du fyller i. Det här är underlaget i teknik.

Några meningar per fas räcker. Ärliga svar är bättre än snygga: hoppade du över en fas, skriv det
och vad det ledde till.
asså jag hittade tyvärr inte detta frågorna förän nu, jag ska försöka att fylla ut de bra men det kommer inte finnas datum.
## Identifiera behov

Vem ska spela, och vad ska spelet klara? Vad gör att någon vill spela en gång till?
användaren vill bli den som ska "själa" julen och utamanar grinchen, spelet har tre olika endings och användaren har tillgång till att försätta, kolla resultat och avsluta spelet genom en meny loop.

## Undersöka

Titta på minst ett annat spel med turer, i en terminal, på mobilen eller ett brädspel. Vad tar du
med dig, och vad gör du inte likadant?
jag tar med mig från random randamizer spel då man inte vet vilken ending man får, jag har dock inte gjort som många av de spelen att istället för att bara få ett slut så får användaren se hur den får resultatet.

## Förslag

Hänvisa till din plan i planering.md. Vilken idé valde du bort, och varför?
i planeringen skrev jag om att användaren skulle vara en sorcer och att den skulla möta en varelse men det ändrades till juligare theme för ja, det är ju snart jul.,

## Konstruera

Hur växte spelet fram? Peka på några commits. Vilket kort tog längst tid?
spelet böjrade med bara en standra loop som inte var så speciell men för att utöka la jag till val menyn.

## Testa

Hur testade du att spelet fungerar? Vad hände när någon annan spelade det?
jag testade genom att lägga in koden i test.py, dä'r exprimenterade jag med koden utan att vara rädd att förlora den, jag lät Ellie spela för att kunna upptäcka användar errors som att spelaren skriver fel inmatning

## Revidera

Vad ändrade du efter att ha testat eller lärt dig något nytt? Skriv vad, när och varför.
jag fixade detta problem genom att använda choise.lower och en except value error loop för att få correct inmatning.
