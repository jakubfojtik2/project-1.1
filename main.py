import sys
import string
TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]
#uzivatele hesla
registered_users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"}

#login
username = input("username:")
password = input("password:")
if username in registered_users.keys():
    if password == registered_users[username]:
        pass
    else:
        print("Wrong password, terminating the program...")
    print("Unregistered user, terminating the program...")
    sys.exit()

#uzivatel si vybere text k analyzovani
separator = "-"*40 #ciste vyzualni (podle zadani)
print(separator)
print(f"Welcome to the app, {username}")
print(f"We have {len(TEXTS)} texts to be analyzed.") #pracuju 
print(separator)
#kontrola jestli uzivatel zadal spravny udaj
wanted_text = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")
if wanted_text.isdigit(): #pokud uzivatel zada "-1" tak program nebude vedet ze to je cilo ale rozdil to neudela
    wanted_text = int(wanted_text)
    if wanted_text <= 0 or wanted_text > len(TEXTS): #program bude fungovat pokud se prida dalsi text do nabidky
        print(f"Text number {wanted_text} does not exist, terminating the program...")
        sys.exit()
else:
    print(f"Text {wanted_text} does not exist, terminating the program...")
    sys.exit()

#uprava textu - odebere specialni znaky a mezery
#predpoklad je ze kazdy specialni symbol ktery neni soucasti slova sousedi z jede strany s mezerou (napr. fornat emailu - "." uprosted) a neni duplikovany (slepe misto programu je "..." - program odebere je jednu ".")
text = TEXTS[int(wanted_text)-1] #ulozeni vybraneho textu
text = text.replace("\n","") #odebrani radku
special_symbols = string.punctuation #ulozeni specialnich znaku
for symobol in special_symbols: 
    clean_text = text.replace(f"{symobol} "," ") #odebere je jenom pokud sousedi s mezerou
    clean_text = text.replace(f" {symobol}", " ")
    if text[-1] == symobol:
        text = text[:len(text)-1] #odebere specialni symbol pokud specialni symbol na konci
text = text.split(" ") #rozdeli text podle mezer
#trideni textu na zaklade velkych pismen a cisel
words_by_character = {
    "words" : [],
    "numbers" : [],
    "words_title" : [],
    "words_upper" : [],
    "words_lower" : [],
    "words_mixed" : []}
for word in text: 
    if word.isdigit():
        words_by_character["numbers"].append(word)
    elif word: #v textu jsou porad hodnoty ""
        words_by_character["words"].append(word)
        if word.isupper():
            words_by_character["words_upper"].append(word)
        elif word.istitle():
            words_by_character["words_title"].append(word)
        elif word.islower():
            words_by_character["words_lower"].append(word)    
        else:
            words_by_character["words_mixed"].append(word) #nic takoveho se neceka s texty ktere jsou v zakladu
#trideni textu na zaklade delky slov
words_by_sizes = {}
for word in words_by_character["numbers"] + words_by_character["words"]:
    lenght = len(word)
    if lenght in words_by_sizes.keys():
        words_by_sizes[lenght].append(word)
    else:
        words_by_sizes[lenght] = [word]

#vypisovani vysedku
print(separator)
print(f'There are {len(words_by_character["words"]+words_by_character["numbers"])} words in the selected text.') #aby vysedky byli stejne jako ve vzoru tak vsechny "words" jsou slova + cisla, to stejne i v grafu
print(f'There are {len(words_by_character["words_title"])} titlecase words.')
print(f'There are {len(words_by_character["words_upper"])} uppercase words.')
print(f'There are {len(words_by_character["words_lower"])} lowercase words.')
print(f'There are {len(words_by_character["numbers"])} numeric strings.')
print(f'The sum of all the numbers {sum(int(i) for i in words_by_character["numbers"])}')
print(separator)
print("LEN|  OCCURRENCES  |NR.")
print(separator)
#vypisovani grafu
max_number = max(len(i) for i in words_by_sizes.values())
width = 20 #sirka grafu (odpovida vzoru), 20 zaklad ale kokud pocet slov (*) presahne 20 tak se graf zvetsi
if max_number>width:
    width = max_number
i = 1
while True:
    if i in words_by_sizes.keys():
        print(((3-len(str(i)))*" "), i,"|",(len(words_by_sizes[i])*"*"),((width-len(words_by_sizes[i]))*" "),"|",len(words_by_sizes[i]),sep="")
    else:
        print(((3-len(str(i)))*" "), i,"|",(width*" "),"|0",sep="")
    i += 1
    if i > max(words_by_sizes.keys()):
        break