letters = list(input())
n = int(input())

for _ in range(n):
    valid = True
    word = input()
    for letter in word:
        if letter not in letters:
            valid = False
            break
    if letters[0] in word and valid and len(word) >= 4:
        print(word)