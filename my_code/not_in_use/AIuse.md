## Documentation for AI usage during this assignment:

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
- Not sure if they should be added here.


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
- No AI.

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