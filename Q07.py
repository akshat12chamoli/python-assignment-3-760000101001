# Write a program to count the number of digits, alphabets and special characters in a
# string.

s = input("Enter a string: ")
d = sum(ch.isdigit() for ch in s)
a = sum(ch.isalpha() for ch in s)
sp = sum(not ch.isalnum() and not ch.isspace() for ch in s)
print("Digits:", d, "Alphabets:", a, "Special:", sp)
