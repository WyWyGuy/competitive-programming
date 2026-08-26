nums = input().split()
operands = ['+', '-', '*', '/', '==']

found = False

for operand1 in operands:
    for operand2 in operands:
        if operand1 != operand2:
            if operand1 == '==' or operand2 == '==':
                try:
                    if eval(f"{nums[0]}{operand1}{nums[1]}{operand2}{nums[2]}"):
                        print(f"{nums[0]}{operand1}{nums[1]}{operand2}{nums[2]}".replace("==", "="), flush=True)
                        found = True
                        break
                except:
                    continue
    if found:
        break