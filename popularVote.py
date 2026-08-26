cases = int(input())
for case in range(cases):
    n = int(input())
    votes = []
    winning = 0
    for i in range(n):
        votes.append(int(input()))
    winning = max(votes)
    total = sum(votes)
    index = votes.index(winning) + 1
    if len([i for i in votes if i == winning]) > 1:
        print("no winner")
    elif (winning/total) > 0.5:
        print(f"majority winner {index}")
    else:
        print(f"minority winner {index}")