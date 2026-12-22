given = input().lower()

count = 0
count += given.count("a")
count += given.count("e")
count += given.count("i")
count += given.count("o")
count += given.count("u")

print(count)