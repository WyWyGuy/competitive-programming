num = int(input())

if num <= 99:
    print(99)
else:
    remainder = num % 100
    if remainder < 49:
        print(num - remainder - 1)
    else:
        print(num - remainder + 99)