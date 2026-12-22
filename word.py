given = str(input())
uppercase_count = sum(1 for char in given if char.isupper())
lowercase_count = sum(1 for char in given if char.islower())
if uppercase_count > lowercase_count:
    print(given.upper())
else:
    print(given.lower())