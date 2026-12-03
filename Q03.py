# Write a program to count vowels and consonants separately in a string.

s = input("Enter a string: ").lower()
v = sum(ch in "aeiou" for ch in s)
c = sum(ch.isalpha() and ch not in "aeiou" for ch in s)
print("Vowels:", v, "Consonants:", c)
