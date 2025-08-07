import random
import string


def passGen():
    while True:
        try:
            passLen = int(input("Enter length of password atlest 8:\n"))
            if passLen < 8:
                print("Password length can not be less then 8!")
                continue
            break
        except ValueError:
            print("Enter a valid length!")
    lowerCaseLettersinPassword = passLen - 5
    digitsinPassword = random.randint(1, 2)
    symbolsinPassword = random.randint(1, 2)
    hoard = 5 - digitsinPassword - symbolsinPassword
    upperCaseLettersinPassword = hoard

    allCharacters = []

    allCharacters.extend(
        random.choices(string.ascii_uppercase, k=upperCaseLettersinPassword)
    )
    allCharacters.extend(
        random.choices(string.ascii_lowercase, k=lowerCaseLettersinPassword)
    )
    allCharacters.extend(random.choices(string.digits, k=digitsinPassword))
    allCharacters.extend(random.choices(string.punctuation, k=symbolsinPassword))
    random.shuffle(allCharacters)
    password = "".join(allCharacters)
    return password


password = passGen()
print("Generated Password:", password)


# import random
# import string


# def passGen():
#     # upperCaseLetters = string.ascii_uppercase
#     # lowerCaseLetters = string.ascii_lowercase
#     # digitLetters = string.digits
#     # punctuation = string.punctuation

#     # allCharacters = list(
#     #     upperCaseLetters + lowerCaseLetters + digitLetters + punctuation
#     # )

#     passLen = int(input("Enter length of password:\n"))
#     allCharacters = list(
#         string.ascii_uppercase
#         + string.ascii_lowercase
#         + string.digits
#         + string.punctuation
#     )
#     random.shuffle(allCharacters)
#     password = random.choices(allCharacters, k=passLen)
#     password = "".join(password)
#     return password
