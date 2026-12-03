# Write a program to remove duplicate elements from a list.

a = [1, 2, 2, 3, 1, 4]
result = list(dict.fromkeys(a))
print(result)
