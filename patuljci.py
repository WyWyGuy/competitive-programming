nums = []
for i in range(9):
    nums.append(int(input()))

answer = []
found = False

for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        new_nums = []
        for k in range(9):
            if k != i and k != j:
                new_nums.append(nums[k])
        total = sum(new_nums)
        if total == 100:
            answer = new_nums
            found = True
            break
    if found:
        break

for i in range(len(answer)):
    print(answer[i])