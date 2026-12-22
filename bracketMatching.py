n = int(input())
sequence = str(input())
stack = []
valid = True

for i in range(len(sequence)):
    if sequence[i] == "(":
        stack.append(1)
    elif sequence[i] == "[":
        stack.append(2)
    elif sequence[i] == "{":
        stack.append(3)
    elif sequence[i] == ")":
        if len(stack) == 0:
            valid = False
            break
        taken = stack.pop()
        if taken != 1:
            valid = False
            break
    elif sequence[i] == "]":
        if len(stack) == 0:
            valid = False
            break
        taken = stack.pop()
        if taken != 2:
            valid = False
            break
    elif sequence[i] == "}":
        if len(stack) == 0:
            valid = False
            break
        taken = stack.pop()
        if taken != 3:
            valid = False
            break

if len(stack) != 0:
    valid = False

print("Valid" if valid else "Invalid")