# Oppgave 2.1 - 2.6 -- Datastrukturer -- Sandra N Brattli-Aspvik, Backend Programmering
# Oppgave 2.1
#"Skriv et program som leser inn en dato i formatet “dd/mm/yyyy” fra
#brukeren. Programmet skal deretter sjekke om datoen er gyldig. Hvis datoen
#er ugyldig, skal programmet skrive en passende feilmelding."

#Get user input:
try:
    day_input = input("Enter day number: ")
    month_input = input("Enter month number: ")
    year_input = input("Enter year number: (YYYY) ")

    #Convert string to integer:
    day_input = int(day_input)
    month_input = int(month_input)
    year_input = int(year_input)

    #Combine user input into a format that looks like a date:
    date = day_input, month_input, year_input


    if (day_input) > 31:
        print("Invalid amount of days! Try again!")
    if month_input > 12:
        print("Invalid amount of months! Try again!")
    if year_input > 3000:
        print("Do you live in the future? Year input too high. Try again!")

    #Print the date to see if it looks right
    print(*date, sep=".", )#I used the * to get a nicer print. Readability matters.
except ValueError:
    print("Invalid characters. Please use numbers.")
    
#----------------------------------------------------------------------

#Oppgave 2.2
#Ta utgangspunkt i en liste der tekst og tall er plassert parvis med navn og
#alder slik:
#["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]
#Skriv et program som splitter denne listen i to separert lister, en liste for
#navn og en liste for alder.

name_age_list = ["Cecilie",28, "Bjørn",30, "Tor", 24, "Anna", 25]
names_list = (name_age_list[0::2])
age_list = (name_age_list[1::2])

print(*names_list, age_list, sep=", ")

#----------------------------------------------------------------------
#Oppgave 2.3
#Ta utgangspunkt i listene fra Oppgave 2.2 og lag en dictionary der tekstverdier
#fra listen med navn blir nøkler og tallverdiene fra listen med alder blir (keys and values)
#verdier. Skriv ut innholdet av denne dictionary p˚a formatet:
#"Cecilie er 25 ˚ar"
#"Bjørn er 30 ˚ar"

name_age_list = ["Cecilie",28, "Bjørn",30, "Tor", 24, "Anna", 25]
print(name_age_list[0::2])#prints indexes for our key values
print(name_age_list[1::2])#prints indexes for our value values

#Specifies which indexes are names, and which are numbers:
names = name_age_list[0::2]#starts at index 0, skips every other (name starts at index 0)
ages = name_age_list[1::2]#starts at index 1, skips every other (age starts at index 1)

name_age_dict = dict(zip(names, ages))#Creates the dictionary which gives us key=name og value=age values.
for name, age in name_age_dict.items():#Loops through the keys and values (name and age)
    print(f"{name} is {age} years old")#prints out each key-value pair in a nice, readable format.

#----------------------------------------------------------------------

#Oppgave 2.4
#Skriv et program som sorterer denne dictionary etter alder hvor den eldste
#skal være først. Skriv ut resultatet.

name_age_list = ["Cecilie",28, "Bjørn",30, "Tor", 24, "Anna", 25]
print(name_age_list[0::2])#prints indexes for our key values
print(name_age_list[1::2])#prints indexes for our value values

#Specifies which indexes are names, and which are numbers:
names = name_age_list[0::2]#starts at index 0, skips every other (name starts at index 0)
ages = name_age_list[1::2]#starts at index 1, skips every other (age starts at index 1)

name_age_dict = dict(zip(names, ages))#Creates the dictionary which gives us key=name og value=age values.
for name, age in name_age_dict.items():#Loops through the keys and values (name and age)
    print(f"{name} is {age} years old")#prints out each key-value pair in a nice, readable format.

#This is where 2.4 actually starts: (This is AI code)

#I make a new variable called sorted_by_age
# - Using lambda, I tell the program to sort through the dictionary items, and sort the items, using index 1,
# which is age:
sorted_by_age = dict(sorted(name_age_dict.items(), key=lambda item: item[1], reverse=True))
# I add reverse=True to get the descending order.
print("Sorted by age (descending):")
for name, age in sorted_by_age.items():#looping through the now sorted by value (age) and reversed contents:
    print(f"{name} is {age} years old")

#----------------------------------------------------------------------
#Oppgave 2.5
#Ta utgangspunktet i dictionary som er sortert p˚a navn i Oppgave 2.4 og
#lag en ny liste med disse verdiene slik at listen f˚ar samme format som den i
#Oppgave 2.2, men sortert p˚a navn.
#["Anna", 25, "Bjørn", 30, "Cecilie", 28, "Tor", 24]
name_age_list = ["Cecilie", 28, "Bjørn", 30, "Tor", 24, "Anna", 25]
names = name_age_list[0::2]
ages = name_age_list[1::2]
name_age_dict = dict(zip(names, ages))
sorted_by_name = dict(sorted(name_age_dict.items(), key=lambda item: item[0]))
print("Sorted by name:")
print(sorted_by_name)#Output={'Anna': 25, 'Bjørn': 30, 'Cecilie': 28, 'Tor': 24}

#----------------------------------------------------------------------
#2.6
#Konverter datasettet fra Oppgave 2.2 til en liste av dictionaries med formatet: {"navn": "Cecilie", "alder": 28}
name_age_list = ["Cecilie",28, "Bjørn",30, "Tor", 24, "Anna", 25]
names_list = (name_age_list[0::2])
age_list = (name_age_list[1::2])

name_age_dict = dict(zip(names_list, age_list))
for name, age in name_age_dict.items():
    print(f"{name} is {age} years old")