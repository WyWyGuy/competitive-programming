nums = []
while True:
    new = int(input())
    if new >= 0:
        nums.append(new)
    else:
        break

print(max(nums))