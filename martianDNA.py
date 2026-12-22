# ATTEMPT 1: SLIDING WINDOW

# dna_length, num_uniques, num_counting = map(int, input().split())
# dna = list(map(int, input().split()))
# needed = {}
# for i in range(num_counting):
#     counted, required = map(int, input().split())
#     needed[counted] = required

# window = {}
# window[dna[0]] = 1
# p1 = 0
# p2 = 0
# currentMin = float('inf')
# while True:
#     potentiallyValid = True
#     for base, count in needed.items():
#         if base not in window or window[base] < needed[base]:
#             potentiallyValid = False
#     if potentiallyValid:
#         currentMin = min(p2-p1+1, currentMin)
#         while True:
#             window[dna[p1]] -= 1
#             p1 += 1
#             trimmedValid = True
#             for base, count in needed.items():
#                 if base not in window or window[base] < needed[base]:
#                     trimmedValid = False
#             if not trimmedValid:
#                 p1 -= 1
#                 window[dna[p1]] += 1
#                 currentMin = min(p2-p1+1, currentMin)
#                 break
#     p2 += 1
#     if p2 >= len(dna):
#         break
#     window.setdefault(dna[p2], 0)
#     window[dna[p2]] += 1
        

# print("impossible" if currentMin == float('inf') else currentMin)



# ATTEMPT 2: USING A DICTIONARY FOR INSTANT LOOKUP TIME

# dna_length, num_uniques, num_counting = map(int, input().split())
# dna = list(map(int, input().split()))
# needed = {}
# neededs = set()
# for i in range(num_counting):
#     counted, required = map(int, input().split())
#     needed[counted] = required
#     neededs.add(counted)

# p1 = 0
# p2 = 0
# positions = {i: set() for i in range(num_uniques)}
# currentMin = float('inf')

# if dna[0] in needed:
#     needed[dna[0]] -= 1
#     positions[dna[0]].add(0)

# skipCheck = False

# while True:
#     potentiallyValid = True
#     if not skipCheck:
#         for count in needed.values():
#             if count > 0:
#                 potentiallyValid = False
#     if potentiallyValid:
#         skipCheck = True
#         currentMin = min(p2-p1+1, currentMin)
#         while True:
#             if dna[p1] not in neededs or needed[dna[p1]] < 0:
#                 if dna[p1] in neededs:
#                     needed[dna[p1]] += 1
#                 p1 += 1
#                 skipCheck = False
#                 currentMin = min(p2-p1+1, currentMin)
#             else:
#                 break
#     p2 += 1
#     if p2 >= len(dna):
#         break
#     if dna[p2] in neededs:
#         needed[dna[p2]] -= 1

# print("impossible" if currentMin == float('inf') else currentMin)



# ATTEMPT 3: INSTANT CHECK TIME FOR SATISFYING REQUIREMENTS

dna_length, num_uniques, num_counting = map(int, input().split())
dna = list(map(int, input().split()))
needed = {}
neededs = set()
for i in range(num_counting):
    counted, required = map(int, input().split())
    needed[counted] = required
    neededs.add(counted)

p1 = 0
p2 = 0
currentMin = float('inf')
unsatisfied = num_counting

if dna[0] in needed:
    needed[dna[0]] -= 1
    if needed[dna[0]] <= 0:
        unsatisfied -= 1

while True:
    if unsatisfied == 0:
        currentMin = min(p2-p1+1, currentMin)
        while True:
            if dna[p1] not in neededs or needed[dna[p1]] < 0:
                if dna[p1] in neededs:
                    needed[dna[p1]] += 1
                    if needed[dna[p1]] == 1:
                        unsatisfied += 1
                p1 += 1
                currentMin = min(p2-p1+1, currentMin)
            else:
                break
    p2 += 1
    if p2 >= len(dna):
        break
    if dna[p2] in neededs:
        needed[dna[p2]] -= 1
        if needed[dna[p2]] == 0:
            unsatisfied -= 1

print("impossible" if currentMin == float('inf') else currentMin)
        