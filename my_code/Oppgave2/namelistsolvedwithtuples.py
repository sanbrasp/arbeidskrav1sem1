#2.2
name_age_list = [("Cecilie",28), ("Bjørn",30), ("Tor", 24), ("Anna", 25)]
key_tuple, value_tuple = zip(*name_age_list)
print(*key_tuple, sep=", ")
print(*value_tuple, sep=", ")

#Copilot: Prompts: "How would you solve this in python? "Take a list where text and numbers are placed in pairs with names and ages like this:
#["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]
#Write a program that splits this list into two separate lists, a list for names and a list for ages.""
#Copilot asks: "This works because the names and ages alternate in the list.
#Would you like to combine these into a dictionary or sort them as well?"
#My prompt: "Yes, I would like to see an example on how to extend the existing code to contain a dictionary and sort by age
#(highest to lowest) in addition to sort by name."
#(this prompt follows through the next tasks as well)

#I made a mistake in this task that followed the rest of the tasks that were using the same list.
#I accidentally made them into tuples, which was not intended in the task. I spent some time on these, so therefore
#I've decided to keep them in this project, but not in the main file.

#2.3
name_age_list = [("Cecilie", 28), ("Bjørn", 30), ("Tor", 24), ("Anna", 25)]
# Convert list to dictionary
age_dict = {name: age for name, age in name_age_list}
# Print each entry in the desired format
for name, age in age_dict.items():
    print(f"{name} is {age} years old")

#Copilot was used when I tried to solve the task with my error (making tuples) included.

#Following lines from where I kept solving tasks based on my original error:
#Copilot AI. Prompt: """I need help creating a python code that does the following:
#From the lists [("Cecilie",28), ("Bjørn",30), ("Tor", 24), ("Anna", 25)] create a dictionary where text values
#from the list of names become keys and numeric values from the list of ages become
#values. Print the contents of this dictionary in the format:
#"Cecilie is 25 years old"
#"Bjørn is 30 years old"""
#Code copied from AI and tested.
#I had forgotten to create a dict in the process. I got it to print,
#but either by typing the code over and over (to get the correct print),
#or only getting the first sentence in an endless loop, which is why I turned to AI for assistance.
#I also redid this task without the parentheses, but chose to keep both solutions in the project for
#later reference and learning.
#Copilot: Prompts (same as the last one from 2.1): "Yes, I would like to see an example on how to extend the existing code to contain
#a dictionary and sort by age (highest to lowest) in addition to sort by name."

#2.4
#My error still follows:
#Copilot.
#Prompt: "I need help with writing a code that does this:
#Based on the lists [("Cecilie",28), ("Bjørn",30), ("Tor", 24), ("Anna", 25)] Write a program that sorts this
#dictionary by age, with the oldest first. Print the result."
#Code copied from AI. I almost had it withtout AI,
#but I had some confusion in the lambda line that 
#caused issues.
name_age_list = [("Cecilie", 28), ("Bjørn", 30), ("Tor", 24), ("Anna", 25)]
name_age_list_sorted = sorted(name_age_list, key=lambda x: x[1], reverse=True)
for name, age in name_age_list_sorted:
    print(f"{name} is {age} years old.")
