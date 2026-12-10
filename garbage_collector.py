import sys
import gc

class Node:
    def __init__(self, name):
        self.name = name
        self.next = None


a = Node('a')
b = Node('b')

print(sys.getrefcount(a))
print(sys.getrefcount(b))

a.next = b
b.next = a

# print(sys.getrefcount(a))
# print(sys.getrefcount(b))

del a
del b

collected = gc.collect()
print(collected)
