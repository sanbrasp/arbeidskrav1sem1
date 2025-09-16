## Oppgave 3.1 - 3.4 -- Funksjoner -- Sandra N Brattli-Aspvik, Backend Programmering
#Oppgave 3.1
#Lag en funksjon som tar inn en streng og sjekker om det er en gyldig
#IPv4-adresse. En gyldig IPv4-adresse har fire deler atskilt med punktum
#(_), der hver del er et heltall mellom 0 og 255. Funksjonen skal returnere
#True hvis det er en gyldig adresse, og False ellers. Eksempel:
#Input: "192.168.0.1" → Output: True
#Input: "256.100.50.0" → Output: False
import ipaddress
try:
    ip_input = (input("Input IP address separated by '.' (000.000.000.000): "))
    ipaddress.ip_network(ip_input)
except ValueError:
    print("Invalid IP address.")
print(ip_input)


#Alternative AI Generated code without importing ipaddress:
#AI CODE
#prompts the user for input

ip = input("Enter an IPv4 address: ")

def is_valid_ipv4(ip):
    """creates a function for checking the ip address"""
    try:#try block to handle exceptions
        return all(0 <= int(part) <= 255 and part == str(int(part)) for part in ip.split(".")) and ip.count(".") == 3

    except ValueError:
        print("False")

if is_valid_ipv4(ip):
    print("True")
else:
    print("False")

## The above code as explained by the AI:
#ip.split(".") Splits the IP string into parts using the dot (.) as a separator.
# Example: "192.168.1.1" becomes ["192", "168", "1", "1"].
#for part in ip.split(".") Loops through each of the 4 parts of the IP address.
#int(part) Converts the string part to an integer. If this fails (e.g., the part is "abc"), it raises a ValueError,
# which is caught by the except.
#0 <= int(part) <= 255 Checks that the number is within the valid IPv4 range (0 to 255).
#part == str(int(part)) Ensures there are no leading zeros. For example, "01" becomes 1 when converted to an integer,
# but "01" != "1" — so it's invalid.
#all(...) Ensures all parts of the IP address pass the checks above.
#ip.count(".") == 3 Ensures there are exactly 3 dots, meaning 4 parts total.
#except ValueError: If any part of the IP address can't be converted to an integer,
# this catches the error and returns False.
#if is_valid_ipv4(ip): Calls the validation function with the user input.
#print(...) Prints whether the IP address is valid or not.
#   Summary of What It Checks:
# The IP has exactly 4 parts separated by dots.
# Each part is a number between 0 and 255.
# Each part has no leading zeros.
# All parts are numeric (no letters or symbols).

#----------------------------------------------------------------------

#Oppgave 3.2
#Lag en funksjon som tar inn to datoer som strenger p˚a formatet “dd/mm/yyyy”
#og returnerer antall dager mellom dem. Hvis den første datoen er senere enn
#den andre, skal funksjonen fortsatt returnere antall dager (positivt tall).
#Eksempel:
#Input: "21/11/2024", "01/01/2024" → Output: 325 dager
from datetime import datetime

date_input_1 = input("Input date in format dd/mm/yyyy: ")
date_input_2 = input("Input date in format dd/mm/yyyy: ")
date_1_converted = datetime.strptime(date_input_1, "%d/%m/%Y")
date_2_converted = datetime.strptime(date_input_2, "%d/%m/%Y")
absolute_value = abs(date_1_converted - date_2_converted)
print (absolute_value)

#----------------------------------------------------------------------

#Oppgave 3.3
#I dataprogrammering brukes fargekoder ofte for˚a representere farger i brukergrensesnitt
#og grafikk. To vanlige m˚ater ˚a representere farger p˚a er:
#1. Hex-kode: En fargekode som starter med # og best˚ar av seks tegn
#som representerer de røde, grønne og bl˚a komponentene i fargen (for
#eksempel #CD5C5C). Hver komponent har to tegn (heksadesimalt),
#hvor:
#• CD representerer rødt (r),
#• 5C representerer rødt (g), og
#• 5C representerer bl˚att (b),
#2. RGB-kode: En fargekode representert som tre heltall, ´en for hver
#fargekomponent (rød, grønn, bl˚a). For eksempel: rgb(205, 92, 92).
#Convert RGB to hex

##Lag en funksjon rgb to hex som tar inn tre heltall (for eksempel red=205,
#green=92, blue=92) og returnerer tilsvarende Hex-kode som en streng (for
#eksempel "#CD5C5C"). Legg ogs˚a til passende feilmelding om red, blue eller
#green parametere har ugyldig verdi.
from base64 import b16encode

try:
    rgb_input1 = input("Enter first RGB value: ")
    rgb_input2 = input("Enter second RGB value: ")
    rgb_input3 = input("Enter third RGB value: ")
    rgb_input1 = int(rgb_input1)
    rgb_input2 = int(rgb_input2)
    rgb_input3 = int(rgb_input3)
    rgb_triplet = (rgb_input1, rgb_input2, rgb_input3)

    print(b'#'+b16encode(bytes(rgb_triplet)))

except ValueError:
    print("Invalid input, please stay in RGB range between 0 and 255")

#----------------------------------------------------------------------

#Oppgave 3.4
#Lag en funksjon som tar en annen funksjon som parameter, noen argumenter
#og et forventet resultat, og som returnerer sant hvis det faktiske resultatet
#stemmer overens med det forventede resultatet, ellers usant.
#AI Code:
# This is the function we want to test
def calculate_area(width, height):
    return width * height

# This is the test function
def test_function(func, args, expected_result):
    actual_result = func(*args)
    return actual_result == expected_result

# Now let's test it
# We expect the area of a rectangle with width=5 and height=3 to be 15
result = test_function(calculate_area, (5, 3), 15)
print("Test passed:", result)  # Output: Test passed: True

# Another test with wrong expected result
result = test_function(calculate_area, (5, 3), 12)
print("Test passed:", result)  # Output: Test passed: False

#----------------------------------------------------------------------
#AI Use documented in Documentation - "AIuse.md"
#Other documentation in Documentation . "documentation.md"