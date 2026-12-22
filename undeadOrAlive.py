given = str(input())
if ":)" in given and ":(" in given:
    print("double agent")
elif ":)" in given:
    print("alive")
elif ":(" in given:
    print("undead")
else:
    print("machine")