land = str(input())
left, right = land.split("()")
print("correct" if len(left) == len(right) else "fix")