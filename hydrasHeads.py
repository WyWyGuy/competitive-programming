while True:
    heads, tails = map(int, input().split())
    if heads == 0 and tails == 0:
        break
    moves = 0
    while True:
        if tails % 2 == 0 and (int(tails/2)+heads) % 2 == 0:
            break
        tails += 1
        moves += 1
    while tails > 0:
        tails -= 2
        heads += 1
        moves += 1
    while heads > 0:
        heads -= 2
        moves += 1
    print(moves)
