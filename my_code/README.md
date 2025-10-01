<h1 align="left">Arbeidskrav1</h1>

  <p align="left">
    Arbeidskrav 1 for Sandra Brattli-Aspvik, Backend-Programmering, høst 2025
    <br />
    <br />
    <br />
    ·
    ·
  </p>

---

<a name="table"></a>

## 📌 Table of Contents

- [Overview](#-overview)
- [How to](#-how-to)
- [Assignment Details](#-assignment-details)
    - [Assignment 1 - Basic Programming](#assignment-1---basic-programming)
    - [Assignment 2 - Data Structures](#assignment-2---data-structures)
    - [Assignment 3 - Functions](#assignment-3---functions)
    - [Assignment 4 - File Handling](#assignment-4---file-handling)
    - [Assignment 5 - File Analysing](#assignment-5---file-analyzing)
- [AI Usage](#-ai-usage)
    - [Assignment 1 - AI Use](#assignment-1---ai-use)
    - [Assignment 2 - AI Use](#assignment-2---ai-use)
    - [Assignment 3 - AI Use](#assignment-3---ai-use)
    - [Assignment 4 - AI Use](#assignment-4---ai-use)
    - [Assignment 5 - AI Use](#assignment-5---ai-use)
- [Reflections](#-reflections)
- [License](#-license)

---

## 📝 Overview

Arbeidskrav 1, backend programming:
- Tasks solved, all types of help allowed
- Learning purpose coursework, first hand-in
- Basic Python (lists, imports, functions, etc)
- Each set of tasks are located in respective folders, in Jupyter Notebook files.

[Back to top](#-table-of-contents)

---
## 🚀 How to:

>Project name "arbeidskrav1"
/my_code/ 
- Each set of task in respective folders and Jupyter file.

>> To activate the .venv:
>>- For Linux/macOS environments:
>>- source .venv/bin/activate
>
>>- For Windows environments:
>>- .venv\Scripts\activate.bat
>
>>- Using GitBash in Windows:
>>- source .venv/Scripts/activate

[Back to top](#-table-of-contents)

---
## 📚 Assignment Details

### Assignment 1 - Basic programming
[Oppgave1](./Oppgave1/Oppgave1.ipynb)<br>
1.1
- Checked examples from lectures and from Python Crash Course to solve.
- Added comments for clarity as I was learning this.
- Originally forgot to add the sum. Advisor helped me add this to my existing code.

1.2
- No comments for this task.

1.3
- Revised 3 times.
- Added comments for clarity and for learning.
- Checked to see if it should be changed/done differently.
- I decided to keep it as I thought it looked neat. I made some changes to some variable names, and added
comments.

1.4
- Revised 3 times.
- Used examples from previous lectures and task assistance with Marcus and Andreas to try solving.
- Added comments to explain what the code is doing.
- As it was written by AI (I have made some changes to it), it was necessary for me to make comments to explain
the code.

1.5
- Andreas and Marcus presented a similar code to this, so translated it into what I needed.
- I initially used AI for this task, but during review I decided to apply the code from the example that
Marcus and Andreas showed us, as I could make more sense of it.

---
[Back to top](#-table-of-contents)

---

### Assignment 2 - Data Structures
[Oppgave2](./Oppgave2/Oppgave2.ipynb)<br>
2.1
- Revised. Discarded AI code.
- Started fresh and tried to solve the task without importing datetime to the best of my 
capabilities.

2.2
- Revised.
- Used notes from previous lectures and Python Crash Course to
solve the task.
- Realized I had made an error here, where I had only printed the
slices that contained name, and age, instead of making new lists containing those values.

2.3
- Revised.
- Added comments to explain the code.
- Used notes from lectures and Python Crash Course for help with solving it.

2.4
- Revised.
While the code is AI generated, I have spent about an hour studying and practicing lambda, so that I 
would be able to explain the code. 
- Added comments explaining the code.

2.5
- Revised 4 times. I could not leave it with the parentheses, so as I have
documented in "AIuse.md" I turned to Copilot for a full breakdown of how to
build the code in order to make it do what I wanted.
<br>Previous solution (with parentheses in output):
- Used lambda to sort for key (name). 
- Used previous examples from lectures and task help to solve
it this way.

2.6
- This task revealed to me that I had made an error in task 2.2.
- Used notes from lectures and task help to solve the task.

---

[Back to top](#-table-of-contents)

---

### Assignment 3 - Functions
[Oppgave3](./Oppgave3/Oppgave3.ipynb)<br>
3.1
- Revised.
- Deleted previous code that was AI made. Rewrote and asked
Copilot for some assistance with the code I wrote.
- Links:
- https://docs.python.org/3/howto/ipaddress.html
- for reading about the ipaddress module
- Imports:
- ipaddress - to handle the format of ip addresses more easily.

3.2
Links:
- https://www.datacamp.com/tutorial/python-absolute-value-a-quick-tutorial?dc_referrer=https%3A%2F%2Fwww.google.com%2F
- Checked this link to find out how to make the program
print a positive number of days regardless of the inputs.
- Absolute values.
- Used "Python Crash Course" for information about the datetime module to solve
the assignment.
- Could not figure out how to omit the timestamp in the output.

3.3
Revised:
- Changed code into a function.
- I had to get help from CoPilot.
- Links:
- https://stackoverflow.com/questions/3380726/converting-an-rgb-color-tuple-to-a-hexidecimal-string
- https://stackoverflow.com/a/63569129/31359168
- The above links for help as I couldn't find anything about converting RGB to Hex in
Python Crash Course.
- https://www.geeksforgeeks.org/python/base64-b16encode-in-python/
- Someone in the first links mentioned base64 and b16encode for converting RGB to Hex and I used
the above link to read up on the usage.
- https://stackoverflow.com/questions/8908287/why-do-i-need-b-to-encode-a-string-with-base64
- https://stackoverflow.com/a/8909233/31359168
- The contents of the link above I used to figure out why there is a "b" in my print when using
this method for converting RGB to Hex. I could not get it encoded to print without the "b".

3.4
- Created a test function to test my function "rgb_to_hex".
- Used pytest to run the test.

---

[Back to top](#-table-of-contents)

---

### Assignment 4 - File Handling
[Oppgave4](./Oppgave4/Oppgave4.ipynb)<br>
4.1
- Links:
- https://docs.python.org/3/library/string.html#module-string
- Read up on the string module and how to use from the link above.
- https://stackoverflow.com/questions/18319101/whats-the-best-way-to-generate-random-strings-of-a-specific-length-in-python
- The above link for the purpose of learning some tips and tricks from a
post that almost exactly matched what I was trying to do.
I could not find a similar function for using UTF-8, which is why I stuck
with ASCII.
- https://www.w3schools.com/python/ref_os_makedirs.asp
- Used for reading about the module os and its usage options.
- Revisited the task after originally having had to check in with AI for an example
on how to solve it. Between then and now I have read more from Python Crash Course
as well as looked at examples from lectures, which allowed me to set the AI-code
aside and rewrite it using resources from the book, previous lectures, and the 
AI-code as means to learn.
- Revised again. Rewrote the code using pathlib instead of os after learning it was
recommended.
- Used previous code for reference while rewriting. Asked AI for help
using pathlib instead of os.
- Rewritten to use pathlib instead of os.

4.2
- Links:
- https://www.w3schools.com/python/ref_os_walk.asp
- Read about how to use os.walk to traverse the directory and
any sub directories. I also used it to separate files and dirs
into lists.
- https://www.w3schools.com/python/ref_os_chdir.asp
- Read up on the options of the os.module and found that
os.chdir was what I was looking for in order to create a new
directory in my "Files" folder.

---

[Back to top](#-table-of-contents)

---

### Assignment 5 - File Analyzing
[Oppgave5](./Oppgave5/Oppgave5.ipynb)<br>
5.1
- Revised:
- Wrote code as a function
- Had to ask AI for help with parts of the assignment.
- Had some assistance from my advisor.
- Imports: 
- csv - for handling csv files

5.2
- Revised.
- Originally reused code from 5.1. While 5.1 is rewritten, it is still based
on the original AI Code.
- Imports:
- import os - to handle file handling.
- from collections import defaultdict - to simplify creation of dictionary for the count.
- from datetime import datetime - to handle csv file error where a date-like value appeared in the
"genre" column.

5.3
- Revised.
- Reused code.
- Asked Copilot for some help solving my errors to fix the code.
- Initially I used an example from Python Crash Course to set up reading of the file and extract the data I wanted,
plus resources from previous lectures in order to set up try-except blocks and read the file using "with open".

5.4
- Revised.
- Reused code from 5.2.
- Asked Copilot for help with finding errors and help solving them.

5.5
- Reused code to solve.
- Made some errors along the way and had to ask Copilot for help.

---

[🔼 Back to top](#top)

---

## 🤖 AI Usage

### Assignment 1 - AI Use
AI was used to create a template for this README.

1.1
- No AI usage.

1.2
- No AI usage.

1.3
- Reviewed assignment later and decided to leave the code as is after
having learned more Python since it was originally written.
- Google search generated (Google AI)
- Prompts:
* "python how to generate multiplication table from user input"
- Code was pasted as a whole from the AI.
- The input variable was added and named manually.
- Added comments for my own clarity and learning.

1.4
- CoPilot AI was used to solve this task.
- Code was pasted from the AI, but I have made some changes to it after reviewing it later on.
* Prompt used:
- "I need help writing a code that does the following: Swap two elements in a given list.
- (list: apple, banana, orange, grap, kiwi)
Program should ask the user for two indices that indicate which two elements in the list should be swapped.
The program should then print the updated list in a readable format."
- AI code was generated before I realized Python Crash Course explained this very well
I decided to keep the code as is after reading up on it.
- Comments added for my own learning and understanding.

1.5
- (Originally AI assisted, but rewritten using notes)
- Went back and reused code from a similar example by Andreas and Marcus,
which I was able to translate into a solution for this task.

---

[Back to top](#-table-of-contents)

---

### Assignment 2 - AI Use
2.1
- Revised. Discarded AI code.
- Started fresh and tried to solve the task without importing datetime to the best of my 
capabilities ( I had misunderstood some information and believed we should not be
importing anything )

2.2
- Revised, discarded AI code and rewrote.
- Used notes from previous lectures and Python Crash Course to
solve the task.

2.3
- Revised, discarded AI code and reused code from 2.2.
- Added comments to explain the code.
- Used notes from lectures and Python Crash Course for help with solving it.

2.4
- Revised. Reused parts of the code from 2.3
* Copilot:
- Copilot no longer has my conversation, so I cannot find my prompts!
- I know I asked for help on how to sort the dictionary. I also learned a lot about
lambda doing this.
While the code is AI generated, I have spent about an hour studying and practicing lambda, so that I 
would be able to explain the code. 
- Added comments explaining the code.


2.5
- Revised 4 times. I could not leave it with the parentheses, so as I have
documented in the section about AI Use. I turned to Copilot for a full breakdown of how to
build the code in order to make it do what I wanted.
* Copilot:
- Prompt:
- "This list: name_age_list = ["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]
- Turn it into a dictionary. Then convert the dictionary to a list.<br>
(added to prompt to make sure I had done this correctly)
- Then make it print an output that looks like this:['Anna': 25, 'Bjørn': 30, 'Cecilie': 28, 'Tor': 24]
- Explain each step briefly."
* Main part of the code I needed help with:
>Print the formatted list<br>
>>print(f"[{', '.join(formatted_list)}]")

>Previous attempt code:
>>list_of_dict = list(sorted(name_age_dict.items(), key=lambda item: item[0]))

>Attempt together with advisor:
>>stripped_list = [item[0] for item in list_of_dict]
>>print(list_of_dict)
>>print(stripped_list)
>>print(f"{names} er {ages} år.")

* Previous solution (with parentheses in output):
- Used lambda to sort for key (name). 
- Used previous examples from lectures and task help to solve
it this way.
- Advisor helped me with this task, but I must have made a mistake because the output<br>
broke, so I decided to redo it.


2.6
- Used notes from lectures and task help to solve the task.

---

[Back to top](#-table-of-contents)

---

### Assignment 3 - AI Use
3.1
- Revised.
- Deleted previous code that was AI made. Rewrote and asked
Copilot for some assistance with the code I wrote.
* Copilot:
- Prompt:
- "Why is this function not working?<br>def valid_ip(ip_input):    
    try:<br>
        ip = ipaddress.ip_address(ip_input)<br>
        ip_input = input("Enter ip address: ")<br>
        print(ip)<br>
    except ValueError:<br>
        print("Invalid characters. Use numbers from 0 - 255")<br>
        if ip_input.isip():<br>
            return True<br>
        else:<br>
            return False"
* Reply:
- "The function you posted has a few issues that prevent it from working correctly.
- Here's a breakdown of what's going wrong and how to fix it:"
- >ip_input = input("Enter ip address: ")
- "This line overwrites the ip_input argument passed to the function, which is not ideal. You should either 
- get input outside the function or pass it in as an argument."
- >if ip_input.isip():
- "Python strings do not have an isip() method. This will raise an AttributeError."
* "Fixed version of your function:"
- >import ipaddress<br>
def valid_ip(ip_input):<br>
    try:<br>
        ip = ipaddress.ip_address(ip_input)<br>
        print(f"Valid IP address: {ip}")<br>
        return True<br>
    except ValueError:<br>
        print("Invalid characters. Use numbers from 0 - 255")<br>
        return False<br>
* "Example usage"
> user_input = input("Enter IP address: ")<br>
if valid_ip(user_input):<br>
    print("Proceeding with valid IP...")<br>
else:<br>
    print("Please enter a valid IP.")<br>
<br>
- Links:
- https://docs.python.org/3/howto/ipaddress.html
- for reading about the ipaddress module
- Imports:
- ipaddress - to handle the format of ip addresses more easily.

3.2
- No AI

3.3
- I was initially able to solve the task using the links documented further up, <br>
but during revision I noticed I had not made the program into a function. When I did it no longer
worked, so I asked Copilot for help.
* Copilot:
- Prompt:
- "Why is this code not working?

"from base64 import b16encode

rgb_input1 = input("Enter first RGB value: (ex: 205)")
rgb_input2 = input("Enter second RGB value: (ex: 92)")
rgb_input3 = input("Enter third RGB value: (ex: 92)")

>def rgb_to_hex():<br>
    try:<br>
        rgb_input1 = int(rgb_input1)<br>
        rgb_input2 = int(rgb_input2)<br>
        rgb_input3 = int(rgb_input3)<br>
        rgb_triplet = (rgb_input1, rgb_input2, rgb_input3)<br>
        print("Hex code:")<br>
        print(b'#'+b16encode(bytes(rgb_triplet)))<br>
    except ValueError:<br>
        print("Invalid input, please stay in RGB range between 0 and 255")<br>
rgb_to_hex()"

* Reply:
- "Problems in your code:
- Variable scope conflict:
You're defining rgb_input1, rgb_input2, and rgb_input3 outside the function,<br>
but then trying to reassign them inside the function. This can lead to confusion<br>
and unexpected behavior.
<br><br>
- Using bytes(rgb_triplet) directly:
- While this works for values in the 0–255 range, if any value is outside that range or not an integer, it will raise an error.
<br><br>
- No return value:
The function prints the result but doesn't return it, which limits its reusability."
<br><br>
- Copilot then returns a fixed version which is copied and run, tested ok.
- Added comments for learning and explanations.

3.4
- No AI.

---

[Back to top](#-table-of-contents)

---

### Assignment 4 - AI Use
4.1
* Copilot:
- Prompts:
- "How do I create a new directory using pathlib Path?"
* Reply:
- "To create a new directory using pathlib.Path, you can use <br>
the .mkdir() method. Here's a simple example:"
>from pathlib import Path<br>
> #Define the path for the new directory<br>
>new_dir = Path("my_new_directory")<br>
> #Create the directory<br>
>new_dir.mkdir()
- "Optional arguments:<br>
parents=True: Creates any missing parent directories.<br>
exist_ok=True: Avoids raising an error if the directory already exists."<br>
- "Example with both options:"
- >new_dir.mkdir(parents=True, exist_ok=True)
- Prompt:
- "Why does this code not print that a new directory is created if the directory does not already exist, and not print that the directory already exists if it does?
>from pathlib import Path<br>
>import random<br>
>import string<br>
>
>def create_dir_and_random_files(new_dir):<br>
>    """Create a new directory and a random number of files.<br>
>    :param new_dir: The new directory to create.<br>
>    :param number_of_files: The number of files to create."""<br>
>    try:<br>
>        new_dir = Path(new_dir)<br>
>        new_dir.mkdir(parents=True, exist_ok=True)<br>
>       if not Path.exists(new_dir):<br>
>            new_dir.mkdir(parents=True, exist_ok=True)<br>
>            print("Creating new directory")<br>
>
>    except FileExistsError:<br>
>        print("Directory already exists. New one not created.")<br>
><br>
>create_dir_and_random_files("deletoo")"
 * Reply:
- "Great question, Sandra! The issue with your code lies in how and when you're checking if<br>
the directory exists. Let's walk through it:"
>new_dir.mkdir(parents=True, exist_ok=True)<br>
>if not Path.exists(new_dir):<br>
>    new_dir.mkdir(parents=True, exist_ok=True)<br>
>    print("Creating new directory")
- " Why it doesn't work as expected:

mkdir(..., exist_ok=True) will always succeed silently if the directory already exists — it won't raise an error.<br>
You're checking if not Path.exists(new_dir) after you've already created the directory, so that condition will<br>
never be True.
The FileExistsError exception will never be raised because exist_ok=True suppresses it."

* Prompt:
- "How to rewrite this using pathlib Path instead of os?# File name creation:
    >file_extensions = ["txt", "csv", "log"]<br>
    >for _ in range(number_of_files):<br>
    >    filename = "".join(random.choice(string.ascii_lowercase) for amount in range(8))<br>
    >    extension = random.choice(file_extensions)<br>
    >    full_file_name = filename + "." + extension<br>
    >    file_path = os.path.join(new_directory, full_file_name)"<br>
* Reply:
- "To rewrite your file name creation code using pathlib.Path instead of os.path.join, you <br>
can use the / operator provided by Path objects. Here's the updated version:"
> "from pathlib import Path<br>
>import random<br>
>import string<br>
>file_extensions = ["txt", "csv", "log"]<br>
>new_directory = Path("your_directory_name")  # Replace with your actual directory path<br>
>for _ in range(number_of_files):<br>
>    filename = "".join(random.choice(string.ascii_lowercase) for _ in range(8))<br>
>    extension = random.choice(file_extensions)<br>
>    full_file_name = f"{filename}.{extension}"<br>
>    file_path = new_directory / full_file_name  # This is the pathlib way<br>
"
- "Why this works:<br>
new_directory / full_file_name automatically handles path joining in a clean, cross-platform way.<br>
Path objects are more readable and expressive than using os.path.<br>
Let me know if you want to also create the files or write random content into them!"

4.2
* Copilot AI
* Prompt:
- "Why is this not working:

from pathlib import Path<br>
import os<br>
from modules_local.file_management_using_pathlib import create_dir<br>


>try:<br>
    dir_path = Path("Files")<br>
    if dir_path.is_dir():<br>
        for file in dir_path.iterdir():<br>
            print(f"Path and filenames: '{file}'.")<br>
except FileNotFoundError:<br>
    print("File not found")<br>
#Change working directory to "Files" where "SortedFiles" should be:<br>
os.chdir("Files")<br>
#Create the directory "SortedFiles" in the directory "Files":<br>
create_dir("SortedFiles")<br>
#Navigate to "SortedFiles" to generate subfolder:<br>
os.chdir("SortedFiles")<br>
#Create the directories within "SortedFiles"<br>
create_dir("txt-files")<br>
create_dir("csv-files")<br>
create_dir("log-files")<br>
<br>
#Navigate back to "Files":<br>
os.chdir("..")<br>
<br>
#cwd is Files:<br>
#Print contents in directory "SortedFiles":<br>
source_dir = Path("Files")<br>
sorted_dir_path = Path("SortedFiles")<br>
for folder in sorted_dir_path.iterdir():<br>
    print(folder)<br>
<br>
#Still working in Files:<br>
extension_to_subfolder= {<br>
    ".txt": "txt-files",<br>
    ".csv": "csv-files",<br>
    ".log": "log-files",<br>
}<br>
<br>
for file in source_dir.iterdir():<br>
    if file.is_file():<br>
        extension = file.suffix<br>
        if extension in extension_to_subfolder:<br>
            target_folder = sorted_dir_path / extension_to_subfolder[extension]<br>
            target_folder.mkdir(exist_ok=True)<br>
            target_path = target_folder / file.name<br>
            file.rename(target_path)"<br>
* Reply:
- "Thanks for sharing your code! The issue seems to stem from changing the working directory with os.chdir(), which can cause confusion when using Path() objects that are relative to the original working directory.
Let’s walk through the key problems and how to fix them:"
- "Problem 1: Mixing os.chdir() with Path()
When you do:"
>os.chdir("Files")
- "you change the working directory, so all relative paths from that point on are now relative to "Files". But your Path("Files") still refers to "Files" as if you're in the original directory
— which now no longer exists from the script’s perspective."
- "Solution: Use Path objects consistently and avoid os.chdir()
Instead of changing directories, just build paths using Path and work with them directly."
"Refactored version of your code (no os.chdir()):"

>from pathlib import Path<br>
from modules_local.file_management_using_pathlib import create_dir<br>
<br>
#Define base paths<br>
base_dir = Path("Files")<br>
sorted_dir = base_dir / "SortedFiles"<br>
<br>
#Create SortedFiles and subfolders<br>
create_dir(sorted_dir)<br>
create_dir(sorted_dir / "txt-files")<br>
create_dir(sorted_dir / "csv-files")<br>
create_dir(sorted_dir / "log-files")<br>
<br>
#Print contents of SortedFiles<br>
print("Contents of SortedFiles:")<br>
for folder in sorted_dir.iterdir():<br>
    print(folder)<br>
<br>
#Move files based on extension<br>
extension_to_subfolder = {<br>
    ".txt": "txt-files",<br>
    ".csv": "csv-files",<br>
    ".log": "log-files",<br>
}<br>
<br>
for file in base_dir.iterdir():<br>
    if file.is_file():<br>
        extension = file.suffix<br>
        if extension in extension_to_subfolder:<br>
            target_folder = sorted_dir / extension_to_subfolder[extension]<br>
            target_folder.mkdir(exist_ok=True)<br>
            target_path = target_folder / file.name<br>
            file.rename(target_path)<br>
- "create_dir() should accept a Path object or string — make sure it handles both.
This version avoids changing the working directory, which keeps path resolution predictable.
All paths are built relative to base_dir, so it works regardless of where the script is run from (as long as "Files" exists).

Would you like help modifying create_dir() to ensure it works smoothly with Path objects?"

- Went on to have a conversation about my function create_dir, and made sure it worked properly.

---

[Back to top](#-table-of-contents)

---

### Assignment 5 - AI Use
5.1
- Revised.
- All tasks from assignment 5 are now all in one. At the end I call all functions.
- Initially AI Code.
- Only partially AI now.
* Initial prompt was the entire block of text from 5 - 5.1.
- During rewrite I asked only for some assistance from AI,<br>
however, I unfortunately can't find the conversation in the chat history (lesson learned).

5.2
* Copilot AI.
- Code partially copied from AI, partially made up from the contents from 5.1.
* Prompts:
- "“Based on the previous code you created, I need to write a function that 
counts how many books of each genre have been loaned out.”
- Reply:
- "Great! Based on the previous code, we can write a function that counts how many books of each genre have been loaned out from the bokutlån.csv file.
Here’s a well-commented version of that function in English:" (Did not use this code)
- Prompt:
- “I still need the try except block. Can you repeat the code but keep the try except block?”
- Reply:
- "Perfect! Here's the updated version of the function that counts how many books of each genre have been loaned out, and includes a try-except block to 
handle invalid values gracefully:"
- Prompt:
- “I would like to add an exception that catches numerical values in the genre and skips them.”
- Reply:
- "Here’s the updated version of the function that:
1. Counts how many books of each genre have been loaned out
2. Includes a try-except block
3. Skips rows where the genre is a number (e.g., "123")"
- Prompt:
- “Why is this code not omitting the result '10/06/2024' from the results?”
- (You shared your code and asked why a date-like value was still being included.)
- Reply:
- "Great question! The issue likely comes from this line in your code:
- >if genre.isnumeric():

This condition only checks if the entire string consists of digits (like "123").<br>
However, "10/06/2024" contains slashes (/), so it is not considered numeric by .isnumeric()
— even though it's clearly a date, not a genre.
To catch values like "10/06/2024" (or any other date-like or invalid genre), you can use a more robust check. For example, you can try to detect and skip values that look like dates using a try-except block with datetime.strptime.
Here’s how you can modify your code: (new code)<br>
Why this works:<br>
datetime.strptime(genre, "%d/%m/%Y") tries to parse the string as a date.
If it succeeds, we know it's a date and skip it.
If it fails, we assume it's a valid genre and continue.
- Prompt:
- “Why is this code not omitting the result '10/06/2024' from results?”
- (You shared a revised version of the code and asked again why the issue persisted.)
- (At this point Copilot pointed out that I still had the exact same error in my code as above because
I forgot to change it.)
- “It works now!”
- (You confirmed the fix was successful.)

5.3
- Copilot AI.
- Prompt:
- "Why is my code returning an empty directory for "extend_days"? (...my full code)"
- Response:
- "Thanks for sharing your code, Sandra! The issue is likely caused by reading the CSV file twice using 
the same reader object. Once you've iterated over reader to populate loan_period, it's exhausted, so the second 
loop for extend_days doesn't run."
- "Key Fixes:
-Use reader = csv.reader(csv_file) directly on the file object.
-Process both loan and extend_day inside the same loop.
-Avoid reading the file with path.read_text().splitlines() — that’s unnecessary when using csv.reader."
I did not copy the code. I only noticed what Copilot told me and made the changes manually.


5.4
- Code reused from 5.2, which was AI generated.
- Rewrote code, but asked Copilot for help when I ran into errors.
- The prompts are very long as I passed copilot the full tracebacks.


5.5
- I reused a lot of code from 5.2 for this task, and while I tried to build
it to my preference, I had to check in with Copilot for troubleshooting here and
there. But for some reason the conversation with Copilot has disappeared, and I
can't look it up through searching for keywords either.
- This issue occurred after I clicked "pin" on the conversation pane in the web
version of Copilot. It moved the pane from the right to the left, and after that
I found several conversations to be gone.
- I am not sure how to recreate the conversation and prompts as it was a bit of
back and forth.
- All I can do it to document that this code is reused from previous
AI generated code, semi-self built using the info from that code, and
partly troubleshot using Copilot where the code was pasted into the prompt
to find the errors.
- Lesson learned about Copilot!

---

[Back to top](#-table-of-contents)

---

### 💭 Reflections

* What did I learn?<br><br>
  - About many different built-in functions, libraries and modules,
for example datetime, b16encode, ipaddress, pathlib etc.
  - More easily look up what I am looking for online.
  - New terminology.
  - Different ways of handling files.
  - Fixing bugs.
  - Building functions.
  - Troubleshooting code.
  - RGB to Hex.
  - Using GitLab and GitBash.
  - Relative paths and absolute paths.
  - Less panic, more reading and breathing.
  - Copilot can be asked for things like Readme templates and<br>
styling tips.
  - Setting up my own functions and calling them in my code.
  - Reusing code.
  - Learning about and trying several different ways for achieving the same result.

<br><br>

* What challenges did I face?<br><br>
    - Becoming overwhelmed by assignment 4 and 5 especially.
    - Having trouble finding relevant sources of information to help solve 4 and 5.
    - Struggling with logic (in loops, for example).
    - Making indentation errors and forgetting about the (:) .
    - Understanding how to set up the README and what to add to it.
    - Lost some prompts and replies from Copilot as I did not know conversations<br>
were not permanently saved unless specified.
    - Some struggles with understanding how to build a function properly.
    - Becoming very stressed and forgetting everything I've learned, causing me to have<br>
to look up simple things that I know I can do from memory.
    - The fear of failing!

<br><br>

* What would I improve next time?<br><br>
    - Use Copilot very differently than I did this time.
      (By that I mean not copying any code unless it's impossible to figure it out otherwise)
    - Start with a good readme template and add to it during the course <br>
of each task so that I don't forget anything or lose any of the information.
    - Better organized readme.
    - Make better use of sources like stackoverflow and python website.
    - Be better at asking my fellow student for advice.
    - Save important conversations with Copilot for later reference!
    - Learn more markup styling so my Readme and Jupyter Notebooks look better.
    - Next time I will be aware that the Readme is also looking for my thought process, not only
the code and how I came by it (self written, AI, other sources, etc).
<br><br><br>

* In summary:
<br><br>
After some initial startup hiccups (not realizing there was a book(s),<br>
forgetting there were weekly tasks, learning to navigate minGA and finding the<br>
useful lecture related info on there, missing some information and not finding it until<br> 
later and having to catch up, ++),<br>
I finally feel like I have managed to get somewhat organized, and I now have<br>
a few good pointers on dos and don'ts for next time.<br>
Note that I asked AI for advice on what to add to the readme and how to set it up.
AI (Copilot) set me up with a template, as I wasn't able to properly edit the one I was
advised to use due to a lack of knowledge about the markdown syntax.
<br><br>
For next time I aim to use Copilot differently, and rather have it help me find sources of information
before I let it provide me with any code. One of the reasons I turned to it quite this often
was due to me taking a bit of time until I realized there was an actual book and a lot of relevant
information on minGA. It has been a bit of a trial and error, but I have learned a lot during
this time that I will take with me as this path continues.
I have been made aware of things I need to practice more, and also seen that some things are now
starting to stick.
<br><br>
I am looking forward to the feedback I'll receive on this project, especially when it comes
to how to properly and tidily document AI usage.


---

[Back to top](#-table-of-contents)

---
<br><br>

---

### 📄 License

This project is for personal educational purposes only.

---

[Back to top](#-table-of-contents)

---