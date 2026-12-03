# Write a program to find the first and last occurrence of a character using string
# methods.

s = input("String: ")
ch = input("Character: ")
print("First index:", s.find(ch))
print("Last index:", s.rfind(ch))
