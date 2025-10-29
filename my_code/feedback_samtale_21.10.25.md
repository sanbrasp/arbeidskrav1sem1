# Forberedelser til obligatorisk veiledningssamtale etter ferdig rettet arbeidskrav.
<br><br>

## Forbered oppgave 3.1, 3.2, og 4.

<br><br>
### Oppgave 3.1<br>
#### Validering av IP-adresser
- Importert "ipaddress" for å validere ip-format.
- Definerer så en funksjon med try-except for å håndtere feil.
- Returnerer True om IP er valid eller FALSE om IP er feil.<br>
- Kaller deretter funksjonen og inputter IP-adressen.

Dypere i materien:<br>
- Definerer en variabel på utsiden av funksjon for brukerinput.


- Setter opp funksjonen og definerer variabelen med brukerinput som argument.


- Skriver inn en docstring som forklarer kort hva funksonen gjør.


- Setter opp en try-except-block for å fange opp ugyldig input.


- Definerer variabel ip som forsøker å konvertere ip_input (som er en string) til et ipadresse-objekt.


- Funksjonen støtter både ipv4 og ipv6.


- Ved gyldig input lagres IP-adressen og en bekreftelse vises til brukeren.


- Fanger opp ValueErrors, f.eks hvis string inneholder noe annet enn tall, eller går over grensen på 0-255.


- Returnerer False dersom ip er ugyldig og printer en melding som forteller bruker at den er ugyldig.


- Kaller deretter funksjonen med brukerinput som argument.



### Oppgave 3.2
#### Dato og tidsdifferanser
Importerer datetime fra datetime for å håndtere datetime-objekter som
forenkler arbeidet med datoer.
<br><br>
- Ber bruker om datoinput, gir også beskjed om hvilket format dette må ha.


- Ber bruker om datoinput 2, og gir beskjed om format.


- Inputs konverteres deretter til datetime-objekter med strptime.
  Formatet beskrives også i denne operasjonen.<br>
  Det samme gjøres med input 2.


- %d, %m, %Y betyr at programmet forventer en dato av dette formatet:
  01/01/1900. Altså to tall for dag, to tall for måned, og fire tall for år.


- Bruker deretter absolut value for å sørge for at output alltid er et positivt tall<br>
uavhengig av datoene. Denne funksjonen trekker inputtene fra hverandre, og får et såkalt<br>
timedelta-objekt.


- Den sørger deretter for at resultatet alltid er positivt.


- Under forberedelse til samtale endret jeg linje med variabelen absolute_value, og hengte på<br>
en .days bak parentesene for å få bort time fra timedeltaen!


- Printer derertter absolute_value, som alltid vil være et positivt antall dager.

* Her kunne jeg godt ha lagt med en liten tekst på slutten for at den skulle<br>
vært litt mer hyggelig, og informativ, å kjøre.<br>
Så det har jeg nå gjort.




### Oppgave 4
#### Filhåndtering og sortering
#### 4.1 Generering av filer
* Koden lager en mappe kalt Files, genererer 30 filer med tilfeldige filforlengelser (fra liste),<br>
og lagrer disse filene i mappa som heter Files.


- Disse oppgavene plagdes jeg veldig mye med.


- Importerer biblioteker random, string, og Path fra pathlib. Random for å randomisere valg ved generering av<br>
filnavn(forlengelser), string for generering av filnavn(filnavn), og Path for å jobbe med Path-objekter for<br>
arbeid med filsystem.


- Definerer en funksjon som tar mappenavn og antalle filer som argument.


- Noterer i docstring hva funksjonen gjør, samt beskriver hva parametrene ber om.


- Definerer så den ny mappa. Denne blir lagret relativt til filen hvor koden kjøres fra, altså i samme mappe.


- Oppretter variabelen new_dir, og tillegger denne path-objected Path(new_dir).


- Sjekker om mappe allerede eksisteres. Gjør den det, printer programmet ut en melding om at mappen allerede finnes.


- Filene blir dog opprettet hver gang funksjonen kjøres, og burde vel egentlig vært to forskjellige funksjoner etter<br>
 min mening. Parents?True gir programmet lov til å opprette foreldremappe dersom den ikke finnes.<br>


- Genererer så tilfeldige filnavn. Her brukes en liste med file_extensions.<br>


- Looper gjennom lista, og for hver loop (8 ganger), setter programmet sammen et tilfeldig filnavn og en tilfeldig<br>
extension ved bruk av string og random. Disse lagres så til variabel full_file_name, hvor det defineres at <br>
filnavnet skal være filename + "." + extension, som knytter sammen filename, setter . mellom, og slutter med extension.<br>


- Definerer deretter en filepath for filene, dog jeg er litt usikker på hvorfor jeg gjør dette her oppe, og ikke i den<br>
biten av koden hvor filene faktisk skrives til mappen.<br>


- Deretter skal filene faktisk skrives/opprettes/lagres. For dette bruker jeg den innebyggede funksjonen <br>
with open(filename, mode) as f:. With brukes for å sikre at åpne filer lukkes etter bruk for å frigi resurser.<br>
open() åpner filen, filename spesifiserer hvilken fil, mode sier om den skal leses, skriver, osv, og as f er et alias.<br>


- Bruker f.write (fordi alias = f) og skriver inn "randomly generated file" i hver fil.<br>


- Printer deretter en melding om at filer er generert og lagret i file_path/filename.<br>


- Kaller på funksjonen til slutt, og gir mappenavn Files og antall filer 30 som argumenter.

Det første jeg gjør er å importere inn Path fra pathlib. Jeg vet ikke hvor den tok veien!




### 4.2 - Sortering av filer
* Skal lese filene og sortere dem i undermapper basert på filforlengelse. Files - SortedFiles - undermapper.<br>


- Importerer Path, random, string, og min egen lokale funksjon for å simplifisere operasjonene.


- Definerer funksjonen som leser og sorterer filer, og bestemmer at directory_path er argument.


- Fyller ut docstring for leservennlighet


- Kjører en try-except-blokk som sjekker at Files-mappen finnes og er en directory.


- Looper gjennom filene i mappa og printer filenes filepath.


- Exception håndterer feil dersom mappen ikke finnes.


- Bruker min egen funksjon fra tidligere til å opprette de spesifikke mappene fra oppgaven


- Printer deretter ut innhold i SortedFiles for oversikt.


- Definerer hvilke extensions som skal til hvilken mappe, og kaller variabelen extension_to_subfolder.


- Bruker for-loop til å iterere gjennom filene i base_dir, sjekker at filen er en fil.


- extension = file.suffix finner filforlengelsen.


- Sjekker deretter om "extension" finnes i "extension_to_subfolder", og instruerer programmet om å flytte filene slik:
target_folder -> sorted_dir / extension_to_subfolder[extension]


- Oppretter target_folder dersom den ikke eksisterer (exist_ok=True)


- Definerer en ny path for filene i target_folder


- Den faktiske flytting av filene, ved bruke av file.rename(target_path)


- Ved et nytt forsøk ville jeg ha sørget for å bruke flere kommentarer for både min egen og andres del (har lagt
inn nye kommentarer nå under forberedelser)

* Copilot:
- Jeg limte inn koden min til Copilot og spurte etter om det var noen forbedringer jeg kunne gjøre, da jeg stusset litt
over min egen kode mens jeg leste den.

Copilot sier følgende:
- Ubrukt parameter "SortedFiles".
    - Her vet jeg ikke om jeg er enig, for jeg bruker jo den til å bestemme hvor 
    undermappene skal plasseres. Usikker på om det er en sånn velkjent AI-blooper eller
    reelt.


- Reduntant try-except:
    - Copilot melder om at denne ikke vil bli reist ettersom jeg allerede
    sjekker at base_dir.is_dir().


- Unngå hardkoding av subfoldernavn:
  - Her kunne jeg ha loopet gjennom extension_to_subfolder for å lage undermapper
  dynamisk istedet for å kalle funksjonen flere ganger. Copilot foreslår dette:
  ```python  
  for folder_name in extension_to_subfolder.values():
        create_dir(sorted_dir / folder_name)
    ```


- Logging / summary:
  - Copilot anbefaler en summary etter flytting av filer, slik:
  
    En mappe for å holde hvilke filer som er flyttet, deretter iterere gjennom den på slutten
    og printe ut hvilke filer som er flyttet.
    Det synes jeg var en god ide!
```python
from collections import defaultdict

moved_files = defaultdict(int)

for file in base_dir.iterdir():
    if file.is_file():
        extension = file.suffix
        if extension in extension_to_subfolder:
            target_folder = sorted_dir / extension_to_subfolder[extension]
            target_folder.mkdir(exist_ok=True)
            target_path = target_folder / file.name
            file.rename(target_path)
            moved_files[extension] += 1

print("\nSummary of moved files:")
for ext, count in moved_files.items():
    print(f"{ext}: {count} file(s) moved.")
```


- Dry run mode:
  - Copilot foreslår å legge til en dry run mode for å teste hva som ville skje, 
  uten å faktisk flytte noen filer. dry_run=True



# Oppsummering
## Refleksjon
- Sparring med Copilot hjalp meg å se mer forbedringspotensiale i koden enn jeg så selv,
  (try-except-blokken f.eks)
- Forlag fra Copilot om å bruke defaultdict for oppsummering - dette skal jeg teste videre med annen kode
- Jeg skal bli flinkere til å legge inn kommentarer der det burde være kommentarer.
- Det gikk litt for fort i svingene på 5.4. Jeg skulle omskrive koden fra 5.2, men der har jeg tydeligvis rett og slett
glemt å skrive den om, slik at den nå gjør akkurat det samme som koden i 5.2. Fordi det er samme kode.


# Muntlige punkter (Copilot)

🔹 Oppgave 3.1 – IP-validering

Jeg har laget en funksjon som validerer IP-adresser ved hjelp av ipaddress-biblioteket. Den bruker try-except for å 
håndtere ugyldig input, og returnerer True eller False avhengig av om adressen er gyldig. Jeg har også lagt inn en kort
forklaring i docstring og sørget for at både IPv4 og IPv6 støttes.


🔹 Oppgave 3.2 – Dato og tidsdifferanse

Her bruker jeg datetime for å beregne antall dager mellom to datoer. Brukeren skriver inn datoer i riktig format, 
og jeg konverterer dem med strptime. Jeg bruker abs() for å sikre at resultatet alltid er positivt, og .days for å 
fjerne tid fra timedelta. Jeg har også lagt til en hyggeligere melding til slutt for bedre brukeropplevelse.


🔹 Oppgave 4 – Filhåndtering

4.1 – Generering av filer
Jeg har laget en funksjon som oppretter en mappe og genererer 30 filer med tilfeldige filforlengelser. 
Her bruker jeg random, string, og Path fra pathlib. Jeg har reflektert over at funksjonen kanskje burde vært delt i to, 
og har forbedret kommentarene for bedre lesbarhet.


4.2 – Sortering av filer

Jeg har laget en funksjon som leser filene og sorterer dem i undermapper basert på filtype. Jeg bruker en mapping
mellom filforlengelser og mappeplassering, og flytter filene med rename(). Copilot foreslo forbedringer som å unngå 
hardkoding og legge til en oppsummering etter flytting – noe jeg synes var nyttig og har vurdert å implementere.