Oppgave 1
1.1
Checked examples done during lectures and from Python Crash Course to solve this task.
From what I derived and understood from the task text, I was supposed to make the program output
every number from 1, and until and including the number that the user input.

1.2
I have no comments for this task. It seemed to be pretty straightforward.

1.3
Went back to look at this task anew after studying Python Crash Course book, and added comments
to prove that I understand what the code is doing. I also wanted to check if I should set it up in a
different way, but as I was able to fully understand the code I already had, and could explain it,
I decided to keep it as I thought it looked neat. I made some changes to some variable names, and added
comments.

1.4
Went back to review task.
Read through every line of code, and added comments to explain what the code is doing. As it was
written by AI (I have made some changes to it), it was necessary for me to make sure I could explain
the code and what it was doing.
I also used examples from previous lectures and task assistance with Marcus and Andreas.

1.5
Andreas and Marcus presented a similar code to this, so I was able to use that code and 
translate it into what I needed. They made an addition interval, where as I needed a multiplication
interval.
I initially used AI for this task, but during review I decided to apply the code from the example that
Marcus and Andreas showed us, as I could make more sense of that one than the AI one.

----------------------------------------------------------------------------------------

Oppgave 2:
2.1
Initially I used AI but omitted all of the AI code (explained in AIuse.md)
I started fresh and tried to solve the task without importing datetime to the best of my 
capabilities.
I tried looking online for some help, but none of what I found was suitable for my task as it all
involved importing functions, and I wanted to solve it without using imports like we have been
recommended to do.

2.2
Went back to redo task later on, and used my notes from previous lectures and Python Crash Course to
solve the task.
A while later I got to task 2.6 and realized I had made an error here, where I had only printed the
slices that contained name, and age, instead of making new lists containing those values.
I rectified this.

2.3
Went back to review after learning more.
Added comments to explain the code.
When I went back to solve the correct task (lists, not tuples), I used notes from lectures and Python
Crash Course for help with solving it.

2.4
Revisited:
While the code is AI generated, I have spent about an hour studying and practicing lambda, so that I 
would be able to explain the code. I have added comments explaining the code.

2.5
Used lambda to sort for key (name). Used previous examples from lectures and task help to solve
it this way. The task was difficult to understand as I believe there is an error in the text,
so I have solved from what I was able to understand from the text.

2.6
This task revealed to me that I had made an error in task 2.2, so I redid that and made two actual
lists instead of just printing the names and ages.
I then looked through my notes from lectures and task help to solve the task.

----------------------------------------------------------------------------------------

Oppgave 3
3.1
https://docs.python.org/3/howto/ipaddress.html for reading about the ipaddress module
Google search: "why do i get syntax error when I try to use except valueerror in python"
Reading the AI info at the top of the screen I realized I forgot to add a try block before
adding except valueerror. This fixed my problem. Not sure if this is AI use so I will add it to
both pieces of documentation.
I have also attempted to solve the task without importing ipaddress, but I had to ask Copilot AI
to write the code for me, and it was still too advanced for me to understand, so I added comments
from the AI explaining every step of the code.

3.2
https://www.datacamp.com/tutorial/python-absolute-value-a-quick-tutorial?dc_referrer=https%3A%2F%2Fwww.google.com%2F
Checked this link to find out how to make the program
print a positive number of days regardless of the inputs. Absolute values.
I also used "Python Crash Course" for information about the datetime module.

3.3
https://stackoverflow.com/questions/3380726/converting-an-rgb-color-tuple-to-a-hexidecimal-string
https://stackoverflow.com/a/63569129/31359168
The above links for help as I couldn't find anything about converting RGB to Hex in
Python Crash Course.
I used Python Crash Course to find out how to convert str to int in order to make the program work
properly.
https://www.geeksforgeeks.org/python/base64-b16encode-in-python/
Someone in the first links mentioned base64 and b16encode for converting RGB to Hex and I used
the above link to read up on the usage.
https://stackoverflow.com/questions/8908287/why-do-i-need-b-to-encode-a-string-with-base64
https://stackoverflow.com/a/8909233/31359168
The contents of the link above I used to figure out why there is a "b" in my print when using
this method for converting RGB to Hex. I could not get it ecoded to print without the "b".

3.4
The task was a little sensory overload with its message, so I ran it through the AI in order to 
more easily break it down and understand what it said. I will ask for some help with this one to
wrap my head around it.

----------------------------------------------------------------------------------------

4.1
https://docs.python.org/3/library/string.html#module-string
Read up on the string module and how to use from the link above.
https://stackoverflow.com/questions/18319101/whats-the-best-way-to-generate-random-strings-of-a-specific-length-in-python
The above link for the purpose of learning some tips and tricks from a
post that almost exactly matched what I was trying to do.
I could not find a similar function for using UTF-8, which is why I stuck
with ASCII.
https://www.w3schools.com/python/ref_os_makedirs.asp
Used for reading about the module os and its usage options.
Revisited the task after originally having had to check in with AI for an example
on how to solve it. Between then and now I have read more from Python Crash Course
as well as looked at examples from lectures, which allowed me to set the AI-code
aside and rewrite it using resources from the book, previous lectures, and the 
AI-code as means to learn.
I decided to organize the task into bite-sized parts.
I first created code that created a directory. I then wrote the code as a function,
and created a module to store the function.
Then I wrote code to create random filenames of a given amount with a set char.length
of 8, which is one of the places where I had to check with the AI code to solve.
Then I wrote this code as a function and stored it in the module.
When I was left with two functions, I got started on writing code that would
generate these random files into the folder I'd specified.
I had to check in with the AI to ask why my code did not generate files into the
folder, as I wasn't sure my suspicions were correct. I had indeed forgot to 
write the process that actually creates the file. with open(filename) etc...
I rectified this, and tested that the code really generated files.
I then got on the task of stitching my functions together into one function.
I did not use AI for this part.
Code was then tested, and I also tested importing the function from the module.

4.2
https://www.w3schools.com/python/ref_os_walk.asp
Read about how to use os.walk to traverse the directory and
any sub directories. I also used it to separate files and dirs
into lists.
https://www.w3schools.com/python/ref_os_chdir.asp
Read up on the options of the os.module and found that
os.chdir was what I was looking for in order to create a new
directory in my "Files" folder.


----------------------------------------------------------------------------------------

5.1
I have spent 6 hours trying and failing to solve this task with no AI help.
I tried looking up hints and help in forums, and made some attempts at using what I've learned
until now in order to solve.
Eventually I decided to give CoPilot the entire text block from task 5 - 5.1 and see what
it would come up with. It turned out I had the right idea already, as the code from Copilot was
very similar to what I had written myself. I must've just had some typo or indentation error 
somewhere, in addition to not importing csv module, that caused my own program to output strange things that I did not ask for.
Still, I was on the right path, just some minor errors, and I will be using the documentation that
I had Copilot create for me to study the entire code and learn from it.
Imported modules to handle csv and os for file handling.

5.2
I reused large portions of the code from 5.1 to make the function. The code from 5.1 is, as
documented, AI generated, so the code in the function in 5.2 is also AI generated, but not
copy/pasted as I wrote the additions manually and used my own naming scheme. I also worked out where
to place the code in relation to the rest of it myself.
Imported libraries/modules:
import csv - to handle csv file.
import os - to handle file handling.
from collections import defaultdict - to simplify creation of dictionary
from datetime import datetime - to handle csv file error where a date-like value appeared in the
"genre" column.

5.3

5.4

5.5

----------------------------------------------------------------------------------------