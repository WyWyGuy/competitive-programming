wins = list(str(input()))

bobs = []
alices = []

for i in range(1, len(wins) + 1):
    j = 0
    while j < len(wins):
        b_s = 0
        a_s = 0
        while (a_s < i) and (b_s < i) and j < len(wins):
            letter = wins[j]
            if letter == "B":
                b_s += 1
            elif letter == "A":
                a_s += 1
            j += 1
        if b_s > a_s and b_s == i:
            bobs.append(i)
        elif a_s > b_s and a_s == i:
            alices.append(i)
    
alice_winnable = []
for i in range(1, len(wins) + 1):
    alice_i_wins = alices.count(i)
    bob_i_wins = bobs.count(i)
    if alice_i_wins > bob_i_wins:
        alice_winnable.append(i)

print(len(alice_winnable))
print(" ".join(str(n) for n in alice_winnable))