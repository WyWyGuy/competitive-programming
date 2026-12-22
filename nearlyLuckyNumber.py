given = str(input())
fours = given.count("4")
sevens = given.count("7")
combined = fours + sevens

if combined in [4, 7, 44, 47, 74, 77]:
    print("YES")
else:
    print("NO")