#Oppgave 5.1 - 5.5 -- Filanalyse -- Sandra N Brattli-Aspvik, Backend Programmering
#   - handle missing data and invalid values without crashing
#   - open with utf-8 encoding 
# (open(filename, "r", encoding="utf-8)
#   - analyze the data from the file in order to handle the 
# tasks below:


#Oppgave 5.1
#Skriv et program som summerer opp antall dager l˚anene ble forlenget og
#skriv ut svaret.

# AI Code from CoPilot: documented in documents - Aiuse
import csv
import os
#File we will be working with:
filename = "bokutlån.csv"
#Check if file exists before trying to open:
if not os.path.exists(filename):
    print(f"The file {filename} Was not found in directory.\n"
          f"Please check path.")
else:#variable to store the sum of extended loans:
    total_extension = 0

    #Open file using UTF-8 encoding:
    with open(filename, "r", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)

        #Loops through every row in file:
        for row in reader:
            #Checks if any of the required fields are missing:
            if not all([row["Fornavn"], row["Etternavn"],
                        row["Boktittel"], row["Sjanger"],
                        row["Lånedato"], row["Låneperiode"],
                        row["Forlenget"], row["Tilbakelevert"]]):
                continue#Skips row if any field is missing

            try:
                #Convert "Forlenget" to integer:
                extended_days = int(row["Forlenget"])
                total_extension += extended_days
            except ValueError:
                #Handles invalid numeric values:
                print(f"Invalid value in row: {row}.")#Can I make this even clearer by only printing the actual error?
                continue

        #Prints total number of extended loan days:
        print(f"Total extended time: {total_extension}.")


#Oppgave 5.2
#Lag en funksjon som beregner hvor mange bøker som er l˚ant ut per sjanger
#(f.eks. "Fantasy: 3, Krim: 5", osv.) og skriv ut svaret.
# AI Generated code, extended from the code in 5.1. Not copy/pasted.

import csv
import os
from collections import defaultdict
from datetime import datetime

def get_genre_and_amount(genre="Sjanger"):
    """Find specific genre from csv file 'bokutlån.csv"""
    #Arbeidskrav1 specific function

    # File we will be working with:
    filename = "bokutlån.csv"
    # Check if file exists before trying to open:
    if not os.path.exists(filename):
        print(f"The file {filename} Was not found in directory.\n"
              f"Please check path.")
    #dictionary to store genre counts:
    genre_counts = defaultdict(int)

    # Open file using UTF-8 encoding:
    with open(filename, "r", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        #Loop through:
        for row in reader:
        # Checks if any of the required fields are missing:
            try:
                if not all([row["Boktittel"], row["Sjanger"],]):
                    continue  # Skips row if any field is missing



                genre = row["Sjanger"].strip()

                datetime.strptime(genre, "%d/%m/%Y")
                print(f"Skipping date-like genre '{genre}'.")
                continue
            except ValueError:
                pass

                if genre.isdigit():
                    print(f"Skipping genre '{genre}'.")
                    continue

                #Count the genre:
                genre_counts[genre] += 1

            except Exception as e:
                # Handles invalid values:
                print(f"Error processing row {row}:\n"
                      f"{e}")
                continue
    print("Number of books loaned out by genre:")
    for genre, count in genre_counts.items():
        print(f"{genre}: {count}")

get_genre_and_amount()

#Oppgave 5.3
#Beregn den gjennomsnittlige l˚aneperioden i antall hele dager for alle bøker
#som er l˚ant ut, inkludert forlengelsene og skriv ut svaret.

#Oppgave 5.4
#Lag en funksjon som lister opp alle bøkene som ikke ble levert tilbake.
#Returner en liste med navnene p˚a bøkene og hvem som l˚ante dem og skriv
#ut svaret.

#Oppgave 5.5
#Skriv en funksjon som finner hvilke bøker som har blitt l˚ant flest ganger.
#Funksjonen skal returnere en oversikt over boktitlene og antallet ganger de
#har blitt l˚ant ut. Hvis flere bøker har blitt l˚ant ut like mange ganger, skal
#de sorteres alfabetisk. Skriv ut svaret.
