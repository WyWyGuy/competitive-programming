_ = int(input())
counts = list(input().split())
good = True
for i in range(len(counts)):
    if counts[i] != "mumble" and counts[i] != str(i+1):
        print("something is fishy")
        good = False
        break

if good:
    print("makes sense")