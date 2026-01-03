import numpy as np

val = np.array([10, 20, 30, 40, 50])

for x in val:
    print(x, end=' ')

val2= np.array([1, 2, 3], float)
for x in val2:
    print(x, end=' ')

print("\n")
val3 = np.linspace(1,20,1)
for x in val3:
    print(x, end=' ')