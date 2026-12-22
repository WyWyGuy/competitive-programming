given = str(input())
alphabet = "abcdefghijklmnopqrstuvwxyz"
capitals = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
total = len(given)
whitespace = given.count('_')
lowercase = 0
uppercase = 0
symbols = 0
for i in range(total):
    if given[i] in alphabet:
        lowercase += 1
    elif given[i] in capitals:
        uppercase += 1
    elif given[i] != "_":
        symbols += 1

print(whitespace / total)
print(lowercase / total)
print(uppercase / total)
print(symbols / total)