S = str(input())

nums = list(input())
seq = []

for i in range(int(len(nums)/3)):
    num1 = nums[i*3]
    num2 = nums[i*3 + 1]
    num3 = nums[i*3 + 2]
    num = int(str(num1) + str(num2) + str(num3))
    seq.append(S[num-1])

print("".join(seq))