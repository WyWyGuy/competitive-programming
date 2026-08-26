n = int(input())
nums = list(map(int, input().split()))
a = 0
b = 0
nums.sort()
a_turn = True
while len(nums) > 0:
    if a_turn:
        a += nums.pop()
    else:
        b += nums.pop()
    a_turn = not a_turn

print(f"{a} {b}")