T = int(input())
for case in range(T):
    n = int(input())
    cards = set()
    decided = False
    for i in range(n):
        card = input().split()
        if (card[0], card[1]) in cards:
            if not decided:
                print("impossible")
                decided = True
        else:
            cards.add((card[0], card[1]))
    if not decided:
        print("possible")