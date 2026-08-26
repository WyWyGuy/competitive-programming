tikkers = int(input())
views = {}
for i in range(tikkers):
    s, a = input().split()
    s = str(s)
    a = int(a)
    if s in views:
        views[s] += a
    else:
        views[s] = a

winner = ""
maxViews = 0
for key, value in views.items():
    if value > maxViews:
        winner = key
        maxViews = value
print(winner)