in1 = str(input())
in2 = str(input())
in3 = str(input())
in4 = str(input())
in5 = str(input())

valids = []
if "FBI" in in1:
    valids.append(1)
if "FBI" in in2:
    valids.append(2)
if "FBI" in in3:
    valids.append(3)
if "FBI" in in4:
    valids.append(4)
if "FBI" in in5:
    valids.append(5)

if len(valids) == 0:
    print("HE GOT AWAY!")
else:
    print(f"{[i for i in valids]}".replace("[", "").replace("]", "").replace(",", ""))