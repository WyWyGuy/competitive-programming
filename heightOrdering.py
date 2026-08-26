p = int(input())

for i in range(p):
    k, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20 = map(int, input().split())
    students = [a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20]
    newLine = [a1]
    steps = 0
    for student in students:
        newLine.append(student)
        studentIndex = len(newLine)-1
        nextStudentIndex = studentIndex-1
        while newLine[nextStudentIndex] > newLine[studentIndex]:
            steps += 1
            newLine[studentIndex], newLine[nextStudentIndex] = newLine[nextStudentIndex], newLine[studentIndex]
            studentIndex -= 1
            nextStudentIndex = studentIndex-1
            if nextStudentIndex < 0:
                break
    print(f"{i + 1} {steps}")