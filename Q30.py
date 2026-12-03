# Write a program to count the number of even and odd elements in a list.

a = [1, 2, 3, 4, 5, 6]
even = sum(x % 2 == 0 for x in a)
print("Even:", even, "Odd:", len(a)-even)
