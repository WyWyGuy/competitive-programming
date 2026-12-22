alphabet = "abcdefghijklmnopqrstuvwxyz"
given = input()
string = ""
for letter in range(len(alphabet)):
    if alphabet[letter] not in given:
        string += alphabet[letter]
if len(string) > 0:
    print("".join(string))
else:
    print("Good job!")