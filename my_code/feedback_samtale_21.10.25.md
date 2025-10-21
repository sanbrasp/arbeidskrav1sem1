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
og lagrer disse filene i mappa som heter Files.<br>
Disse oppgavene plagdes jeg veldig mye med.<br>
Importerer biblioteker random, string, og Path fra pathlib. Random for å randomisere valg ved generering av<br>
filnavn(forlengelser), string for generering av filnavn(filnavn), og Path for å jobbe med Path-objekter for<br>
arbeid med filsystem.<br>
Definerer en funksjon som tar mappenavn og antalle filer som argument.<br>
Noterer i docstring hva funksjonen gjør, samt beskriver hva parametrene ber om.<br>
Definerer så den ny mappa. Denne blir lagret relativt til filen hvor koden kjøres fra, altså i samme mappe.<br>
Oppretter variabelen new_dir, og tillegger denne path-objected Path(new_dir).<br>
Sjekker om mappe allerede eksisteres. Gjør den det, printer programmet ut en melding om at mappen allerede finnes.<br>
Filene blir dog opprettet hver gang funksjonen kjøres, og burde vel egentlig vært to forskjellige funksjoner etter<br>
 min mening. Parents?True gir programmet lov til å opprette foreldremappe dersom den ikke finnes.<br>
Genererer så tilfeldige filnavn. Her brukes en liste med file_extensions.<br>
Looper gjennom lista, og for hver loop (8 ganger), setter programmet sammen et tilfeldig filnavn og en tilfeldig<br>
extension ved bruk av string og random. Disse lagres så til variabel full_file_name, hvor det defineres at <br>
filnavnet skal være filename + "." + extension, som knytter sammen filename, setter . mellom, og slutter med extension.<br>
Definerer deretter en filepath for filene, dog jeg er litt usikker på hvorfor jeg gjør dette her oppe, og ikke i den<br>
biten av koden hvor filene faktisk skrives til mappen.<br>
Deretter skal filene faktisk skrives/opprettes/lagres. For dette bruker jeg den innebyggede funksjonen <br>
with open(filename, mode) as f:. With brukes for å sikre at åpne filer lukkes etter bruk for å frigi resurser.<br>
open() åpner filen, filename spesifiserer hvilken fil, mode sier om den skal leses, skriver, osv, og as f er et alias.<br>
Bruker f.write (fordi alias = f) og skriver inn "randomly generated file" i hver fil.<br>
Printer deretter en melding om at filer er generert og lagret i file_path/filename.<br>
Kaller på funksjonen til slutt, og gir mappenavn Files og antall filer 30 som argumenter.

Det første jeg gjør er å importere inn Path fra pathlib. Litt usikker på hvor den tok veien for å være ærlig.<br>

### 4.2<br>
Skal lese filene og sortere dem i undermapper basert på filforlengelse. Files - SortedFiles - undermapper.<br>
