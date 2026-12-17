## [Datum] – [Kort titel på problemet]

**Vad gick fel:**
[Beskriv problemet konkret]
när spelaren vill försätts spela så loggades inte det, samma resultat visades.

**Varför:**
[Din analys av grundorsaken. Skriv den innan du frågar AI]
grund orskaden var att spelaren_hp och fienden_hp var satta utanför loopen, dett gjorde att deras vaärden resetades utan att sparas

**Hur jag löste det:**
[Vad du faktiskt gjorde]
genom att sätta in värdena i loopen 

**Vad jag skulle göra annorlunda:**
[Din reflektion – det viktigaste fältet]
ja, sätta in värdena från början

**AI (om du frågade):**
[Prompten, vad AI föreslog, vad du ändrade och vad AI missade]
--