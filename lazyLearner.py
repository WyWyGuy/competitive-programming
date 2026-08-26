message = str(input())
dictLength, games = map(int, input().split())
dictionary = set()
for i in range(dictLength):
    dictionary.add(str(input()))
for j in range(games):
    start, end, k = map(int, input().split())
    substring = message[(start-1):end]
    subsequences = []
    # Add words to subsequences
    subsequences.sort()
    if len(subsequences) >= k:
        print(subsequences[k-1][:10])
    else:
        print("NO SUCH WORD")