n = int(input())
words = list(map(str, input().split()))

for i in range(len(words)):
    words[i] = words[i][::-1]

words.sort()

words = words[::-1]

print(*words)