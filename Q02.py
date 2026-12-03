# Write a program to count the number of vowels in a given string.

s = input("Enter a string: ").lower()
print("Vowels =", sum(ch in "aeiou" for ch in s))
