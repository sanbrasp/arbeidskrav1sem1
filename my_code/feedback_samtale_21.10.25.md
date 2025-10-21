### Forberedelser til obligatorisk veiledningssamtale etter ferdig rettet arbeidskrav.
<br><br>
## Oppgave 3.1<br>
Importert library ipaddress for lettere prosessering av ip-adresseformat.<br>
Definerer så en funksjon som tar inn en ip-adresse som input,
sjekker at formatet er riktig, løfter exception ved value error,
og returnerer True om IP er valid eller FALSE om IP er feil.<br>
Kaller deretter funksjonen og inputter IP-adressen.

Dypere i materien:<br>
Definerer en variabel på utsiden av funksjon for brukerinput.<br>
Setter opp funksjonen og definerer variabelen med brukerinput som argument.<br>
Skriver inn en docstring som forklarer kort hva funksonen gjør.<br>
Setter opp en try-except-block for å fange opp ugyldig input.<br>
Definerer variabel ip som forsøker å konvertere ip_input (som er en string) til et ipadresse-objekt.<br>
Denne godtar både ipv4 og ipv6.<br>
Hvis IP er gyldig, printes en beskjed om at IP er gyldig, og svared lagres i "ip".<br>
Fanger opp ValueErrors, f.eks hvis string inneholder noe annet enn tall, eller går over grensen på 0-255.<br>
Returnerer False dersom ip er ugyldig og printer en melding som forteller bruker at den er ugyldig.<br>
Kaller deretter funksjonen med brukerinput som argument.

## Oppgave 3.2
Importerer datetime fra datetime for å håndtere datetime-objekter som
forenkler arbeidet med datoer.
<br><br>
Ber bruker om datoinput, gir også beskjed om hvilket format dette må ha.<br>
Ber bruker om datoinput 2, og gir beskjed om format.<br>
Inputs konverteres deretter til datetime-objekter med strptime.<br>
Formatet beskrives også i denne operasjonen.<br>
Det samme gjøres med input 2.<br>
%d, %m, %Y betyr at programmet forventer en dato av dette formatet:<br>
01/01/1900. Altså to tall for dag, to tall for måned, og fire tall for år<br>
Bruker deretter absolut value for å sørge for at output alltid er et positivt tall<br>
uavhengig av datoene. Denne funksjonen trekker inputtene fra hverandre, og får et såkalt<br>
timedelta-objekt. Den sørger deretter for at resultatet alltid er positivt.<br>
Under forberedelse til samtale endret jeg linje med variabelen absolute_value, og hengte på<br>
en .days bak parentesene for å få bort time fra timedeltaen!<br>
Printer derertter absolute_value, som alltid vil være et positivt antall dager.

Her kunne jeg godt ha lagt med en liten tekst på slutten for at den skulle<br>
vært litt mer hyggelig, og informativ, å kjøre.<br>
Så det har jeg nå gjort.


## Oppgave 4
### 4.1<br>
Koden lager en mappe kalt Files, genererer 30 filer med tilfeldige filforlengelser (fra liste),<br>
og lagrer disse filene i mappa som heter Files.


Det første jeg gjør er å importere inn Path fra pathlib. Litt usikker på hvor den tok veien for å være ærlig.<br>
