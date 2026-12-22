n = int(input())
for _ in range(n):
    given = str(input())
    if len(given) > 10:
        first_letter = given[0]
        last_letter = given[-1]
        length = len(given)-2
        print(first_letter + str(length) + last_letter)
    else:
        print(given)