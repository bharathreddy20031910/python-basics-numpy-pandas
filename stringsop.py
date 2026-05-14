# stringsop.py
# This file demonstrates Python string operations.
# Strings are sequences of characters and support indexing, slicing, membership tests, formatting, and methods.
# Example:
#   text = "hello"
#   print(text[0])
#   print(text[1:4])
#   print("lo" in text)

#indexing
#Membership
#formatting 
#slicing
#Methods
#Repetation
#Concat
#Not Membership


a = "Ravi Sharma is good is bad is hello is no"

#indexing
print(a[5])

#Membership
print('sh' in a)

#formatting
print(f"my name is {a}")

#slicing
print(a[3:7])

#Repetation
print(a*5)

print(a.upper())
print(a.lower())
print(a.capitalize())
print(a.replace("Sharma" , "Reddy"))
print(a.find("r"))
print(a.startswith('Ra'))
print(a.count("is"))