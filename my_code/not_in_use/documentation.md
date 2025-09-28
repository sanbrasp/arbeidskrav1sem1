## Oppgave 1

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

## Oppgave 2:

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

## Oppgave 3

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

## Oppgave 4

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

## Oppgave 5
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

----------------------------------------------------------------------------------------
