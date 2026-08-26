letter, number = list(input())
number = int(number)
ordLetter = ord(letter)

spaces: list[str] = []

if ((ordLetter + 2) >= 97) and ((ordLetter + 2) <= 104) and ((number + 1) >= 1) and ((number + 1) <= 8):
    spaces.append(f"{chr(ordLetter + 2)}{number + 1}")

if ((ordLetter + 1) >= 97) and ((ordLetter + 1) <= 104) and ((number + 2) >= 1) and ((number + 2) <= 8):
    spaces.append(f"{chr(ordLetter + 1)}{number + 2}")

if ((ordLetter - 1) >= 97) and ((ordLetter - 1) <= 104) and ((number + 2) >= 1) and ((number + 2) <= 8):
    spaces.append(f"{chr(ordLetter - 1)}{number + 2}")

if ((ordLetter - 2) >= 97) and ((ordLetter - 2) <= 104) and ((number + 1) >= 1) and ((number + 1) <= 8):
    spaces.append(f"{chr(ordLetter - 2)}{number + 1}")

if ((ordLetter - 2) >= 97) and ((ordLetter - 2) <= 104) and ((number - 1) >= 1) and ((number - 1) <= 8):
    spaces.append(f"{chr(ordLetter - 2)}{number - 1}")

if ((ordLetter - 1) >= 97) and ((ordLetter - 1) <= 104) and ((number - 2) >= 1) and ((number - 2) <= 8):
    spaces.append(f"{chr(ordLetter - 1)}{number - 2}")

if ((ordLetter + 1) >= 97) and ((ordLetter + 1) <= 104) and ((number - 2) >= 1) and ((number - 2) <= 8):
    spaces.append(f"{chr(ordLetter + 1)}{number - 2}")

if ((ordLetter + 2) >= 97) and ((ordLetter + 2) <= 104) and ((number - 1) >= 1) and ((number - 1) <= 8):
    spaces.append(f"{chr(ordLetter + 2)}{number - 1}")

spaces.sort()
for space in spaces:
    print(space)