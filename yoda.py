m = list(str(input()))
n = list(str(input()))

while len(m) < len(n):
    m.insert(0, "0")
while len(n) < len(m):
    n.insert(0, "0")

for i in range(len(m)):
    m_i = m[i]
    n_i = n[i]
    if m_i > n_i:
        n[i] = ""
    elif n_i > m_i:
        m[i] = ""

if any(num != "" for num in m):
    print(int("".join(m)))
else:
    print("YODA")
if any(num != "" for num in n):
    print(int("".join(n)))
else:
    print("YODA")
