n, m = map(int, input().split())
left = list(map(int, input().split()))
right = list(map(int, input().split()))

left_total = sum(left)
right_total = sum(right)

if left_total == right_total:
    print("either")
elif left_total < right_total:
    print("left")
else:
    print("right")