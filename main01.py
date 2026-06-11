users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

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

username = input("username: ")
password = input("password: ")

if username not in users or users[username] != password:
    print("unregistered user, terminating the program..")
    exit()

print("-" * 40)
print(f"Welcome to the app, {username}")
print(f"We have {len(TEXTS)} texts to be analyzed.")
print("-" * 40)

choice = input(
    f"Enter a number btw. 1 and {len(TEXTS)} to select: "
)

if not choice.isdigit():
    print("Invalid input")
    exit()

choice = int(choice)

if choice < 1 or choice > len(TEXTS):
    print("Invalid text number")
    exit()

selected_text = TEXTS[choice - 1]

words = selected_text.split()

clean_words = []

for word in words:
    clean_words.append(word.strip(".,!?"))

word_count = len(clean_words)

title_words = 0
upper_words = 0
lower_words = 0

numbers = []

for word in clean_words:
    if word.istitle():
        title_words += 1

    if word.isupper():
        upper_words += 1

    if word.islower():
        lower_words += 1

    if word.isdigit():
        numbers.append(int(word))

number_count = len(numbers)
number_sum = sum(numbers)

print("-" * 40)

print(f"There are {word_count} words in the selected text.")
print(f"There are {title_words} titlecase words.")
print(f"There are {upper_words} uppercase words.")
print(f"There are {lower_words} lowercase words.")
print(f"There are {number_count} numeric strings.")
print(f"The sum of all the numbers {number_sum}")

print("-" * 40)

lengths = {}

for word in clean_words:
    length = len(word)

    if length in lengths:
        lengths[length] += 1
    else:
        lengths[length] = 1

print("LEN| OCCURRENCES |NR.")
print("-" * 40)

for length in sorted(lengths):
    print(
        f"{length}|{'*' * lengths[length]}|{lengths[length]}"
    )