"""
seq = str(input())

total = 0
swaps = [0] * len(seq)
zeros = [0] * len(seq)
ones = [0] * len(seq)
questions = [0] * len(seq)

for i in range(len(seq)):
    if seq[i] == "0":
        zeros[i] = 1
        swaps[i] += sum(ones)
        swaps[i] += sum(questions)
    elif seq[i] == "1":
        ones[i] = 1
    elif seq[i] == "?":
        questions[i] = 1
        swaps[i] += sum(zeros)
    print("Zeros: ", zeros)
    print("Ones:  ", ones)
    print("Qmarks:", questions)
    print("Swaps: ", swaps)
    print()

print(sum(swaps))
"""

"""
seq = str(input())

total = 0

for i in range(len(seq)):
    for j in range(i + 1, len(seq)):
        a, b = seq[i], seq[j]
        if a == "1" and b == "0":
            total += 1
        elif a == "1" and b == "?":
            total += 0.5
        elif a == "?" and b == "0":
            total += 0.5
        elif a == "?" and b == "?":
            total += 0.25

num_q = seq.count("?")

grand_total = total * (2 ** num_q)

print(int(grand_total))
"""

'''
seq = str(input())
swaps = 0
zeros = 0
ones = 0
questions = 0
for i in range(len(seq)):
    if seq[i] == "0":
        swaps += ones + questions * 0.5
        zeros += 1
    elif seq[i] == "1":
        ones += 1
    elif seq[i] == "?":
        swaps += (0.5 * ones) + (0.25 * questions)
        questions += 1
print(int(swaps * (2 ** questions)) % 1000000007)
'''

seq = str(input())
swaps = 0
ones = 0
questions = 0
total_questions = seq.count("?")
mod = 1000000007
for i in range(len(seq)):
    if seq[i] == "0":
        swaps = (swaps + (ones * pow(2, total_questions, mod) + questions * pow(2, total_questions-1, mod))) % mod
    elif seq[i] == "1":
        ones += 1
    elif seq[i] == "?":
        swaps = (swaps + (ones * pow(2, total_questions-1, mod) + questions * pow(2, total_questions-2, mod))) % mod
        questions += 1
print(swaps % mod)