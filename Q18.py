# Write a program to find the longest word in a given sentence using string operations.

words = input("Sentence: ").split()
print("Longest word =", max(words, key=len) if words else "No words")
