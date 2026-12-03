# Write a program to count uppercase and lowercase characters in a string.

s = input("Enter a string: ")
upper = sum(ch.isupper() for ch in s)
lower = sum(ch.islower() for ch in s)
print("Uppercase:", upper, "Lowercase:", lower)
