name = input()
uniques = set()
for letter in name:
    uniques.add(letter)

print("CHAT WITH HER!" if (len(uniques) % 2 == 0) else "IGNORE HIM!")