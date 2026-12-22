_, limit = map(int, input().split())

heights = list(map(int, input().split()))

print(sum([1 if h <= limit else 2 for h in heights]))