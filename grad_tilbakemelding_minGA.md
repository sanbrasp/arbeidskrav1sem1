# Arbeidskrav 29/08/25 - 03/10/25

## Karakter 	Godkjent
## Vurdert den 	tirsdag, 21. oktober 2025, 18:12
 	
## Tilbakemeldinger / kommentarer:

Nydelig oppgave! bra strukturert kode og veldig god og utfyllende         
dokumentasjon ingen mangler eller feil der, god refleksjon, språkbruk og
rikelig med siteringer.
Det viser god forståelse for læringsutbytte og hvordan man jobber som
utvikler.

Når det gjelder forbedringspunkter er det hovedsakelig mindre detaljer
og et par feil i oppgave 5:

- Prøv å fange mer spesifikke feil med "try/except"
- Import skal alltid være øverst i filen eller kode blokken.
    - flere steder i oppgave 3 og senere:
      -måtte legges til følgende kode for å få modulene til å bli
      importert:
      import sys
      sys.path.append('..')
- I noen funksjoner mangler det returverdi ved fil-sjekk, noe som kan føre
  til at koden fortsetter selv om filen ikke finnes
  Oppgave 5:
    - Her skipper du en linje med data pga. header_row = next(reader)
      det trenges ikke med csv modulen.
    - 5.1 her er det små feil i beregningen resultatet skal være totalt 68
    - 5.2 denne funksjonen er litt rotete, parameter som blir skrevet
      om til samme verdi, sjekken om manglende fil burde ha en return eller
      raise error.
    - 5.3 her regnes ikke gjennomsnittet ut riktig. forventet resultat
      er 15.82 dager
    - 5.4 Funksjonen fungerer , men resultatet er ikke riktig her
      gjør du akkurat det samme som i oppgave 5.2|
- Kommentarbruken kan strammes inn litt – kommenter der det gir ekstra
  verdi, ikke der koden forklarer seg selv.

- Jeg anbefaler deg og andre studenter å levere fremtidige arbeidskrav som .py
  filer i stedet for .ipynb. Hovedsakelig fordi jupyter er brukt mer
  for dataanalyse og læring enn for programmering av applikasjoner.

Alt i alt viser du god forståelse for programmering og arbeidsflyt, og du
ligger på et veldig godt nivå. Små justeringer på detaljer vil løfte
kvaliteten enda et hakk. Flott arbeid!

Karakter: **Godkjent**