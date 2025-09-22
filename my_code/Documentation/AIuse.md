Documentation for AI usage during this assignment:

Not directly related to the Arbeidskrav, but I asked copilot
how I should set up my __init__.py file in order to make imports
smoother and more user friendly. I did not copy a reply, I only
followed simple instructions as to how it should be built in order
achieve what I wanted.

1.1:
No AI usage.

1.2:
No AI usage.

1.3:
Google search generated (Google AI) (initially, I did go back to review the task later)
Prompt used:
"python how to generate multiplication table from user input"
Code was pasted as a whole from the AI.
The input variable was added and named manually.

1.4:
#CoPilot AI was used to solve this task.
Code was pasted from the AI, but I have made some changes to it after revieweing it later on.
Prompt used:
"I need help writing a code that does the following: Swap two elements in a given list.
(list: apple, banana, orange, grap, kiwi)
Program should ask the user for two indices that indicate which two elements in the list should be swapped.
The program should then print the updated list in a readable format."

1.5:
I originally asked AI for help, but then we did a similar example with Andreas and Marcus, which I
was able to translate into a solution for this task, so I omitted the entire block of code from the
AI, and reused the code from the lecture/help session with them.

----------------------------------------------------------------------

2.1
Initially I used AI for this task, but I was not able to understand or explain the code,
so I omitted all AI code and attempted to solve it with no AI interference.
From what I can tell, the program does what is asked, albeit not very advanced.

2.2
Went back to review task after learning more. I used notes from 
lectures and Python Crash Course to understand the AI code and be able to explain it.
Copilot AI.
Prompt:
"How would you solve this in python? "Take a list where text and numbers are placed in pairs with names and
ages like this:
#["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]
#Write a program that splits this list into two separate lists, a list for names and a list for ages.""
#Copilot asks:
"This works because the names and ages alternate in the list.
#Would you like to combine these into a dictionary or sort them as well?"
#My prompt:
"Yes, I would like to see an example on how to extend the existing code to contain
a dictionary and sort by age
#(highest to lowest) in addition to sort by name."
As you can see from the entire prompt, the AI also combines the lists to a dictionary, and sorts the
dictionaries by age (highest to lowest) and by name (alphabetically)

2.3
AI was not used when I went back to review the task. I made use of notes from lectures and task help,
in addition to using the Python Crash Course.
AI was used when I initially tried to solve the task with my error (the tuples). All info about this
and the actual code is in the file "namelistsolvedwithtuples.py".

2.4
I redid this task as well due to my mistake. Code with tuples in file "namelistsolvedwithtuples.py"
along with AI prompts.
Copilot:
prompt: (same as the one from 2.1): "Yes, I would like to see an example on how to extend the
existing code to contain a dictionary and sort by age (highest to lowest) in addition to sort by name."

2.5
Copilot: Prompts (same as the last one from 2.1): "Yes, I would like to see an example on how to extend the existing code to contain
a dictionary and sort by age (highest to lowest) in addition to sort by name."

2.6
No AI use. I reviewed notes from lectures and previous excercises to solve this task.

----------------------------------------------------------------------

3.1
Revised:
Rewrote code with the use of ipaddress module.
My code did not work, so I had to turn to Copilot for help.
Copilot AI:
Prompt:
"Why is this function not working?
def valid_ip(ip_input):    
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
Copilot then explained my errors and explained why my code 
did not work.

3.2
No AI use, only Python Crash Course and the
web page I have documented in "documentation.md"

3.3
Revised:
CoPilot AI. Code copied and pasted.
I was initially able to solve the task using the information
documented in "documentation.md", but during revision I noticed
I had not made the program into a function. When I did it no longer
worked, so I asked Copilot for help.
Prompt:
"Why is this code not working?

from base64 import b16encode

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

Copilot explained the errors and produced an improved version.


3.4
Copilot AI.
Prompt:
"I have an assignment that goes like this:
Create a function that takes another function as a parameter, some arguments and an expected result,
and returns true if the actual result matches the expected result, false otherwise.
Can you give me an example of something like this?"
"Can I see this code with a more understandable example"
Reply:
"Of course! Let's use a real-world example to make it easier to understand.
Imagine you have a function that calculates the area of a rectangle. You want to test if this
function gives the correct result when you give it a width and height.
Here’s how you could write that in Python:"

----------------------------------------------------------------------

4.1
CoPilot:
Prompts:
"In Python, can you give me a simple example on how to create a directory called "Files"
and add a simple text file to it called "text_file.txt"?"
This code was not used in the solution. I just wanted to see what it
would look like in its most basic form.
Prompt:
"How can I write this as a function?"
This code was not used in the solution. I just wanted to extend it to see
what it would look like wrapped as a function.
Prompt:
"Can we limit this function to only create a directory, and take the name
for the directory as an argument?"
This code was not used in solution. Only for learning purposes to study
how it is built.
Prompt:
"How can I write this code in order to create different file
types in a directory?"
This code was copied and pasted from the AI as I got errors when trying
to write it manually.

The AI code was then set aside once I had studied the topic closer, and I rewrote
it by using parts of the AI code, and parts of code created during lectures.
The original AI code is stored in directory /Oppgave4/ai_code_used_for_learning.py
Throughout I did pass some smaller questions to the AI, which I was not sure if I
had to include in this documentation.

Rewritten to use pathlib instead of os. Rewrote code.
Needed some help rewriting parts of it
as I wasn't sure how to rewrite the code in the prompt below to use pathlib and not os.
Copilot:
Prompts:
"How to rewrite this using pathlib Path instead of os?

# File name creation:
    file_extensions = ["txt", "csv", "log"]
    for _ in range(number_of_files):
        filename = "".join(random.choice(string.ascii_lowercase) for amount in range(8))
        extension = random.choice(file_extensions)
        full_file_name = filename + "." + extension
        file_path = os.path.join(new_directory, full_file_name)"

4.2


----------------------------------------------------------------------
5.1
CoPilot AI.
Prompt:
The entirety of text describing task 5, including
the text that describes task 5.1.
"Please rewrite the code to include the module os."
"Can I have the same code, only in English? (the contents of the csv file is in Norwegian,
so that has to stay the same.)"
I then copied the AI Code and ran it to see if it worked.
I also asked Copilot to create an informative .pdf explaining the code in its
entirety so that I can study it.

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
In this task I used only the following from Copilot:
Prompt:
"Why is my code returning an empty directory for "extend_days"? (...my full code)"
Response:
"Thanks for sharing your code, Sandra! The issue is likely caused by reading the CSV file twice using 
the same reader object. Once you've iterated over reader to populate loan_period, it's exhausted, so the second 
loop for extend_days doesn't run."
"Key Fixes:
-Use reader = csv.reader(csv_file) directly on the file object.
-Process both loan and extend_day inside the same loop.
-Avoid reading the file with path.read_text().splitlines() — that’s unnecessary when using csv.reader."
I did not copy the code. I only noticed what Copilot told me and made the changes manually.

5.4
- Code reused from 5.2, which was AI generated.
- Rewrote code, but asked Copilot for help when I ran into errors.
- The prompts are very long as I passed copilot the full tracebacks
- 


5.5