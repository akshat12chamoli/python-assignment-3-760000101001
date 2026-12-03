# Write a program to copy one list into another and demonstrate the difference between
# copy() and direct assignment.

a = [1, 2, 3]
b = a.copy()
c = a
a.append(4)
print("Original:", a)
print("Copy:", b)
print("Assignment:", c)
