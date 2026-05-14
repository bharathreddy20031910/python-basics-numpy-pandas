# lists.py
# This file demonstrates Python lists and common list methods.
# A list is an ordered, mutable collection of values.
# Example:
#   fruits = ["apple", "banana", "cherry"]
#   fruits.append("date")
#   print(fruits)
#   print(fruits[1])
#   print(fruits[1:3])

# bharath = [34,55,65,77,89]

# # print(type(bharath))
# # print(bharath)

# # bharath[1]="tyuu"
# # print(bharath)
# # #index printing
# # print(bharath[3])
# # #slicing
# # print(bharath[1:4])
# #append 
# bharath.extend([2,3])
# print(bharath)


# print(max(bharath))

# numbers =[]

# for num in range(5):
#     num = int(input("Enter a value :"))
#     numbers.append(num)
    
# print(numbers)

# print("Max number is: ",max(numbers))
# print("Min number is: ",min(numbers))
# print("Sum is: ",sum(numbers))

panlindrome = [1,2,2,1]
copylist = panlindrome.copy()
# print(panlindrome)
print(copylist)
copylist.reverse()
print(copylist)
if copylist == panlindrome:
    print("p")
else:
    print("N p")