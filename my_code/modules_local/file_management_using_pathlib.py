"""A set of functions for file management"""
from pathlib import Path
import random
import string

def create_dir(dir_path):
    """Create a new directory if it doesn't exist."""
    path = Path(dir_path)#Ensure it is Path object

    if not path.exists(dir_path):
        dir_path.mkdir(parents=True)
        print(f"Directory '{dir_path}' created.")
    else:
        (f"Directory '{dir_path}' already exists.")


def generate_random_filenames(number_of_files):
    """Generates a specific amount of random
    filenames of 8 characters long
    :param number_of_files: Number of files to generate."""
    file_extensions = ["txt", "csv", "log"]

    for _ in range(number_of_files):
        filename = "".join(random.choice(string.ascii_lowercase) for i in range(8))
        extension = random.choice(file_extensions)

        print(f"{filename}.{extension}")

# This one works as intended:
def create_dir_and_random_files(new_dir, number_of_files):
    """Create a new directory and a random number of files.
    :param new_dir: The new directory to create.
    :param number_of_files: The number of files to create."""
    new_dir = Path(new_dir)

    if not Path.exists(new_dir):
        new_dir.mkdir(parents=True)
        print(f"Created new directory, '{new_dir}'.")
    else:
        print(f"Directory '{new_dir}' already exists.")

    # File name creation:
    file_extensions = ["txt", "csv", "log"]
    for _ in range(number_of_files):
        filename = "".join(random.choice(string.ascii_lowercase) for _ in range(8))
        extension = random.choice(file_extensions)
        full_file_name = filename + "." + extension
        file_path = new_dir / full_file_name

        # FILE creation:
        with open(file_path, "w") as f:
            f.write("Randomly generated file.")

        print(f"Created file: '{file_path}'.")


#Ikke ferdig:
def read_and_sort_files(directory_path):
    """Read and sort files in a directory to a target
    directory.
    :param directory_path: Path to the directory to sort files in."""
    try:
        base_dir = Path("Files")
        sorted_dir = base_dir / "SortedFiles"

        if base_dir.is_dir():
            for file in base_dir.iterdir():
                print(f"Path and filenames: '{file}'.")

    except FileNotFoundError:
        print("File not found")

    # Create SortedFiles and subfolders:
    create_dir(sorted_dir)
    create_dir(sorted_dir / "txt-files")
    create_dir(sorted_dir / "csv-files")
    create_dir(sorted_dir / "log-files")

    print("\n")
    # Print contents in directory "SortedFiles":
    print("Contents of SortedFiles:")
    for folder in sorted_dir.iterdir():
        print(folder)

    # Define extensions to subfolders:
    extension_to_subfolder = {
        ".txt": "txt-files",
        ".csv": "csv-files",
        ".log": "log-files",
    }

    for file in base_dir.iterdir():
        if file.is_file():
            extension = file.suffix
            if extension in extension_to_subfolder:
                target_folder = sorted_dir / extension_to_subfolder[extension]
                target_folder.mkdir(exist_ok=True)
                target_path = target_folder / file.name
                file.rename(target_path)