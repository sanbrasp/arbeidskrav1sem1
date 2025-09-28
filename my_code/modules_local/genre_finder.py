import csv
import os
from collections import defaultdict
from datetime import datetime

def get_genre_and_amount(genre="Sjanger"):
    """Find specific genre from csv file 'bokutlån.csv"""
    #Arbeidskrav1 specific function

    # File we will be working with:
    filename = "../Oppgave5/bokutlån.csv"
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