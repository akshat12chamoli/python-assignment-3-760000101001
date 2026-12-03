# Write a program to find the index of a specified element in a list.

a = [10, 20, 30, 40]
x = int(input("Element: "))
print("Index =", a.index(x) if x in a else "Not found")
