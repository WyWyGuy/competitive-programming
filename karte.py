inStr = input()
suits = {"p": [], "k": [], "h": [], "t": []}
dups = False
for i in range(len(inStr)):
    if i%3 == 0:
        card = inStr[i:i+3]
        suit = card[0].lower()
        if card in suits[suit]:
            print("GRESKA")
            dups = True
            break
        else:
            suits[suit].append(card)
if not dups:
    num1 = 13-len(suits["p"])
    num2 = 13-len(suits["k"])
    num3 = 13-len(suits["h"])
    num4 = 13-len(suits["t"])
    print(f"{num1} {num2} {num3} {num4}")