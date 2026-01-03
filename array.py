# import array as arr
from array import *
# val = arr.array('i', [1, 2, 3, 4, 5])
val =array('i', [10, 20, 30, 40, 50])
text = array('w', ['a', 'b', 'c', 'd', 'e'])
print(typecodes)

for i in range(0,5):
    print(val[i], end=' ')
print('\n')
for x in val:
    print(x, end=' ')
print('\n')
val.reverse()
print('\nReversed array:')
val.insert(2, 25)
print('\nArray after insertion:')
val.append(60)
print('\nArray after appending 60:')
for i in range(0, len(val)):
    print( val[i], end=' ')

copyArray= array(val.typecode,(x for x in val))
print('\nCopied array:', copyArray)

copyArray.pop(3)
print('\nArray after popping index 3:', copyArray)

copyArray.remove(25)
print('\nArray after removing 25:', copyArray)

# a = val[start index:end index:step]
slic = val[3:5]
print('\nSliced array (index 3 to 5):', slic)


arr = array('i', [])
n = int(input("Enter number of elements to add: "))
for i in range(n):
    arr.append(int(input("Enter element: ")))

for x in arr:
    print(x, end=' ')

i = arr.index(30)
print('\nIndex of element 30 is:', i)

