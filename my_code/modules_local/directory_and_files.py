"""Functions that work with a file system"""
import os
import random
import string


def create_directory_and_files(new_directory, number_of_files):
    """Creates a directory if it doesn't exist already.
    Then it generates random files into that directory."""

    # Create dir if it doesn't exist:
    dir_file_path = os.path.join(new_directory)
    if not os.path.exists(new_directory):
        os.mkdir(new_directory)
        print("Directory ", new_directory, " Created ")
        print(f"File path: {dir_file_path}")

    # File name creation:
    file_extensions = ["txt", "csv", "log"]
    for _ in range(number_of_files):
        filename = "".join(random.choice(string.ascii_lowercase) for amount in range(8))
        extension = random.choice(file_extensions)
        full_file_name = filename + "." + extension
        file_path = os.path.join(new_directory, full_file_name)

        #FILE creation:
        with open(file_path, "w") as f:
            f.write("Randomly generated file.")

        print(f"Created file: '{file_path}'.")


def create_directory(new_directory):
    """ Creates a new directory if it doesn't exist """
    file_path = os.path.join(new_directory)
    print(file_path)

    if not os.path.exists(new_directory):
        os.mkdir(new_directory)
        print(f"Directory '{new_directory}' created.")

    print(f"File path: {file_path}.")


def generate_random_filenames(number_of_files):
    """Generates a specific amount of random
    filenames of 8 characters long"""
    file_extensions = ["txt", "csv", "log"]

    for _ in range(number_of_files):
        filename = "".join(random.choice(string.ascii_lowercase) for i in range(8))
        extension = random.choice(file_extensions)
        full_file_name = f"{filename}.{extension}"
        print(f"{filename}.{extension}")