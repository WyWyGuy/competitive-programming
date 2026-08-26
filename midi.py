import sys

n = int(input())
letters = [sys.stdin.readline().strip() for i in range(n)]
print("".join(letters)[::-1])