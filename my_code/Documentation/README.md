<!-- PROJECT LOGO -->

<h3 align="center">Arbeidskrav1</h3>

  <p align="center">
    Arbeidskrav 1 for Sandra Brattli-Aspvik, Backend-Programmering, høst 2025
    <br />
    <br />
    <br />
    ·
    ·
  </p>
</div>



<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation">Installation</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>



<!-- ABOUT THE PROJECT -->
## About The Project
Contained in this project is my "Arbeidskrav1" for Backend Programming
at Gokstad Akademiet.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



### Built With

* Python


<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- GETTING STARTED -->
## Getting Started

To activate the .venv:
- For Linux/macOS environments:
- source .venv/bin/activate
- 
- For Windows environments:
- .venv\Scripts\activate.bat
- 
- Using GitBash in Windows:
- source .venv/Scripts/activate



<!-- TASK DOCUMENTATION -->
## Task Documentation

Notes and comments for each task in the Arbeidskrav1.

### Oppgave 1

1.1
- Checked examples from lectures and from Python Crash Course to solve.


1.2
- No comments for this task.


1.3
- Revised 3 times.
- Added comments.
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

----------------------------------------------------------------------------------------

### Oppgave 2:

2.1
- Revised. Omitted AI code.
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

----------------------------------------------------------------------------------------

### Oppgave 3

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
Checked this link to find out how to make the program
print a positive number of days regardless of the inputs.
- Absolute values.
- Used "Python Crash Course" for information about the datetime module.


3.3
Revised:
- Changed code into a function.
- Documented in "AIuse.md", as I had to get help from CoPilot.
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

----------------------------------------------------------------------------------------

### Oppgave 4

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
using pathlib instead of os (documented in AIuse.md)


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


----------------------------------------------------------------------------------------

### Oppgave 5
5.1
- Revised:
- Rewrote the code
- Wrote code as a function
- Had to ask AI for help with parts of the assignment.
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
- Had to ask Copilot for some help solving my errors to fix the code.
- Initially I used an example from Python Crash Course to set up reading of the file and extract the data I wanted,
plus resources from previous lectures in order to set up try-except blocks and read the file using "with open".


5.4
- Revised.
- Reused code code from 5.2.
- Asked Copilot for help with finding errors and help solving them.


5.5
- Tried reusing code to solve.
- Made some errors along the way and had to ask Copilot for help.

----------------------------------------------------------------------------------------




<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- AI USE -->
## AI use documentation

1.1:
- None.


1.2:
- None.


1.3:
- Reviewed assignment later and decided to leave the code as is after
having learned more Python since it was originally written.
- Google search generated (Google AI)
(initially, I did go back to review the task later)
- Prompts:
* "python how to generate multiplication table from user input"
- Code was pasted as a whole from the AI.
- The input variable was added and named manually.


1.4:
- CoPilot AI was used to solve this task.
Code was pasted from the AI, but I have made some changes to it after revieweing it later on.
Prompt used:
"I need help writing a code that does the following: Swap two elements in a given list.
(list: apple, banana, orange, grap, kiwi)
Program should ask the user for two indices that indicate which two elements in the list should be swapped.
The program should then print the updated list in a readable format."


1.5:
- Originally AI assisted
- Went back and reused code from a similar example by Andreas and Marcus,
which I  was able to translate into a solution for this task.

----------------------------------------------------------------------

2.1
- Initially used AI for this. 
- Was not able to make sense of the AI code.
- Discarded AI code and managed to solve it with no AI interference.


2.2
- Went back to review task after learning more. 
- Used notes from lectures and Python Crash Course to understand the AI code and be able to explain it.
- Initially used AI code, but made a mistake when writing the list, and had to go back
to redo it. AI code was therefore removed.
- "Would you like to combine these into a dictionary or sort them as well?"
- Prompt:
- "Yes, I would like to see an example on how to extend the existing code to contain
a dictionary and sort by age (highest to lowest) in addition to sort by name."
As you can see from the entire prompt, the AI also combines the lists to a dictionary, and sorts the
dictionaries by age (highest to lowest) and by name (alphabetically)

2.3
- AI was not used when I went back to review the task. I made use of notes from lectures and task help,
in addition to using the Python Crash Course.


2.4
- Redid this task as well due to my mistake.
* Copilot.
- prompt:
- (connected to prompt initially used in 2.2, but was later rewritten and AI Code deleted)
"Yes, I would like to see an example on how to extend the existing code to contain a dictionary 
and sort by age (highest to lowest) in addition to sort by name."
- While being mostly AI generated, this assignment led me down a rabbithole where
I learned a lot about lambda.


2.5
- Reviewed 4 times (once with advisor) in an attempt to get rid of the parentheses.
- Revisited one last time where I turned to Copilot for an explanation:
* Copilot:
- "This list: name_age_list = ["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]<br>
Turn it into a dictionary. <br>(__added this to prompt to see if I had done this correctly.__)
<br>Then convert the dictionary to a list. <br>(__To see if I made a mistake doing this__)
<br>Then make it print an output that looks like this: (__Specified how the task wanted the output to look__)<br>
['Anna': 25, 'Bjørn': 30, 'Cecilie': 28, 'Tor': 24]
<br>Explain each step briefly."<br>(__To fully understand the code and how it works__)

- Previous Prompts (connected to original prompt from 2.1): 
- "Yes, I would like to see an example on how to extend the existing code to contain a
dictionary and sort by age (highest to lowest) in addition to sort by name."
- AI code used for learning.


2.6
No AI use. I reviewed notes from lectures and previous excercises to solve this task.

----------------------------------------------------------------------

3.1
- Revised:
- Rewrote code with the use of ipaddress module.
- My code did not work, so I eventually had to turn to Copilot for help.
* Copilot AI:
- Prompt:
- "Why is this function not working?
* def valid_ip(ip_input):    
    try:
        ip = ipaddress.ip_address(ip_input)
        ip_input = input("Enter ip address: ")
        print(ip)
    except ValueError:
        print("Invalid characters. Use numbers from 0 - 255")
        if ip_input.isip():
            return True
        else:
            return False"
- Copilot then explained my errors and explained why my code did not work.


3.2
- No AI use, only Python Crash Course and the web page I have documented in
"documentation.md"


3.3
- Revised:
- I can not seem to find the conversation I had with Copilot about this
in order to verify that I have all the info here.
- I was initially able to solve the task using the information
documented in "documentation.md", but during revision I noticed
I had not made the program into a function. When I did it no longer
worked, so I asked Copilot for help.
* Copilot:
- Prompt:
- "Why is this code not working?

"from base64 import b16encode

rgb_input1 = input("Enter first RGB value: (ex: 205)")
rgb_input2 = input("Enter second RGB value: (ex: 92)")
rgb_input3 = input("Enter third RGB value: (ex: 92)")

def rgb_to_hex():
    try:

        rgb_input1 = int(rgb_input1)
        rgb_input2 = int(rgb_input2)
        rgb_input3 = int(rgb_input3)
        rgb_triplet = (rgb_input1, rgb_input2, rgb_input3)
        print("Hex code:")
        print(b'#'+b16encode(bytes(rgb_triplet)))

    except ValueError:
        print("Invalid input, please stay in RGB range between 0 and 255")

rgb_to_hex()"

- Copilot explained the errors and produced an improved version.


3.4
- Copilot AI.
* Prompts:
- "I have an assignment that goes like this:
Create a function that takes another function as a parameter, some arguments and an expected result,
and returns true if the actual result matches the expected result, false otherwise.
Can you give me an example of something like this?"
- "Can I see this code with a more understandable example"
* Replies:
- "Of course! Let's use a real-world example to make it easier to understand.
- Imagine you have a function that calculates the area of a rectangle. You want to test if this
function gives the correct result when you give it a width and height.
- Here’s how you could write that in Python:"

----------------------------------------------------------------------

4.1
- Revised
- Rewritten to use pathlib instead of os.
- The AI code was mostly deleted, but I reused parts of it,
in addition to parts of code created during lectures.
- Throughout I did pass some smaller questions to the AI, which I was not sure if I
had to include in this documentation.
* Copilot:
- Prompts:
"How to rewrite this using pathlib Path instead of os?
     File name creation:
    file_extensions = ["txt", "csv", "log"]
    for _ in range(number_of_files):
        filename = "".join(random.choice(string.ascii_lowercase) for amount in range(8))
        extension = random.choice(file_extensions)
        full_file_name = filename + "." + extension
        file_path = os.path.join(new_directory, full_file_name)"


4.2
* Copilot AI

>>The conversation I had with Copilot about this assignment has vanished.
> I can't find it, and Copilot has no access. However, I managed to grab 
> some information from the bot eventually. I will post it here:
> 

> 🔧 Key Points from Our Discussion
>
> Custom Module Usage:
>
>You used create_dir from your own module:
modules_local.file_management_using_pathlib.
We confirmed that this function wraps Path.mkdir(parents=True, exist_ok=True) to safely create directories.

>Directory Structure:
>
>You wanted to sort files from a "Files" directory into a "SortedFiles" subdirectory.
We discussed how to define subfolders for .txt, .csv, and .log files.

>Error Handling:
>
>You added a try-except block to catch FileNotFoundError, though we noted that Path("Files") won’t raise this error unless you explicitly try to open a file.

>File Sorting Logic:
>
>We walked through how to:
>
>Iterate over files in base_dir.
Check file extensions.
Move files to the correct subfolder using file.rename(target_path).

>Testing and Debugging:
>
>You ran the code and printed paths to verify that files were being moved correctly.
We discussed how to inspect the contents of "SortedFiles" after sorting.

>Future Improvements:
>
>You mentioned possibly expanding the extension mapping or making it dynamic.
We briefly touched on logging or adding a GUI later.

----------------------------------------------------------------------
5.1
- Revised.
- Rewrote the code.
- Initially AI Code.
- Only partially AI now.
* Initial prompt was the entire block of text from 5 - 5.1.
- During rewrite I asked only for some assistance from AI.
- 

5.2
Copilot AI.
Code partially copied from AI, partially made up from the contents from 5.1.
Prompts:
"“Based on the previous code you created, I need to write a function that 
counts how many books of each genre have been loaned out.”
“I still need the try except block. Can you repeat the code but keep the try except block?”
“I would like to add an exception that catches numerical values in the genre and skips them.”
“Why is this code not omitting the result '10/06/2024' from the results?”
(You shared your code and asked why a date-like value was still being included.)
“Why is this code not omitting the result '10/06/2024' from results?”
(You shared a revised version of the code and asked again why the issue persisted.)
“It works now!”
(You confirmed the fix was successful.)

5.3
- Copilot AI.
* Prompt:
- "Why is my code returning an empty directory for "extend_days"? (...my full code)"
* Response:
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



<!-- AI ISSUES -->
## AI Issues
During the period of time since I began working with the Arbeidskrav1, <br>
I have resorted to ask AI for help with solving things.<br>
I have mostly made sure to quickly add such info to my documentation, <br>
but on the evening of 23/09/2025 something happened with Copilot.<br>
I was sorting through the conversations in order to name the conversations<br>
to make things easier to find.<br>
During this process I, for some reason, decided to click "Pin" in the right<br>
pane where the list of conversations is located. After I did this, the pane was<br>
moved to the left and changed its behavior. I then noticed there were several<br>
conversations I could no longer find even by searching for keywords I know<br>
were used in the conversation.<br>
This gave me some trouble with documenting AI use for more than one <br>
task, as I was going through everything trying to tidy it up. <br>
I am not sure how to re-create these conversations as I was more tuned in on<br>
solving any errors and learning the code than I was on remembering which prompts
I used and which parts of the code I needed help with.<br>
If nothing else, this has taught me a valuable lesson about using AI and <br>
what can possibly go wrong (like losing entire conversations before they've been
properly documented).<br>
I have tried explaining this to the best of my ability in the documentation <br>
and I hope that can suffice for this entry assignment. If not, I will have to <br>
attempt recreating these conversations.



<!-- CONTRIBUTING -->
## Contributing

I used a README template from othneildrew: https://github.com/othneildrew/Best-README-Template <br>
It was recommended to me by Kutimo: https://github.com/Kutimo/

<p align="right">(<a href="#readme-top">back to top</a>)</p>






<!-- Improved compatibility of back to top link: See: https://github.com/othneildrew/Best-README-Template/pull/73 -->
<a name="readme-top"></a>
<!--
*** Thanks for checking out the Best-README-Template. If you have a suggestion
*** that would make this better, please fork the repo and create a pull request
*** or simply open an issue with the tag "enhancement".
*** Don't forget to give the project a star!
*** Thanks again! Now go create something AMAZING! :D
-->
