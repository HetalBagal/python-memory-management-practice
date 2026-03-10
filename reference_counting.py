import sys

a = []

# Reference count of object
print("Reference count:", sys.getrefcount(a))

b = a
print("Reference count after assigning b:", sys.getrefcount(a))

del b
print("Reference count after deleting b:", sys.getrefcount(a))