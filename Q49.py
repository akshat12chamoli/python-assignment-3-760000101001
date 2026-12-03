# Write a program to demonstrate tuple immutability and create a modified tuple using
# concatenation.

t = (1, 2, 3)
# t[0] = 9  # This causes TypeError because tuples are immutable.
t = (9,) + t[1:]
print(t)
