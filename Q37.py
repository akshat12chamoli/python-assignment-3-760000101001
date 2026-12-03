# Write a program to find the second-largest element in a list.

a = [10, 20, 20, 5, 15]
u = sorted(set(a))
print("Second largest:", u[-2] if len(u) >= 2 else "Not available")
