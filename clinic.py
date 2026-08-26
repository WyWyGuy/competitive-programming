import heapq

patients = []
patient_data = dict()

N, K = map(int, input().split())
for i in range(N):
    given = list(input().split())
    Q = int(given[0])
    if Q == 1:
        T = int(given[1])
        M = str(given[2])
        S = int(given[3])
        patient_data[M] = [T, S]
    elif Q == 2:
        T = int(given[1])
        patients = []
        for patient in patient_data:
            patients.append(((patient_data[patient][1] + K * (T - patient_data[patient][0])), patient)) # type: ignore
        heapq.heapify(patients)
        try:
            current = heapq.heappop(patients)
            print(current[1])
            patient_data.pop(current[1], None)
        except:
            print("doctor takes a break")
    elif Q == 3:
        T = int(given[1])
        M = str(given[2])
        patient_data.pop(M, None)
        patients = []
        for patient in patient_data:
            patients.append(((patient_data[patient][1] + K * (T - patient_data[patient][0])), patient)) # type: ignore
        heapq.heapify(patients)