# The module provides type specific array structure

from array import array

arr = array('i', [1,2,3])

# This would lead to error -> TypeError: 'str' object cannot be interpreted as an integer
arr = array('i', [1,2,3, '4'])

print(arr[0])  

# Advantages of using array:
# Operations are faster
# Memory Efficient
# Type Enforcement


