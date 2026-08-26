day, month = input().split()
day = int(day)
month = str(month)
jan_1 = str(input())

month_to_days = {
    "JAN": 31,
    "FEB": 28,
    "MAR": 31,
    "APR": 30,
    "MAY": 31,
    "JUN": 30,
    "JUL": 31,
    "AUG": 31,
    "SEP": 30,
    "OCT": 31,
    "NOV": 30,
    "DEC": 31
}

total_day = day

for i in month_to_days:
    if month == i:
        break
    else:
        total_day += month_to_days[i]

days = [
    "SUN",
    "MON",
    "TUE",
    "WED",
    "THU",
    "FRI",
    "SAT"
]

number_to_day  = {
    1: jan_1,
    2: days[(days.index(jan_1) + 1) % 7],
    3: days[(days.index(jan_1) + 2) % 7],
    4: days[(days.index(jan_1) + 3) % 7],
    5: days[(days.index(jan_1) + 4) % 7],
    6: days[(days.index(jan_1) + 5) % 7],
    0: days[(days.index(jan_1) + 6) % 7],
}

actual_day = number_to_day[total_day % 7]

if month == "JAN" or month == "FEB":
    if actual_day == "FRI":
        print("TGIF")
    else:
        print(":(")
elif actual_day == "FRI" or actual_day == "THU":
    print("not sure")
else:
    print(":(")