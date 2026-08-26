n = int(input())
knots = list(map(int, input().split()))
learned = list(map(int, input().split()))
unlearned = list(set(knots) - set(learned))
for each in unlearned:
    print(each)