nums = list(map(int, input().split()))
nums.sort()
order = str(input())

output = []

if order[0] == "A":
    output.append(nums[0])
elif order[0] == "B":
    output.append(nums[1])
elif order[0] == "C":
    output.append(nums[2])

if order[1] == "A":
    output.append(nums[0])
elif order[1] == "B":
    output.append(nums[1])
elif order[1] == "C":
    output.append(nums[2])

if order[2] == "A":
    output.append(nums[0])
elif order[2] == "B":
    output.append(nums[1])
elif order[2] == "C":
    output.append(nums[2])

print(*output)