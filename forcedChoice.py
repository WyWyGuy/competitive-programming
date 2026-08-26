num_cards, prediction, steps = map(int, input().split())

for i in range(steps):
    chosen = list(map(int, input().split()))
    chosen = chosen[1:]
    if prediction in chosen:
        print("KEEP")
    else:
        print("REMOVE")