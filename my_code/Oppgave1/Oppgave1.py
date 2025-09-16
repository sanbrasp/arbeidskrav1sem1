#Oppgaver 1.1 til 1.5 -- Grunnprogrammering -- Sandra N Brattli-Aspvik, Backend Programmering

#Oppgave 1.1
#Lag et program som ber brukeren om ˚a skrive inn et positivt heltall (int)
#og finner summen av alle tall fra 1 til dette tallet (inkluder ogs˚a tallet i
#summen). Summen skal beregnes ved hjelp av en for-løkke.

#   - ask for integer
#   - sum all numbers from 1 to input (including input)
#   - use for loop
int_input =int(input("Input a positive integer: "))
#int input because we are working with numbers, instead of converting string to input after.
for i in range(int_input):#looping through numbers
#from 1 to input.
    print(i+1)


#-----------------------------------------------------------------------------------
#Oppgave 1.2
#Skriv et program som ber brukeren skrive inn to setninger. Programmet
#skal deretter sammenligne lengden p˚a de to setningene og skrive ut hvilken
#som er lengst og antall karakterer det er i denne setningen.

sentence_1 = input("Type a random sentence: ")
sentence_2 = input("Type another random sentence: ")#Asking user to input two sentences.
len(sentence_1)
len(sentence_2)#checking length of sentences.

if len(sentence_1) > len(sentence_2):#if sentence1 is longer than sentence2, do this:
    print(f"The sentence: '{sentence_1}' "#line added due to long line of code
          f"is longer than the sentence: '{sentence_2}' and has {len(sentence_1)} characters.")

else:#if sentence2 is longer than sentence1, or anything else but the first if statement, do this:
    print(f"'{sentence_2}' is longer than '{sentence_1}' and has {len(sentence_2)} characters")


#-----------------------------------------------------------------------------------
#Oppgave 1.3
#Lag et program som ber brukeren skrive inn et tall og genererer multiplikasjonstabellen
#for dette tallet (fra 1 til 10). Eksempel:
#Input: 3
#Output:
#3 * 1
#3 * 2
#3 * 3
#Osv..
mult_input = int(input("Enter a number between 1 - 10, that you wish to multiply from 1 to 10.: "))
for i in range(1, 11):#11 because inclusive 1, exclusive 11
    result = mult_input * i#The result should be the input * the range (1, 11)
    print(f"{mult_input} * {i} = {result}")#For a nicely formatted output that is easy to read and follow, and like the
#task specified

#-----------------------------------------------------------------------------------
#Oppgave 1.4
#Lag et program som bytter plass p˚a to elementer i en gitt liste. Programmet
#skal ta utgangspunkt i følgende liste:
#fruits = ["eple", "banan", "appelsin", "drue", "kiwi"]
#1. Be brukeren om ˚a skrive inn to indekser (input) som angir hvilke
#elementer i listen som skal bytte plass
#2. Bytt plass p˚a elementene som ligger p˚a de angitte indeksene
#3. Skriv ut den oppdaterte listen
#Hvis en eller begge indeksene er ugyldige (ikke i listen), skal programmet gi
#en passende feilmelding

# Initial list
fruit_list = ["apple", "banana", "orange", "grape", "kiwi"]#original list
print(fruit_list)#print the list

# Get indices to swap places from user:
try:
    index1 = int(input("Enter the index of the first element to swap (0-4): "))#user inputs the first idx to move
    index2 = int(input("Enter the index of the second element to swap (0-4): "))#user inputs the second idx to move to

    #Checks if range is valid. If 0 is smaller than or equal to index one, and index one is smaller than the length
    #of fruit_list, AND, 0 is smaller than or equal to index to, and index to is smaller than length of fruit_list:
    if 0 <= index1 < len(fruit_list) and 0 <= index2 < len(fruit_list):
        # Swapping the elements:
        fruit_list[index1], fruit_list[index2] = fruit_list[index2], fruit_list[index1]#Tells the program what to do
        #with the indices that the user puts in.
        print("Updated list:", *fruit_list, sep=", ")#The updated list is printed, to check if the swap worked as
        #intended.
    else:#else statement in case something goes wrong with the input.
        print("Error: Indices must be between 0 and 4.")#Error message if user inputs indexes that are out of range.
except ValueError:#Error handling if the user accidentally inputs letters or symbols instead of integers.
    print("Error: Please enter valid integer indices.")

#-----------------------------------------------------------------------------------
#Oppgave 1.5
#Utvid Oppgave 1.3 slik at brukeren kan angi et intervall [m, n] i stedet for
#1-10, og programmet skriver ut en pent formatert tabell for tallet i hele
#intervallet.
#| 1 | 2 | 3 |
#|- - -|- - -|
#| 1 | 2 | 3 |
#| 2 | 4 | 6 |

#inputs from user:
m = int(input("start på intervallet: "))
n = int(input("slutt på intervallet: "))

#Checks the length for the strings.
width = max(len(str(m + n)), len(str(n + n)))

#Header, and how we want it to look:
#| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
print("|", end="")#end gjør at det fortsetter på samme rad
for j in range(m, n + 1):
    print(str(j).rjust(width), "|", end="")
print()

#Separator/Skillelinje
# |---|---|---|---|---|
print("|", end="")
for _ in range(m, n + 1):
    print("-" * width, "|", end="")
print()

#Rader
#| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |10 |
#|---|---|---|---|---|---|---|---|---|---|
#| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
for i in range(m, n + 1):
    print("|", end="")
    for j in range(m, n +1):
        value = i * j
        print(str(value).rjust(width), "|", end="")
    print()

#-----------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------
# AI use is documented in "Documentation" -> AIuse.md
# Other documentation is in "Documentation" -> documentation.md
