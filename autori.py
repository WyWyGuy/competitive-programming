given = list(map(str, input().split("-")))
out = ""
for word in given:
    out += word[0]
print(out)