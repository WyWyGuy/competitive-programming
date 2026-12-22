end_soon = False
lines = []

mapping = {
    "fat": 0,
    "protein": 1,
    "sugar": 2,
    "starch": 3,
    "alcohol": 4
}

def multiplier(ingred):
    if ingred == "fat":
        return 9
    elif ingred == "alcohol":
        return 7
    else:
        return 4

def calculate_result(lines):
    total_cals = [0.0, 0.0, 0.0, 0.0, 0.0]
    for line in lines:
        uncalculated = []
        total_calculated = 0
        split_line = line.split()
        for ingred in ["fat", "protein", "sugar", "starch", "alcohol"]:
            if "%" in split_line[mapping[ingred]]:
                uncalculated.append(ingred)
            elif "g" in split_line[mapping[ingred]]:
                total_cals[mapping[ingred]] += int(split_line[mapping[ingred]][:-1]) * multiplier(ingred)
                total_calculated += int(split_line[mapping[ingred]][:-1]) * multiplier(ingred)
            elif "C" in split_line[mapping[ingred]]:
                total_cals[mapping[ingred]] += int(split_line[mapping[ingred]][:-1])
                total_calculated += int(split_line[mapping[ingred]][:-1])
        percent_to_assign = 0
        for percent_ingreds in uncalculated:
            percent_to_assign += int(split_line[mapping[percent_ingreds]][:-1])
        percent_assigned = 100 - percent_to_assign
        total_calories = total_calculated / (percent_assigned / 100)
        for percent_ingred in uncalculated:
            total_cals[mapping[percent_ingred]] += float(int(split_line[mapping[percent_ingred]][:-1]) / 100 * total_calories)

    return round(total_cals[0] / sum(total_cals) * 100)

while True:
    given = input()
    if given == "-":
        if end_soon:
            break
        else:
            end_soon = True
            print(str(calculate_result(lines)) + "%")
            lines = []
    else:
        end_soon = False
        lines.append(given)

