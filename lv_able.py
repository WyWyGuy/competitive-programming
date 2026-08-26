n = int(input())
given = str(input())
if "lv" in given:
    print(0)
elif "l" in given or "v" in given:
    print(1)
else:
    print(2)