# for.py
# This file demonstrates Python for loops.
# A for loop iterates over each item in a sequence like a list.
# Example:
#   numbers = [1, 2, 3]
#   for num in numbers:
#       print(num)
#   total = 0
#   for num in numbers:
#       total += num
#   print(total)

numbers = [1,4,5,6,9,3,8]
# for num in numbers:
#     print(num)

# total =0
# for num in numbers:
#     total += num

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num
print(largest)