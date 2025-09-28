from pathlib import Path

# User directory:
user_folder = Path.home()
print(user_folder)

# Get absolute Path:
print(Path.resolve())

# Current working directory:
print(Path.cwd())

# Read files in a dir:
directory_path = Path("my_directory")

    if directory_path.is_dir():
        for item in directory_path.iterdir():
            print(item)
    else:
        print(f"{directory_path} is not a directory.")