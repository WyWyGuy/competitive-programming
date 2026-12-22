given = str(input())
valid = True
for i in range(len(list(given))):
    integer = list(given)[i]
    if int(integer) != i + 1:
        valid = False

if valid:
    print(len(str(given)))
else:
    print(-1)