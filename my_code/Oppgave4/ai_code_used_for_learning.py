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