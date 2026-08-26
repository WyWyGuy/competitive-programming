n = int(input())

for _ in range(n):
    words = input().split()
    letters = dict()
    for word in words:
        first_letter = word[0]
        letters[first_letter] = letters.get(first_letter, 0) + 1
    max_letter = max(letters.values())
    sorted_dict = dict(sorted(letters.items()))
    winner = max(sorted_dict, key=sorted_dict.get)
    print(winner)