seconds = int(input())

hours = seconds // 3600
remaining_seconds = seconds % 3600
minutes = remaining_seconds // 60
remaining_seconds = remaining_seconds % 60
seconds = remaining_seconds % 60

print(f"{hours} : {minutes} : {seconds}")