#!/usr/bin/env python

print("Enter the first number:")
first = int(input())
print("Enter the second number:")
second = int(input())

result = first * second

if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")

print(f"{first} x {second} = {result}")
