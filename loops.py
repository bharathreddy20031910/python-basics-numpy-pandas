# loops.py
# This file demonstrates Python while loops and list traversal.
# A while loop repeats as long as a condition stays True.
# Example:
#   i = 1
#   while i < 6:
#       print(i)
#       i += 1

i = 1  # iterator
while i < 6:  # condition
    print("hello", i)
    i += 1  # iteration

numbers = [10, 46, 35, 56, 76, 99, 65]

i = 0
while i < len(numbers):
    print(numbers[i])
    i += 1
