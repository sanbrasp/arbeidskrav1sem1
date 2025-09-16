#Oppgave 4.1 - 4.2 -- Opprette filstruktur og sortere filer -- Sandra N Brattli-Aspvik, Backend Programmering
#Oppgave 4.1
#Lag en funksjon som oppretter en mappe kalt Files og genererer 30 tilfeldige
#filer med følgende filtyper i denne mappen: .txt, .csv, og .log. Hver fil
#skal ha:
#• Et tilfeldig navn med mellom 5 og 10 tegn.
#• En tilfeldig filtype valgt fra de tre typene.
#• Innhold i disse filen er ikke viktig — lag gjerne disse filene uten innhold
#Files
#| - - G5zLehz4 . txt
#| - - iTwTrTkU . txt
#| - - vPcaO7jR . csv
#| - - 1 Vgi2jbe . log
#‘-- 7 NMaq7aa . csv
#0 directories , 5 files

#Temporary AI Code:
import os
import random
import string

# Parameters
root_dir = "Files"
max_depth = 1
max_dirs_per_level = 0
max_files_per_dir = 30
file_extensions = ["txt", "csv", "log"]

# Function to generate a random filename with a random extension
def generate_random_filename(length=8):
    name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
    extension = random.choice(file_extensions)
    return f"{name}.{extension}"

# Function to create a random directory tree
def create_random_tree(current_path, current_depth):
    if current_depth > max_depth:
        return

    # Create random number of directories
    num_dirs = random.randint(1, max_dirs_per_level)
    for _ in range(num_dirs):
        dir_name = ''.join(random.choices(string.ascii_lowercase, k=6))
        dir_path = os.path.join(current_path, dir_name)
        os.makedirs(dir_path, exist_ok=True)

        # Create random number of files in this directory
        num_files = random.randint(30, max_files_per_dir)
        for _ in range(num_files):
            file_name = generate_random_filename()
            file_path = os.path.join(dir_path, file_name)
            with open(file_path, "w") as f:
                f.write(f"This is a randomly generated {file_name} file.\n")

        # Recursively create subdirectories
        create_random_tree(dir_path, current_depth + 1)

# Create the root directory and start the tree generation
os.makedirs(root_dir, exist_ok=True)
create_random_tree(root_dir, 1)

print(f"Random file tree created in '{root_dir}'")


#Oppgave 4.2
#Lag en funksjon som leser filene i Files og sorterer dem i undermapper
#basert p˚a filtype:
#• Opprett en ny mappe kalt SortedFiles
#• Opprett undermapper kalt txt-files, csv-files, og log-files inne
#i denne mappen kalt SortedFiles.
#• Flytt filene fra Files til riktig undermappe i SortedFiles basert p˚a
#deres filtype.
#SortedFiles
#| - - csv
#| | - - vPcaO7jR . csv
#| ‘-- 7 NMaq7aa . csv
#| - - log
#| ‘-- 1 Vgi2jbe . log
#‘-- txt
#| - - G5zLehz4 . txt
#‘-- iTwTrTkU . txt
#3 directories , 5 files
