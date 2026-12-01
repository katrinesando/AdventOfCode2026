import collections
import numpy as np
lst = []

file = open('data/dec1_data.txt', 'r')
for line in file:
    num1 = line.split()
    lst.append(int(num1[0]))

def find_most_common(numLst): 
    lst = collections.Counter(numLst).most_common(3)
    num = 1
    for x in lst:
        num *= x[0]
    return num

def find_least_common(numLst): 
    lst = collections.Counter(numLst).most_common()
    lst.reverse()
    num = 1
    for x in lst[:3]:
        num *= x[0]
    return num



print("number: ", find_most_common(lst))
print("number: ", find_least_common(lst))