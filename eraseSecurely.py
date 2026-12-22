n = int(input())

before = str(input())
after = str(input())

if n % 2 == 0:
    if before == after:
        print("Deletion succeeded")
    else:
        print("Deletion failed")
else:
    new = []
    for i in range(len(list(before))):
        if int(list(before)[i]) == 1:
            new.append("0")
        elif int(list(before)[i]) == 0:
            new.append("1")
    if str("".join(new)) == after:
        print("Deletion succeeded")
    else:
        print("Deletion failed")