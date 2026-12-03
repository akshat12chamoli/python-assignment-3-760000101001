# Write a program to check whether two strings are equal, ignoring their case.

a = input("First string: ")
b = input("Second string: ")
print("Equal" if a.casefold() == b.casefold() else "Not equal")
