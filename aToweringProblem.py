from itertools import permutations

nums = list(map(int, input().split()))

heights = nums[:6]
totals = nums[6:]

for permutation in list(permutations(heights)):
    if permutation[1] < permutation[0] and permutation[2] < permutation[1] and permutation[4] < permutation[3] and permutation[5] < permutation[4]:
        h1 = sum(permutation[:3])
        h2 = sum(permutation[3:])
        if h1 in totals and h2 in totals:
            if h1 == totals[0]:
                print(*list(permutation))
                break